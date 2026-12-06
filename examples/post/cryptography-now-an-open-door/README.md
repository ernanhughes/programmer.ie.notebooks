# Cryptographic Intelligence Lab

This companion to *Cryptography: Now an Open Door* tests a deliberately defective educational HKDF-SHA-256 wrapper using public inputs. It also checks a bounded arithmetic result in Lean, reproduces published P-256 seed bytes and measures selected cryptographic operations. It can run with or without a model.

The ZIP contains a crypto-lab subdirectory. Extract the archive, change into that directory, and run the commands below with Docker Engine and Docker Compose. The image targets Linux amd64. The first build downloads a pinned Python image, Python dependencies and an approximately 595 MB Lean archive checked against its release SHA-256. The running container has no network beyond loopback, a read-only root, a small temporary filesystem, no Linux capabilities, an unprivileged user, and bounded CPU, memory and process counts.

```sh
docker compose run --build --rm -T crypto-lab
docker compose run --rm -T crypto-lab benchmark
```

Both commands emit JSON results. To capture clean machine-readable output, run `docker compose build` first and omit `--build` from the verification command. A successful verification means the intended baseline passes, the faulty wrapper fails, the corrupted fixture is rejected, the expected non-equivalent mutations are detected, Lean checks the theorem, and Lean rejects the false statement.

## Run the model investigation

Install Pi and have an open-weight model already available on a local Ollama server at `127.0.0.1:11434`. The host runner uses only the Python standard library. The sample command uses the two models we tested. Replace the model names with your own installed models if needed.

```sh
python investigate.py --out evidence/my-run.json --local qwen2.5-coder:latest --local llama3.2:latest
```

The host runs Pi with a temporary local provider configuration and no built-in, extension or MCP tools. Pi sees a public specification summary and controlled probe outputs. It returns JSON containing numerical claims, up to four test choices and a proposed wrapper configuration. Only the Docker verifier runs tests or decides whether to accept a proposal. Release numbers, model digests, public prompts, responses, token accounting and observed timings are recorded in the evidence. Use a new filename to retain each run.

A configured Pi provider can be substituted using explicit `--hosted provider/model`. That option sends only the public experiment prompt and selected public outputs to the chosen provider. The default commands use local inference, with the initial image build as a separate online step. Any investigator capable of producing the same JSON can submit through `docker compose run --rm -T crypto-lab score` using standard input. See [the recorded study](report.md) for what was measured.

## Research architecture

| Responsibility | This implementation | Possible extension |
|---|---|---|
| Specify a claim and find prior work | Versioned contract, public RFC and fixed external fixtures | Separate literature and specification roles with independently checked citations |
| Investigate and propose | Pi selects tests and a candidate from a schema. The same interface accepts a compatible proposal from another investigator. | Add read-only mathematical expressions or proof proposals with their own checkers |
| Run experiments | Offline Docker laboratory with bounded, known test inputs | Separate images for SageMath or SymPy, EasyCrypt, Tamarin or ProVerif, and liboqs by workload |
| Verify and requalify | RFC vectors, a HMAC reference, seeded generated cases, negative checks, mutations and Lean | Add independently sourced vectors, additional implementations and platform-specific checks |
| Preserve outcomes | JSON record with file fingerprints, expected and observed evidence, proof diagnostics, benchmark samples and model rounds | Human reviewers can adjudicate unresolved findings or allocate a fresh budget |

The default image only includes tools that the current experiments exercise. The contract, fixtures and acceptance code are copied into the image. Model suggestions are values, never shell commands or code executed by the lab. The host writes evidence from standard output so the model and verifier do not need a writable source mount.

## Files

- [Investigation contract](investigation.json), [RFC fixtures](fixtures.json) and [verifier](verify.py)
- [Lean statement](verified.lean) and [rejected control](rejected.lean)
- [Mathematics notes](mathematics.md), [runnable demonstrations](mathematics.py) and [algorithm comparison](comparison.md)
- [Experiment and implementation report](report.md), [evidence record](evidence/hkdf-001.json) and [reusable research prompt](research-prompt.md)
