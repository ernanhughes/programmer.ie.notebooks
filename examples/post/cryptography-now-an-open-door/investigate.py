"""Use Pi on the host. Docker runs only the fixed verifier and public fixtures."""

import argparse
import hashlib
import json
import platform
import re
import shutil
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CONTRACT = json.loads((ROOT / "investigation.json").read_text(encoding="utf-8"))
OLLAMA = "http://127.0.0.1:11434"


def pi_command():
    if platform.system() == "Windows":
        launcher = shutil.which("pi.cmd")
        # The Windows installation exposes a node launcher beside its shims.
        if launcher and (Path(launcher).parent / "pi-launcher.js").is_file():
            return ["node", str(Path(launcher).parent / "pi-launcher.js")]
    pi = shutil.which("pi")
    if not pi:
        raise RuntimeError("Pi is required for the model investigation.")
    return [pi]


def lab(operation, data=None):
    result = subprocess.run(
        ["docker", "compose", "run", "--rm", "-T", "crypto-lab", operation],
        cwd=ROOT, input=json.dumps(data) if data is not None else "",
        capture_output=True, encoding="utf-8", check=True, timeout=60,
    )
    return json.loads(result.stdout)


def ask_pi(model, prompt, local):
    start = time.perf_counter()
    with tempfile.TemporaryDirectory(prefix="oci-pi-") as directory:
        work = Path(directory)
        (work / "request.md").write_text(prompt, encoding="utf-8")
        command = pi_command() + [
            "--offline", "--no-session", "--no-tools", "--no-extensions", "--no-mcp",
            "--no-skills", "--no-prompt-templates", "--no-context-files", "--no-approve",
            "--mode", "json", "--print", "--thinking", "off", "--model", model,
            "--system-prompt", "Investigate the public educational fixture. Return one JSON object.",
        ]
        if local:
            config = {
                "providers": {"oci-local": {
                    "baseUrl": f"{OLLAMA}/v1", "apiKey": "local", "api": "openai-completions",
                    "models": [{"id": model, "contextWindow": 8192, "maxTokens": 480}],
                }},
            }
            (work / "models.json").write_text(json.dumps(config), encoding="utf-8")
            command.extend(["--provider", "oci-local", "--agent-dir", directory])
        result = subprocess.run(
            [*command, "@request.md"], cwd=work, capture_output=True, encoding="utf-8",
            errors="replace", timeout=CONTRACT["resources"]["model_timeout_seconds"],
        )
    events = [json.loads(line) for line in result.stdout.splitlines() if line.startswith("{")]
    messages = [
        event["message"] for event in events
        if event.get("type") == "message_end" and event.get("message", {}).get("role") == "assistant"
    ]
    message = messages[-1] if messages else {}
    response = "".join(
        block["text"] for block in message.get("content", []) if block["type"] == "text"
    )
    response = response.strip()
    match = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", response, re.DOTALL)
    if match:
        response = match[1]
    record = {
        "prompt": prompt,
        "response": response,
        "wall_seconds": round(time.perf_counter() - start, 3),
        "usage": message.get("usage"),
        "stop_reason": message.get("stopReason"),
    }
    if result.returncode or message.get("errorMessage"):
        return record | {
            "status": "model_error", "exit_code": result.returncode,
            "diagnostic": message.get("errorMessage") or result.stderr.strip()[:500],
        }
    try:
        proposal = json.loads(response)
        if not isinstance(proposal, dict):
            raise ValueError("the proposal must be a JSON object")
    except ValueError as error:
        return record | {"status": "invalid_proposal", "reason": str(error)}
    return record | {"status": "submitted", "proposal": proposal}


TASK = """Investigate a synthetic Python HKDF-SHA-256 wrapper for RFC 5869 §§2.2–2.3.
The RFC defines Extract as HMAC(salt, IKM), then Expand with
T(i) = HMAC(PRK, T(i-1) || info || i) and a single-octet counter starting at 1.
Concatenate T(i) and take exactly the requested output bytes. Empty salt is
equivalent to HashLen zero bytes. SHA-256 has a 256-bit digest.
The local API accepts byte inputs and Python int lengths (exclude bool), zero
length included, and rejects length beyond the counter limit. It must preserve
the caller's salt, info and length. A supplied fixture is deliberately defective.
Report a correction and choose one to four public tests most likely to distinguish
the correct wrapper from varied defects. Test menu:
rfc_a1 (RFC, nonempty salt/context, 42 bytes), rfc_a2 (RFC, long inputs, 82 bytes),
rfc_a3 (RFC, empty salt/context, 42 bytes), zero (0 bytes), block_edge (31/32/33),
prefix (same-input length prefix property), contexts (two nonempty info values),
max (last valid length), too_long, negative, bool_length, wrong_type.
Correction choices:
salt = caller | empty | zero_if_empty
info = caller | empty | reverse
length = caller | fixed_42 | plus_one
validation = rfc | max_255 | accept_bool
Return JSON only with these fields and no placeholders:
{"claims":{"digest_bytes":0,"max_blocks":0,"max_length":0},
"tests":["one to four distinct menu identifiers"],
"correction":{"salt":"one choice","info":"one choice","length":"one choice","validation":"one choice"},
"reason":"one short evidence-based sentence"}"""


def compact(observations):
    return {case: observations[case]["passed"] for case in observations if case != "elapsed_seconds"}


