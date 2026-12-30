# Hugging Face Integration

**Account:** `sadeque-lang`  
**Evaluation registry:** https://huggingface.co/datasets/sadeque-lang/aiopt-evaluations  
**Visibility:** Private  
**Purpose:** model discovery, reproducible evaluation records, and optional cloud compute.

## What is connected

The Hugging Face integration authenticated successfully as `sadeque-lang`. The credential exposed repository read/contribute and Jobs scopes. No token value is stored in this repository.

At initial inspection:
- No existing models, datasets, or Spaces were listed under this account.
- No existing Hugging Face Jobs or scheduled Jobs were listed.
- No cloud jobs were launched during setup.
- A private dataset repository was created to hold benchmark schemas and future evaluation records.

## Evaluation registry

The private dataset repository contains:
- `README.md` — evaluation policy, tracks, and candidate discovery notes.
- `schemas/evaluation_record.schema.json` — JSON Schema for repeatable model/workflow results.

Keep benchmark inputs and task fixtures in this Git repository; publish only non-sensitive results to the private HF registry. Do not upload credentials, user data, proprietary game assets, or unlicensed datasets.

## Initial model discovery

Hub search returned the following coding-model candidates. These are discovery results, not quality endorsements or benchmark winners.

| Model | Approx. parameters | Discovery notes |
|---|---:|---|
| `Qwen/Qwen3-Coder-30B-A3B-Instruct` | 30.5B total | Apache-2.0 tag; Hub listing showed a live Bedrock provider |
| `Qwen/Qwen3-Coder-Next` | 79.7B | Apache-2.0 tag; larger candidate, not a default local target |
| `unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF` | 30.5B | GGUF quantized candidate; inspect exact files and model card before choosing a quantization |

Model size alone does not establish practical memory needs. Check architecture, quantization, context length, runtime support, and actual hardware before attempting local inference.

## Roblox-specific Space discovery

Search surfaced several public Roblox/Luau code-generation demos. Most had little or no engagement; one result had a runtime error and another was sleeping. Treat these as leads for inspection only, not production dependencies. The project should prefer the maintained Studio MCP + Rojo workflow over unreviewed third-party Spaces.

## Cloud compute price snapshot

The live Jobs catalog returned these indicative rates (USD/minute):
- CPU Basic, 2 vCPU / 16 GB RAM: $0.000167
- CPU Upgrade, 8 vCPU / 32 GB RAM: $0.0005
- Nvidia T4 small, 16 GB VRAM: $0.006667
- Nvidia A10G small, 24 GB VRAM: $0.016667
- Nvidia A100 large, 80 GB VRAM: $0.041667

Rates and availability can change. GPU jobs are paid. Require a defined task, runtime estimate, and budget before starting them. CPU Basic is also metered; use local CI or free public inference first where practical.

## Next implementation steps

1. Add benchmark tasks for Python/CI repair, Luau feature implementation, and multi-file agent issue completion.
2. Define a small, fixed evaluation set and deterministic test harness.
3. Test a compact local model first; do not assume a 30B/80B model is appropriate for the user's hardware.
4. Compare hosted inference and local inference using successful task cost, retries, latency, regression rate, and human repair time.
5. Save only reproducible, non-sensitive evaluation records to the private dataset repository.
6. Add scheduled HF Jobs only if a measured recurring workload justifies the spend.

## Verification status

- Authentication: verified.
- Private evaluation registry: created and initial schema committed.
- Model/Space discovery: performed.
- Existing Jobs: none found at initial inspection.
- Benchmark execution: not yet performed.
- Paid cloud compute: none launched as part of this integration.
