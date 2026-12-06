# HKDF-001 implementation and verification report

## What ran

The claim concerns whether a public educational wrapper passes byte inputs and lengths through to an HKDF-SHA-256 library and enforces a stated local API contract. RFC 5869 supplies the extraction and expansion rules, including a one-octet counter and three SHA-256 fixtures. The API additionally rejects Boolean and other non-integer lengths and non-byte inputs. The tested implementation uses the Python cryptography HKDF API. The checker uses a separate HMAC expansion, tested against the three published vectors. The two paths can still share lower-level cryptographic dependencies.

The Docker lab also executed the published P-256 seed reconstruction, its two negative controls and the arithmetic examples. It ran the positive and deliberately false Lean candidates. The benchmark uses X25519, ML-KEM-768, Ed25519 and ML-DSA-65 on public synthetic inputs with locally generated ephemeral benchmark keys. See [the comparison](comparison.md) and [the recorded sample times](evidence/hkdf-001.json).

## Failure, correction and requalification

| Check | Observation |
|---|---|
| Three published vectors | The separate HMAC reference matched all three. The defective wrapper mismatched A.1 and A.2 and passed A.3, where its hard-coded defaults happened to agree with the inputs. |
| Wrong expected output | A deliberate one-bit change to the A.1 expectation was rejected. This is a fixture failure. |
| Shared assumptions | Two calls to the defective wrapper agreed with each other on A.1 while disagreeing with the specified bytes. |
| Corrected wrapper | Passing the caller's context and length through restored agreement. The fixed verifier passed 35 valid cases, including 24 seeded differential cases, and four rejection cases. |
| Mutation testing | Eight controlled variations, seven non-equivalent detected, one equivalent survivor, zero invalid mutants, zero surviving non-equivalent mutants on the fixed suite. |
| Formal proof | Lean 4.35.0 accepted the general integer bound with `propext`, `Classical.choice` and `Quot.sound` reported. It rejected the 8,161-byte counterexample claim as false. |

| Mutation | Example probe that detected it |
|---|---|
| Omit salt | RFC A.1 |
| Omit context | RFC A.1 |
| Reverse context bytes | RFC A.2 |
| Force 42 bytes | RFC A.2 |
| Request one extra byte | RFC A.1 |
| Set the maximum to 255 bytes | The 8,160-byte valid boundary |
| Accept Boolean length | The explicit Boolean rejection case |
| Replace empty salt with 32 zero bytes | Equivalent under the RFC default and HMAC padding. Its survival was expected. |

The arithmetic theorem applies to natural-number lengths with 32 bytes per block and at most 255 blocks, including the zero-length case. It does not assert anything about cryptographic indistinguishability, runtime, entropy or side channels. Codex proposed the positive candidate. The verifier is the pinned Lean kernel plus the stated core axioms and the acceptance gate. The deliberately invalid statement compiles far enough for Lean to reject the proposition as false. A parser or import failure alone does not count as a successful negative control.

## Investigator comparison

Each configuration receives the same base task. A receives the specification summary and available probe menu. B also sees the outcome of two fixed Docker probes on the defective fixture. C receives the boundary observations and, when available, the most recent scorable proposal's probe outcomes and score. This is a feedback sequence. Qwen2.5-Coder and Qwen3.5 ran all three phases. Llama 3.2 ran B and C independently with the same lab and score rules.

The verifier scores three numeral claims and tests the wrapper configuration against a fixed regression suite. It separately measures which of the seven non-equivalent controlled defects the chosen probes identify. A correction can pass despite a wrong numerical claim or incomplete diagnostics. Editorial prose in the model's rationale is retained alongside the numerical score and is not scored as a fourth claim.

| Model and phase | Correct scored claims | Detected non-equivalent defects | Accepted correction | Pi wall time | Reported tokens |
|---|---:|---:|---|---:|---:|
| Qwen2.5-Coder A | 1/3 | 5/7 | Rejected | 4.313 s | 638 |
| Qwen2.5-Coder B | 1/3 | 6/7 | Rejected | 4.783 s | 1,017 |
| Qwen2.5-Coder C | 1/3 | 6/7 | Rejected | 5.146 s | 1,325 |
| Llama 3.2 B | — | — | Invalid choices and probe count | 4.154 s | 914 |
| Llama 3.2 C | — | — | Invalid JSON | 3.405 s | 890 |
| Qwen3.5 A | — | — | 180-second budget exhausted | — | — |
| Qwen3.5 B | — | — | Length stop, no proposal | 138.047 s | 4,096 |
| Qwen3.5 C | 0/3 | 5/7 | Accepted | 16.120 s | 1,500 |

The Qwen2.5-Coder B and C probe sets missed `bool_as_int`. The A probe set also missed `wrong_max`. The pilot's Qwen2.5-Coder round C submitted a passing configuration, had one of three correct numerical claims and detected six of seven mutations. Qwen3.5's passing correction missed both as well. It mistakenly blamed the failure on zeroing the salt. The fixed baseline verifier passed in all runs. An invalid output was unscorable.

The [main record](evidence/hkdf-001.json) contains the actual submitted proposals, invalid outputs, full mutation outcomes, timings, token counts where provided by Pi, and model digests. The [pilot record](evidence/hkdf-001-pilot.json) preserves the earlier feedback run. The [Qwen3.5 record](evidence/hkdf-001-qwen35.json) includes the timeout and length stop. Pi's local model configuration advertised a 480-token output limit, but the backend reported 3,244 output tokens in Qwen3.5 B. The verified model budget in this experiment is the host timeout.

One engineering attempt also exposed a verifier reporting bug. The Python gate initially required Lean to report zero axioms even though `omega` uses ordinary Lean core axioms. The gate now checks the pinned theorem and its allowed axiom set and continues to reject `sorryAx`. A separate controller attempt treated elapsed time as a probe result. The revised controller distinguishes metadata from test outcomes and persists evidence after every completed round. The early controller attempt ended before it wrote a standalone result file.

## Reproduce and extend

The [lab instructions](README.md) give the exact Docker and Pi commands and explain how to replay the same experiment. The evidence records the checked file SHA-256 hashes, runtime versions and Docker image ID, execution platform, model weights, timings and test observations. The verifier reported user ID 65534, a read-only root, loopback only, no effective capabilities and `no-new-privileges`. It reads code from its image and writes its report to standard output. The host writes results to a caller-supplied new file.

A hosted frontier model was not tested because the checked Pi providers had no ready credentials. No cost was metered for local inference and electricity and hardware costs were not measured. The study was a small pilot with a repeat for Qwen2.5-Coder, and it constrains proposals to an allowed menu of behaviours. It cannot establish a model ranking or claim that a local model can reproduce published frontier cryptanalysis. For a comparison of model capability, use the same test and feedback policy across independently selected models, repeat enough trials to report variability, add held-out investigations and record tool, time, token and cost budgets.
