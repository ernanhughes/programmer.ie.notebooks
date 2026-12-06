# Compare the same cryptographic function

| Construction and job | Mathematical basis and maturity | Test, verification and integration questions |
|---|---|---|
| X25519 key agreement | Elliptic-curve group operation with a classical discrete-log assumption. Long-deployed, publicly specified in RFC 7748. A sufficiently capable quantum computer would defeat that assumption. | RFC vectors, multiple libraries and verified implementations such as HACL*. Agreeing on a secret and authenticating the peer are separate protocol jobs. In the benchmark one peer receives the other peer's 32-byte public share. |
| ML-KEM-768 key establishment | Module-LWE-related assumptions. Published as FIPS 203, with extensive public analysis; its mathematical family is newer in deployment than X25519. The structured lattice gives efficiency and shares research exposure with other structured-lattice schemes. | FIPS specification and NIST ACVP tests, maintained implementations and published research code. Require evidence for each version, backend and compiled path. TLS RFC 10024 defines a hybrid profile with X25519. Public key 1,184 bytes and ciphertext 1,088 bytes. |
| Ed25519 signatures | Edwards-curve arithmetic and a classical discrete-log assumption with scheme-specific hash and encoding requirements. RFC 8032 specifies the algorithm and vectors. | Independent libraries and verified components such as HACL*. Match context and strict decoding behaviour to the protocol. Public key 32 bytes and signature 64 bytes. |
| ML-DSA-65 signatures | Module lattice assumptions, including problems related to finding short solutions. FIPS 204. It diversifies away from elliptic-curve assumptions but shares some analytic exposure with other structured-lattice constructions. | Published standard, ACVP and multiple implementations, with verification coverage dependent on the implementation. Check the protocol's signing, certificate and verification profiles separately. Public key 1,952 bytes and signature 3,309 bytes. |
| SLH-DSA signatures | Hash-based, stateless signatures with a different mathematical basis and different size, latency and bandwidth tradeoffs. Standardised in FIPS 205. | Compare a specific parameter set and implementation for the same signing use. It was not benchmarked in this run. |

Individual implementations can share an OpenSSL backend, so two bindings with the same backend provide limited independence. Verified primitives have a defined proof scope. A wire deployment also depends on message encodings, negotiation, entropy, credentials and update paths. Avoid treating algorithm agility as a reason to accept arbitrary fallback. Test which group or signature the deployed protocol uses, retire the superseded profile on a defined schedule, and plan for peers or devices that cannot upgrade together.

## Benchmark method

The benchmark checks shared secrets and signatures once before timing. Each operation receives 30 warm-up calls and seven batches of 400 calls. It reports the median of those batch means in microseconds per API call, along with every batch measurement. Existing synthetic keys are reused. The signature message is fixed at 96 bytes. The measurement includes Python call overhead and excludes key generation, wire traffic, certificates and concurrency. The verifier records the CPU model, versions of Python, OpenSSL and the Python binding, plus the container identity. This is a single environment, with no side-channel assessment or claim about the relative costs of deployed protocols.

| Operation | Median µs per call |
|---|---:|
| X25519 one endpoint | 22.42 |
| ML-KEM-768 encapsulate | 17.57 |
| ML-KEM-768 decapsulate | 25.09 |
| Ed25519 sign | 24.32 |
| Ed25519 verify | 72.05 |
| ML-DSA-65 sign | 584.46 |
| ML-DSA-65 verify | 110.11 |

These are observations from the main evidence record on an Intel Core i9-12900KF with WSL2 Linux amd64, Python 3.13.18 and cryptography 50.0.1 using OpenSSL 4.0.2. The KEM operations have different roles. Neither individual operation is the latency of a full exchange.

See [the observed samples](evidence/hkdf-001.json), [the benchmark program](bench.py) and [the implementation report](report.md).

Sources: [RFC 7748](https://www.rfc-editor.org/rfc/rfc7748.html), [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032.html), [RFC 10024](https://www.rfc-editor.org/info/rfc10024/), [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final), [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final), [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final), [ACVP](https://pages.nist.gov/ACVP/), and [HACL* and EverCrypt](https://hacl-star.github.io/).
