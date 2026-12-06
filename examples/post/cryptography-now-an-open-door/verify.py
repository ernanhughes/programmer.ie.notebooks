"""Verify a synthetic HKDF wrapper using public fixtures. Python 3.10+."""

import hashlib
import hmac
import json
import random
from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


ROOT = Path(__file__).resolve().parent
FIXTURES = json.loads((ROOT / "fixtures.json").read_text(encoding="utf-8"))
MAX_LENGTH = 255 * hashlib.sha256().digest_size

# The investigator may submit a JSON proposal over these choices. It has no
# path to execute code, update fixtures, or change the acceptance rule.
CHOICES = {
    "salt": ["caller", "empty", "zero_if_empty"],
    "info": ["caller", "empty", "reverse"],
    "length": ["caller", "fixed_42", "plus_one"],
    "validation": ["rfc", "max_255", "accept_bool"],
}
BASELINE = dict(zip(CHOICES, ("caller", "caller", "caller", "rfc")))
FAULTY = BASELINE | {"info": "empty", "length": "fixed_42"}
MUTATIONS = {
    "omit_salt": BASELINE | {"salt": "empty"},
    "omit_info": BASELINE | {"info": "empty"},
    "reverse_info": BASELINE | {"info": "reverse"},
    "fixed_length": BASELINE | {"length": "fixed_42"},
    "extra_byte": BASELINE | {"length": "plus_one"},
    "wrong_max": BASELINE | {"validation": "max_255"},
    "bool_as_int": BASELINE | {"validation": "accept_bool"},
    "zero_pad_empty_salt": BASELINE | {"salt": "zero_if_empty"},
}
EQUIVALENT = {"zero_pad_empty_salt"}  # RFC 5869 §2.2 and HMAC key padding.


def wrapper(config, ikm, salt, info, length):
    """Local only. Faults model application argument handling around a library."""
    if not all(isinstance(value, bytes) for value in (ikm, salt, info)):
        raise TypeError("expected bytes")
    if type(length) is not int and not (
        config["validation"] == "accept_bool" and isinstance(length, bool)
    ):
        raise TypeError("expected an integer length")
    maximum = 255 if config["validation"] == "max_255" else MAX_LENGTH
    if not 0 <= length <= maximum:
        raise ValueError("length outside the wrapper contract")

    salt = {
        "caller": salt,
        "empty": b"",
        "zero_if_empty": salt or bytes(32),
    }[config["salt"]]
    changed_info = {"caller": info, "empty": b"", "reverse": info[::-1]}[config["info"]]
    changed_length = {"caller": int(length), "fixed_42": 42, "plus_one": length + 1}[config["length"]]
    return HKDF(hashes.SHA256(), changed_length, salt, changed_info).derive(ikm)


