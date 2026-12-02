# Targeted primary-source checks

Checked 10 November 2026 against primary arXiv HTML, including original tables where identified below. This verifies transcription and scope, not reproducibility or the correctness of the papers. It does not imply a publisher-final PDF check. Retrieved versions and text hashes are in `jev-publication-source-receipts.json`.

| Chapter | Primary source | Check and disposition |
|---|---|---|
| 19 | [CORAL](https://arxiv.org/html/1901.07884) | Table 1 supports MORPH-2 MAE 2.64 versus 3.34. Retained the task-specific interpretation. |
| 19 | [Human preferences](https://arxiv.org/html/1706.03741) | Abstract supports the feedback fraction; discussion supports the qualitative ease-of-comparison observation. No formal consistency metric is asserted. |
| 20 | [Lost in the Middle](https://arxiv.org/html/2307.03172v3) | §2.3 contains the more-than-20% GPT-3.5-Turbo claim. Retained as a reported result for that setup. |
| 22 | [LOTUS v3](https://arxiv.org/html/2407.11418v3) | §5.3 Table 6 gives SciFact nDCG@10 0.765 versus reranker 0.741. Not directly comparable with the book's thresholded filtering. |
| 23 | [DocETL v3](https://arxiv.org/html/2410.12189v3) | Abstract and evaluation give 21–80% improvement in task-specific metrics; Tables 2–3 support the example and $1.58 sample optimisation cost. Corrected the mixed range. |
| 23 | [RankGPT](https://arxiv.org/html/2304.09542) | Table 5 supports initial-order sensitivity; Table 11 supports $0.596, rounded to about $0.60; Appendix H supports the model-specific 11/32-second timings. |
| 27 | [Prompt Cache v2](https://arxiv.org/html/2311.04934v2) | §5.2 supports TTFT ranges; Table 1 gives passage-retrieval 7.50 to 4.25. Retained the approximation caveat. |
| 27 | [SGLang v2](https://arxiv.org/html/2312.07104v2) | §6.2 supports 6.4x throughput, 3.7x latency, 50–99% benchmark cache hits and 52.4%/74.1% production observations. |
| 28 | [HELM](https://arxiv.org/html/2211.09110) | Introduction supports seven metric categories and the 30-model evaluation. No new performance comparison is made. |
| 28 | [Reproducible evaluation](https://arxiv.org/html/2405.14782) | Setup discussion, Table 1 and recommendations support the prompt/whitespace/variance argument. No evaluation was reproduced. |
| 29 | [RouteLLM v4](https://arxiv.org/html/2406.18665v4) | Table 6 gives 3.66x at 95% GPT-4 quality, 1.41x at 92%, and 1.49x at 87%. Quality qualifications remain. |
| 29 | [Hybrid LLM](https://arxiv.org/html/2404.14618) | Abstract and method support up to 40% fewer large-model calls and routing from predicted response quality. No live saving measured here. |
| 29 | [RouterBench](https://arxiv.org/html/2403.12031) | §4.3 gives 405,467 samples, 11 models and 8 datasets; §5.1 supports the zero-router baseline comparison. |
| 30 | [FrugalGPT](https://arxiv.org/html/2305.05176) | Table 3 gives savings 98.3%, 73.3% and 59.2% at the corresponding best individual model's accuracy. |
| 30 | [Quantile deferral](https://arxiv.org/html/2404.10136) | Abstract and §3–§4 support quantile features, post-hoc deferral and FLAN-T5 comparisons. No numerical gain added. |
| 31 | [Mozannar and Sontag](https://arxiv.org/html/2006.01862) | Theorem 1 states the convex consistent surrogate result; §6.4 explicitly studies limited expert labels. |
| 31 | [Madras et al.](https://arxiv.org/html/1711.06664) | §2.3 distinguishes variable deferral loss from constant rejection penalty; §5 reports medians of 5 runs and simulated decision-makers. |
| 33 | [Palimpzest](https://arxiv.org/html/2405.14696) | Introduction and evaluation support a reported plan with 3.3x runtime improvement and 2.9x lower cost. The result is plan-specific. |
| 33 | [Relational analytics](https://arxiv.org/html/2403.05821) | Abstract/introduction support up to 3.4x completion-time improvement and 32% cost reduction under the paper's workload/pricing setup. |
| 34 | [ReAct](https://arxiv.org/html/2210.03629) | Abstract supports interleaved reasoning/actions and Wikipedia interaction. Used for mechanism, not a measured comparison. |
| 34 | [PAL](https://arxiv.org/html/2211.10435) | Abstract supports generated programs, interpreter execution and the reported GSM8K result. Replaced promotional wording. |
| 34 | [Toolformer](https://arxiv.org/html/2302.04761) | Abstract supports learning which APIs to call, when and with which arguments. No benchmark figure used in this chapter. |
