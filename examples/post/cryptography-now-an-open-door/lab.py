"""Container entry point. All verifier inputs are public and output is JSON."""

import argparse
import hashlib
import json
import os
import platform
import socket
import subprocess
import sys
import time
from pathlib import Path

import cryptography
from cryptography.hazmat.backends.openssl.backend import backend

from bench import benchmark
from mathematics import demonstrations
from verify import FAULTY, PROBE_LABELS, classify_checks, evaluate, frozen_report, score


ROOT = Path(__file__).resolve().parent
CONTRACT = json.loads((ROOT / "investigation.json").read_text(encoding="utf-8"))
TIMEOUT = CONTRACT["resources"]["verification_timeout_seconds"]


def run_lean(file):
    result = subprocess.run(
        ["lean", file], cwd=ROOT, capture_output=True, text=True, timeout=TIMEOUT
    )
    return {"exit_code": result.returncode, "output": (result.stdout + result.stderr).strip()}


def formal_check():
    positive = run_lean("verified.lean")
    negative = run_lean("rejected.lean")
    core_axioms = "[propext, Classical.choice, Quot.sound]"
    accepted = (
        positive["exit_code"] == 0 and "sorryAx" not in positive["output"]
        and positive["output"] == f"'hkdf_sha256_block_bound' depends on axioms: {core_axioms}"
        and "warning:" not in positive["output"]
    )
    rejected = negative["exit_code"] != 0 and "is false" in negative["output"]
    return {
        "positive": positive, "negative": negative, "accepted": accepted,
        "negative_rejected": rejected, "allowed_core_axioms": core_axioms,
    }


def verify_investigation():
    checks = frozen_report()
    proof = formal_check()
    controls = checks["fixtures"]
    mutation_failures = {
        name for name, cases in checks["mutation_controls"].items() if cases
    }
    if (
        not classify_checks(checks["initial_run"])
        or classify_checks(checks["accepted_requalification"])
        or mutation_failures != checks["mutation_controls"].keys() - set(checks["equivalent_mutations"])
        or not all(controls["rfc_oracle_agrees"].values())
        or controls["corrupted_fixture"]["passed"]
        or not controls["shared_oracle_control"]["two_faulty_calls_agree"]
        or controls["shared_oracle_control"]["faulty_result_matches_published_output"]
        or not proof["accepted"]
        or not proof["negative_rejected"]
    ):
        raise RuntimeError(json.dumps({"checks": checks, "formal": proof}))
    cpu_info = Path("/proc/cpuinfo").read_text(encoding="utf-8")
    cpu = next((line.split(":", 1)[1].strip() for line in cpu_info.splitlines() if line.startswith("model name")), None)
    return {
        "investigation": CONTRACT,
        "tools": {
            "python": platform.python_version(),
            "cryptography": cryptography.__version__,
            "openssl": backend.openssl_version_text(),
            "lean": subprocess.check_output(["lean", "--version"], text=True).strip(),
            "platform": platform.platform(),
            "cpu": cpu,
        },
        "isolation": {
            "uid": os.getuid(),
            "interfaces": [name for _, name in socket.if_nameindex()],
            "root_read_only": bool(os.statvfs("/").f_flag & os.ST_RDONLY),
            "process_status": {
                key: value.strip()
                for key, separator, value in (
                    line.partition(":") for line in Path("/proc/self/status").read_text().splitlines()
                )
                if separator and key in {"CapEff", "NoNewPrivs"}
            },
        },
        "inputs": {
            filename: hashlib.sha256((ROOT / filename).read_bytes()).hexdigest()
            for filename in ("fixtures.json", "investigation.json", "verify.py", "verified.lean",
                             "rejected.lean", "bench.py", "mathematics.py", "lab.py")
        },
        "checks": checks,
        "formal": proof,
        "mathematics": demonstrations(),
        "acceptance": "accepted on the fixed local suite",
    }


def diagnose(config, cases):
    distinct = list(dict.fromkeys(cases))
    if len(distinct) > 4 or any(case not in PROBE_LABELS for case in distinct):
        raise ValueError("choose at most four public diagnoses")
    return evaluate(config, distinct)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["verify", "score", "diagnose", "benchmark"])
    args = parser.parse_args()
    start = time.perf_counter()
    if args.command == "verify":
        result = verify_investigation()
    elif args.command == "benchmark":
        result = benchmark()
    else:
        proposal = json.load(sys.stdin)
        try:
            if args.command == "score":
                result = score(proposal)
            else:
                # Use the known defective fixture or a previously scored proposal.
                config = proposal.get("correction")
                if config is not None:
                    score(proposal)  # Only validate declared choices. No model code runs.
                result = diagnose(FAULTY if config is None else config, proposal["tests"])
        except (ValueError, KeyError, TypeError) as error:
            result = {"status": "invalid_proposal", "reason": str(error)}
    result["elapsed_seconds"] = round(time.perf_counter() - start, 6)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