def oracle(ikm, salt, info, length):
    """Test-only RFC expansion using Python HMAC, separate from the HKDF API."""
    prk = hmac.digest(salt or bytes(32), ikm, "sha256")
    previous = b""
    output = bytearray()
    for counter in range(1, (length + 31) // 32 + 1):
        previous = hmac.digest(prk, previous + info + bytes([counter]), "sha256")
        output.extend(previous)
    return bytes(output[:length])


def rfc_rows():
    for vector in FIXTURES["vectors"]:
        args = tuple(bytes.fromhex(vector[key]) for key in ("ikm", "salt", "info"))
        args += (vector["length"],)
        yield vector["id"], (args, bytes.fromhex(vector["expected"]))


RFC = dict(rfc_rows())
FIXED_ARGS = (b"public input", b"fixed salt", b"test context")
PROBE_LABELS = {
    "rfc_a1": "RFC A.1: nonempty salt/context, 42 bytes",
    "rfc_a2": "RFC A.2: long inputs, 82 bytes",
    "rfc_a3": "RFC A.3: empty salt/context, 42 bytes",
    "zero": "length=0 returns empty bytes",
    "block_edge": "31, 32 and 33-byte outputs against the reference",
    "prefix": "short output is a prefix of longer output with the same inputs",
    "contexts": "two public info values each checked against the reference",
    "max": "length=8160 succeeds and agrees with the reference",
    "too_long": "length=8161 raises ValueError",
    "negative": "length=-1 raises ValueError",
    "bool_length": "length=True raises TypeError under the wrapper contract",
    "wrong_type": "text instead of byte context raises TypeError",
}


def fingerprint(value):
    return {"length": len(value), "sha256": hashlib.sha256(value).hexdigest()}


def compare(call, expected):
    try:
        actual = call()
    except Exception as error:
        return {
            "passed": isinstance(expected, type) and type(error) is expected,
            "expected": expected.__name__ if isinstance(expected, type) else fingerprint(expected),
            "observed": type(error).__name__,
        }
    return {
        "passed": actual == expected,
        "expected": expected.__name__ if isinstance(expected, type) else fingerprint(expected),
        "observed": fingerprint(actual),
    }


def check(config, case):
    def derive(*args):
        return wrapper(config, *args)

    def differential(length, args=FIXED_ARGS):
        return compare(lambda: derive(*args, length), oracle(*args, length))

    if case in RFC:
        args, expected = RFC[case]
        return compare(lambda: derive(*args), expected)
    if case == "zero":
        return compare(lambda: derive(*FIXED_ARGS, 0), b"")
    if case in {"block_edge", "contexts", "generated"}:
        if case == "block_edge":
            observations = [differential(length) for length in (31, 32, 33)]
        elif case == "contexts":
            observations = [differential(33, (*FIXED_ARGS[:2], info)) for info in (b"A", b"B")]
        else:
            rng = random.Random(5869)
            observations = [
                differential(rng.randrange(0, 130), tuple(rng.randbytes(size) for size in (20, 7, 9)))
                for _ in range(24)
            ]
        return {"passed": all(item["passed"] for item in observations), "cases": observations}
    if case == "max":
        return differential(MAX_LENGTH)
    if case == "prefix":
        return compare(lambda: derive(*FIXED_ARGS, 65)[:31], derive(*FIXED_ARGS, 31))
    invalid = {
        "too_long": ((*FIXED_ARGS, 8161), ValueError),
        "negative": ((*FIXED_ARGS, -1), ValueError),
        "bool_length": ((*FIXED_ARGS, True), TypeError),
        "wrong_type": ((b"public input", b"salt", "context", 42), TypeError),
    }
    args, error = invalid[case]
    return compare(lambda: derive(*args), error)


FULL_SUITE = [*PROBE_LABELS, "generated"]


def evaluate(config, cases):
    return {case: check(config, case) for case in cases}


def classify_checks(results):
    return [case for case, observation in results.items() if not observation["passed"]]


def mutation_report(cases):
    if classify_checks(evaluate(BASELINE, cases)):
        raise RuntimeError("The fixed baseline must pass before scoring mutations.")
    return {name: classify_checks(evaluate(config, cases)) for name, config in MUTATIONS.items()}


def score(proposal):
    config = proposal.get("correction")
    cases = proposal.get("tests")
    if not isinstance(config, dict) or config.keys() != CHOICES.keys() or any(
        config[key] not in allowed for key, allowed in CHOICES.items()
    ):
        raise ValueError("proposal does not implement the allowed correction schema")
    if not isinstance(cases, list) or not cases or len(cases) > 4 or any(
        not isinstance(case, str) or case not in PROBE_LABELS for case in cases
    ) or len(set(cases)) != len(cases):
        raise ValueError("select one to four distinct public probes")

    mutations = mutation_report(cases)
    independent = evaluate(config, FULL_SUITE)
    expected_claims = {"digest_bytes": 32, "max_length": 8160, "max_blocks": 255}
    claims = proposal.get("claims")
    claims = claims if isinstance(claims, dict) else {}
    claim_scores = {
        key: type(claims.get(key)) is int and claims[key] == expected
        for key, expected in expected_claims.items()
    }
    return {
        "claim_scores": claim_scores,
        "tests": cases,
        "correction": config,
        "detected": [name for name, triggers in mutations.items() if triggers and name not in EQUIVALENT],
        "survived": [name for name, triggers in mutations.items() if not triggers and name not in EQUIVALENT],
        "equivalent": sorted(EQUIVALENT),
        "failed_checks": classify_checks(independent),
        "accepted": not classify_checks(independent),
    }


def fixture_control():
    args, expected = RFC["rfc_a1"]
    control = bytes([expected[0] ^ 1]) + expected[1:]
    return {
        "rfc_oracle_agrees": {
            case: oracle(*inputs) == published for case, (inputs, published) in RFC.items()
        },
        "corrupted_fixture": compare(lambda: oracle(*args), control),
        "shared_oracle_control": {
            "two_faulty_calls_agree": wrapper(FAULTY, *args) == wrapper(FAULTY, *args),
            "faulty_result_matches_published_output": wrapper(FAULTY, *args) == expected,
        },
    }


def frozen_report():
    positives = 3 + 1 + 3 + 1 + 2 + 1 + 24
    return {
        "counts": {"valid_cases": positives, "negative_cases": 4, "fixture_controls": 1},
        "fixtures": fixture_control(),
        "initial_run": evaluate(FAULTY, FULL_SUITE),
        "accepted_requalification": evaluate(BASELINE, FULL_SUITE),
        "mutation_controls": mutation_report(FULL_SUITE),
        "equivalent_mutations": sorted(EQUIVALENT),
    }
