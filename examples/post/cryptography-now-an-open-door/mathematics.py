"""Reproduce the article's small arithmetic and public provenance examples."""

import hashlib
import math


def candidate_seed(timestamp, candidate_number):
    state = (timestamp << 16) | 0x330E
    result = bytearray()
    start = (candidate_number - 1) * 20
    for index in range(start + 20):
        state = (0x5DEECE66D * state + 0xB) % (1 << 48)
        if index >= start:
            result.append(state >> 40)
    return bytes(result)


def demonstrations():
    inverse = pow(7, -1, 17)
    assert 7 * inverse % 17 == 1
    public = pow(5, 6, 23)
    factor = next(n for n in range(2, math.isqrt(221) + 1) if 221 % n == 0)
    slope = (3 * 5**2 + 2) * pow(2, -1, 17) % 17
    x = (slope**2 - 2 * 5) % 17
    y = (slope * (5 - x) - 1) % 17
    noisy_candidates = [(12 - error) * inverse % 17 for error in (-1, 0, 1)]
    lattice_vectors = [[4 * a + b, 5 * b] for a, b in ((1, 0), (0, 1), (-1, 1))]
    fingerprints = [hashlib.sha256(label).hexdigest()[:2] for label in (b"1", b"12")]
    expected = bytes.fromhex("c49d360886e704936a6678e1139d26b7819f7e90")
    assert candidate_seed(871696354, 1842) == expected
    assert candidate_seed(871696355, 1842) != expected
    assert candidate_seed(871696354, 1841) != expected
    assert (factor, 221 // factor, public, x, y, noisy_candidates) == (13, 17, 8, 6, 3, [14, 9, 4])
    assert lattice_vectors == [[4, 0], [1, 5], [-3, 5]]
    assert fingerprints == ["6b", "6b"]
    return {
        "modular_inverse": inverse,
        "factorisation": [factor, 221 // factor],
        "modular_power": public,
        "point_double": [x, y],
        "noisy_candidates": noisy_candidates,
        "lattice_vectors": lattice_vectors,
        "truncated_hash_prefixes": fingerprints,
        "p256_seed": {"expected": expected.hex(), "observed": candidate_seed(871696354, 1842).hex(),
                      "different_timestamp": True, "different_candidate": True},
    }


if __name__ == "__main__":
    print(demonstrations())
