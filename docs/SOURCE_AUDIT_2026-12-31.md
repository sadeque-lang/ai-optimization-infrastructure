# Source audit — first pass (2026-12-31)

## Scope and method

This is a first-pass audit of the 39 inherited source rows in the original AI Optimization Master Bundle. Each supplied URL was compared with accessible primary/vendor documentation, repository metadata, paper text or indexed video metadata where available. The ledger records the row-level result.

This is **not** a claim that all 39 sources have been fully peer-reviewed or independently reproduced. “Source verified” means the page/repository/video exists and its broad subject is consistent. Quantitative claims are separately qualified. Repository stars, downloads and feature availability are time/version sensitive.

## High-confidence findings

- Anthropic's agent workflow article supports routing, parallelization, orchestrator-workers and evaluator-optimizer patterns.
- Anthropic reports a 40% task-completion-time decrease after tool-description ergonomics work in its own multi-agent research system. This is vendor-reported, not an independent replication.
- LangChain's Deep Agents article explicitly documents summarization at 85% context-window use by default and recoverable history files.
- The AURA paper at arXiv:2612.30753v1 exists. Its Table V reports 0.7083 on Multi-Turn and 0.6250 on RAG; its text reports over 67% step-limit exhaustion for sequential ReAct/Reflexion runs. This is one enterprise customer-service simulation study, not a general benchmark of agent architectures.
- The SGLang paper reports up to 6.4x throughput and up to 3.7x lower latency across selected workloads. Treat these as best-case paper results.
- Liger-Kernel reports >20% average throughput improvement and 60% lower GPU memory use. Its README specifies a benchmark setup (LLaMA 3-8B, batch 8, bf16, AdamW, gradient checkpointing, FSDP1 on 8 A100s); avoid generalizing this to other models/hardware.
- FlashAttention-3 reports 1.5–2.0x speedup on H100; its canonical code repository is Dao-AILab/flash-attention. The bundle's “togethercomputer/flash-attention-3” attribution should be corrected.
- Anthropic's Contextual Retrieval post reports 49% fewer failed retrievals with contextual embeddings+BM25 and 67% with reranking, under its own evaluation conditions.
- Anthropic's eval guidance recommends starting with 20–50 tasks drawn from real failures; this is a practical heuristic, not a universal sample-size theorem.
- The lm-evaluation-harness README confirms 60+ academic benchmarks and its use as the backend for Hugging Face's Open LLM Leaderboard.

## Items requiring correction or caution

1. **DSPy row 8:** the repository exists, but the claimed 6.1M monthly downloads and specific 0.41-to-0.63 RAG F1 improvement were not substantiated in the inspected primary source. Remove those numbers unless a traceable benchmark/download source is attached.
2. **Wise Hustlers row 15:** the article contains the 112ms-to-29ms result at 85% shared prefix, but it is a secondary self-reported benchmark. Keep it as a hypothesis only until the raw harness, model/runtime versions and workload are reproducible.
3. **DeployBase row 16:** the article describes a 10-run A100 setup, but the 3,500 tok/s and engine comparisons remain secondary, non-reproduced claims. Do not use them as routing thresholds.
4. **PagedAttention explainer row 17:** the author labels the page an educational first edition and attributes the 20–40% to ~96% utilization and 2–4x throughput figures to the original SOSP PagedAttention paper. Cite Kwon et al. directly for quantitative claims.
5. **Llama.cpp row 13:** GBNF constrained decoding is documented; the claimed universal 75–90% model-footprint reduction and CPU scaling efficiency are not supported as general results by the inspected page.
6. **Axolotl row 22:** the project release notes report Async GRPO up to 58% faster steps. Keep this as a project-reported, workload-specific figure, pending benchmark setup.
7. **Ragas row 34:** the project has moved to `vibrantlabsai/ragas`; the old `explodinggradients/ragas` path is stale. The current repository supports RAG/LLM evaluation. Cite the EACL 2024 paper separately for peer-review and metric definitions.
8. **Langfuse row 37:** OpenTelemetry observability, Topics (beta), prompt/skill management, evaluations and AI Gateway are confirmed. “Zero-latency” should be removed or changed to “caching designed to minimize added latency.”
9. **Video rows 9, 18 and 29:** the exact supplied IDs/titles were not confirmed in the indexed review; keep pending. **Row 38:** the direct watch page confirms the title, but the content was not accessible for review, so tutorial details remain unverified.
10. **Row 20 implementation link:** use `https://github.com/Dao-AILab/flash-attention` for the FlashAttention codebase rather than the bundle's “togethercomputer/flash-attention-3” attribution.

## Status accounting

- 39/39 rows now have an explicit first-pass status in `data/source_verification_ledger.csv`.
- A source/page existing is not the same as its quantitative claim being independently verified.
- Several items are only partially supported, secondary, stale/moved, or pending video inspection.
- No benchmark in this report was independently reproduced on the user's infrastructure.

## Next audit pass

1. Open and review the four pending video sources.
2. Check all remaining repository feature claims against versioned READMEs/docs.
3. Attach original benchmark tables, hardware, software versions, batch sizes, sequence lengths and scripts to every performance claim.
4. Replace unsupported dynamic star/download counts with dated snapshots or remove them.
5. Promote only reproducible, task-relevant findings into the master playbook; retain all others as discovery leads.
