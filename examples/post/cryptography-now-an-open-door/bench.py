"""Measure local primitive operations on synthetic keys and a fixed message."""

import statistics
import time

from cryptography.hazmat.primitives.asymmetric import ed25519, mldsa, mlkem, x25519


def time_operation(operation, iterations=400, repeats=7):
    for _ in range(30):
        operation()
    samples = []
    for _ in range(repeats):
        start = time.perf_counter_ns()
        for _ in range(iterations):
            operation()
        samples.append(round((time.perf_counter_ns() - start) / iterations / 1_000, 2))
    return {"median_us": statistics.median(samples), "batch_us_per_call": samples}


def benchmark():
    alice = x25519.X25519PrivateKey.generate()
    bob = x25519.X25519PrivateKey.generate()
    alice_public, bob_public = alice.public_key(), bob.public_key()
    assert alice.exchange(bob_public) == bob.exchange(alice_public)

    kem = mlkem.MLKEM768PrivateKey.generate()
    kem_public = kem.public_key()
    shared, ciphertext = kem_public.encapsulate()
    assert shared == kem.decapsulate(ciphertext)

    def signatures(key):
        public = key.public_key()
        message = b"independent verification" * 4
        signature = key.sign(message)
        public.verify(signature, message)
        return {
            "public_key_bytes": len(public.public_bytes_raw()),
            "signature_bytes": len(signature),
            "sign": time_operation(lambda: key.sign(message)),
            "verify": time_operation(lambda: public.verify(signature, message)),
        }

    return {
        "warmup_per_operation": 30,
        "iterations_per_batch": 400,
        "batches": 7,
        "signature_message_bytes": len(b"independent verification" * 4),
        "exclusions": ["key generation", "wire protocol", "certificate encoding", "network"],
        "X25519": {
            "public_share_bytes": len(alice_public.public_bytes_raw()),
            "one_endpoint_exchange": time_operation(lambda: alice.exchange(bob_public)),
        },
        "ML-KEM-768": {
            "public_key_bytes": len(kem_public.public_bytes_raw()),
            "ciphertext_bytes": len(ciphertext),
            "encapsulate": time_operation(kem_public.encapsulate),
            "decapsulate": time_operation(lambda: kem.decapsulate(ciphertext)),
        },
        "Ed25519": signatures(ed25519.Ed25519PrivateKey.generate()),
        "ML-DSA-65": signatures(mldsa.MLDSA65PrivateKey.generate()),
    }
