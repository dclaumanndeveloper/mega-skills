---
name: local-llm-inference
description: "Use when running local language models offline on CPU or GPU with Ollama, llama.cpp or vLLM, selecting quantized weights or diagnosing VRAM exhaustion and slow inference. Use para rodar LLMs locais no computador ou servidor, dimensionar RAM e VRAM, escolher quantização e acelerar inferência offline."
---

# Local language model inference

## Part 1 — Reading and sizing

1. Record the OS, CPU architecture, available RAM, GPU backend and driver, free VRAM or unified memory, disk space and competing workloads. Identify the task, input and output lengths, peak parallel requests, latency target and offline requirements.
2. Check the model license, source, revision, tokenizer, chat template and supported formats. Compare Ollama for managed local models, llama.cpp for GGUF and partial GPU offload, and vLLM for concurrent serving on supported hardware. Verify compatibility against the installed release.
3. Estimate weight storage as parameter count times effective bits per weight divided by eight. Budget separately for quantization metadata, runtime buffers, KV cache at the target context and concurrency, and OS headroom. Count shared memory once. Report assumptions and measure peak usage before recommending a configuration.
4. In read-only mode deliver a compatibility matrix and findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Stop before downloads, installations or service changes.

## Part 2 — Implementation and testing

1. Reuse the existing environment or isolate dependencies. Pin the runtime and model revision, verify artifact integrity against a trusted source and keep remote model code disabled by default. For offline environments stage all required files before disconnecting.
2. Start with a loopback listener, one request and a bounded context. Verify the loaded model identity, effective CPU/GPU placement, template and stop tokens. Test a short request through the application's client. For local-only tasks disable cloud fallback and check that inference works with outbound access blocked.
3. Benchmark fixed prompts with identical generation settings. Separate cold load, warm time to first token, output tokens per second, peak RAM/VRAM and errors. Increase context and concurrency gradually. Compare answer quality on representative tasks before accepting a smaller quantization or faster configuration.
4. Exercise long inputs, cancellation, overload and restart. On memory pressure reduce concurrency or context within task requirements, adjust offload or compare a smaller model. Verify recovery, restore the previous configuration if acceptance criteria fail and stop temporary services.

## Deliverables

Deliver reproducible commands, versions, model identity, measured results versus estimates, quality trade-offs and rollback steps. Use [LLM observability](../llm-observability-and-cost-control/SKILL.md) for ongoing metrics. In a partial installation record equivalent local measurements and pending checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an offline assistant on an 8 GiB GPU, compare two compatible GGUF quantizations with llama.cpp. Start at 2,048 tokens and one session, verify actual offload, then test the required context with two sessions. Keep only a configuration that fits memory and passes the same answer checks.