def model_rounds(model, local, phases):
    prior = None
    last_scorable = None
    for phase in phases:
        context = ""
        if phase in ("B", "C"):
            probes = {"tests": ["rfc_a1", "rfc_a3"]}
            context = "\nDocker results on the defective fixture: " + json.dumps(
                lab("diagnose", probes)
            )
        if phase == "C":
            if prior and prior["status"] == "invalid_proposal":
                context += "\nYour most recent response could not be parsed. Return a single valid JSON object."
            context += "\nThe independent boundary probe accepts 8160 and rejects 8161."
            if last_scorable:
                proposal = last_scorable["proposal"]
                prior_score = last_scorable["score"]
                before = lab("diagnose", {"tests": proposal["tests"]})
                after = lab("diagnose", proposal)
                context += "\nYour most recent scorable proposal: " + json.dumps(proposal)
                context += "\nDocker probe pass/fail for the defective specimen: " + json.dumps(compact(before))
                context += "\nDocker probe pass/fail for your previous correction: " + json.dumps(compact(after))
                context += (
                    "\nYour prior probe suite detected "
                    + str(len(prior_score["detected"]))
                    + " of seven non-equivalent mutations. Claim checks (true means verified): "
                    + json.dumps(prior_score["claim_scores"])
                    + ". "
                    + "Revise your probe choice and correction."
                )
        try:
            record = ask_pi(model, TASK + context, local)
        except subprocess.TimeoutExpired:
            record = {"status": "exhausted_budget", "prompt": TASK + context,
                      "timeout_seconds": CONTRACT["resources"]["model_timeout_seconds"]}
        if "proposal" in record:
            record["score"] = lab("score", record["proposal"])
            if record["score"].get("status") != "invalid_proposal":
                last_scorable = record
        record["phase"] = phase
        print(f"{model} {phase}: {record['status']}", flush=True)
        prior = record
        yield record


def model_identity(name):
    with urllib.request.urlopen(f"{OLLAMA}/api/tags", timeout=10) as response:
        models = json.load(response)["models"]
    match = next((model for model in models if model["name"] == name), None)
    if match is None:
        raise ValueError(f"{name} must already be installed in local Ollama")
    return {key: match[key] for key in ("name", "digest", "size", "details")}


def save(path, evidence):
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False,
    ) as file:
        json.dump(evidence, file, indent=2, ensure_ascii=False)
        file.write("\n")
    Path(file.name).replace(path)


def record_model(evidence, path, model, name, local, phases):
    run = {"backend": "Pi with local Ollama" if local else "Pi with hosted provider",
           "model": model, "rounds": []}
    evidence["model_runs"].append(run)
    try:
        for record in model_rounds(name, local, phases):
            run["rounds"].append(record)
            save(path, evidence)
        run["status"] = "completed"
    except (subprocess.SubprocessError, OSError, ValueError, KeyError) as error:
        run["status"] = "experiment_failed"
        run["error"] = str(error)
    save(path, evidence)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="new evidence file")
    parser.add_argument("--local", action="append", default=[], help="installed Ollama model served through Pi")
    parser.add_argument("--hosted", help="explicit provider/model configured in Pi")
    args = parser.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    try:
        with args.out.open("x", encoding="utf-8") as file:
            file.write('{"schema_version":1,"status":"started"}\n')
    except FileExistsError:
        parser.error("--out must identify a new evidence file")

    start = time.perf_counter()
    evidence = {
        "schema_version": 1,
        "status": "in_progress",
        "model_runs": [],
        "untested": ([] if args.hosted else ["hosted frontier comparison"]),
        "limitations": [
            "One trial per model and phase; no ranking or causal effect estimate.",
            "The model chooses test and correction candidates within a fixed domain.",
            "Pi reports provider token accounting. Local dollar cost is unmeasured; energy and hardware costs are excluded.",
        ],
        "environment": {
            "docker": subprocess.check_output(["docker", "version", "--format", "{{.Server.Version}}"], text=True).strip(),
            "compose": subprocess.check_output(["docker", "compose", "version", "--short"], text=True).strip(),
            "image_id": subprocess.check_output(
                ["docker", "image", "inspect", "--format", "{{.Id}}", "programmer-ie-crypto-lab:stage2"], text=True
            ).strip(),
            "pi": subprocess.check_output([*pi_command(), "--version"], text=True).strip(),
            "orchestration_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "dockerfile_sha256": hashlib.sha256((ROOT / "Dockerfile").read_bytes()).hexdigest(),
            "compose_sha256": hashlib.sha256((ROOT / "compose.yaml").read_bytes()).hexdigest(),
        },
    }
    try:
        evidence["verification"] = lab("verify")
        evidence["benchmark"] = lab("benchmark")
    except (subprocess.SubprocessError, ValueError) as error:
        evidence["status"] = "lab_failed"
        evidence["error"] = str(error)
        if isinstance(error, subprocess.CalledProcessError):
            evidence["diagnostic"] = error.stderr
        save(args.out, evidence)
        raise
    save(args.out, evidence)
    for index, name in enumerate(args.local):
        model = model_identity(name)
        phases = ("A", "B", "C") if index == 0 else ("B", "C")
        record_model(evidence, args.out, model, name, True, phases)
    if args.hosted:
        record_model(evidence, args.out, args.hosted, args.hosted, False, ("A", "B", "C"))
    if not args.local:
        evidence["untested"].append("local model comparison")
    evidence["total_wall_seconds"] = round(time.perf_counter() - start, 3)
    evidence["status"] = (
        "verification_completed_model_run_failed"
        if any(run["status"] != "completed" for run in evidence["model_runs"])
        else "completed"
    )
    save(args.out, evidence)


if __name__ == "__main__":
    main()
