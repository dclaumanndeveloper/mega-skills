---
name: debug-adapter-development
description: "Use when implementing Debug Adapter Protocol (DAP) adapters for breakpoints, stepping and runtime inspection in editors. Use para desenvolver adaptadores de depuração DAP com pontos de parada condicionais, execução passo a passo e inspeção de pilha e variáveis."
---

# Debug adapter development

## Part 1 — Analysis and planning

1. Identify the language, runtime, debugger API, editor versions, launch and attach permissions. Obtain a minimal reproducible program.
2. Map source paths, generated positions, line bases, threads, frames and scopes to DAP. Separate static editor features (LSP) from paused runtime state.
3. Trace launch, configuration, stop, resume and disconnect. Define ownership of launched processes and preserve attached processes by default.
4. Set limits for evaluation time, variable depth, memory, stop latency and sensitive data exposure.

In **read-only mode**, write only reports. Do not launch or attach. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Frame JSON with Content-Length in bytes on stdio. Correlate request_seq, negotiate capabilities in initialize and emit initialized when ready for breakpoints.
2. Replace breakpoints per source, verify executable positions and restrict conditions to a side-effect-free grammar. Wait for configurationDone when negotiated.
3. Implement continue, next and supported stepIn/stepOut operations. Emit stopped with reason and thread. Resolve stackTrace → scopes → variables and expire handles on resume.
4. Allow only bounded, read-only expressions. Reject calls and mutations. Redact secrets in logs and variable previews.
5. For authorized remote sessions, run the adapter over an authenticated SSH channel with pinned host identity and restricted account. Bind the runtime to loopback, check target ownership and close tunnels on disconnect. Test rejection of unauthorized access.
6. In VS Code and Cursor register contributes.debuggers with an executable and matching launch type. In Neovim use nvim-dap with an executable adapter and matching configuration. Check source mapping and stops in each client.
7. Test false conditions, stale references, unsupported requests and cleanup. Measure p95 stop latency and peak memory over repeated sessions against the planned limits.

## Local reference

From `scripts/` run `python3 -B test_adapter.py` with Python 3.10+. Configure `python3` with the absolute path to `adapter.py` as its argument, use launch and open `counter.demo` by absolute path.
The adapter simulates only the bundled counter starting at zero, one thread and one frame. It uses one-based positions, accepts conditions like `x == 1` and evaluates only `x`. No remote attach or arbitrary code execution.

## Delivery

Deliver the adapter, editor configurations, capability matrix, test results, measurements and limits. For a full review or audit, generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, render Markdown to PDF with summary, evidence, severity, actions and limitations.

### Example

Set a conditional breakpoint on line 2 with `x == 1`. Inspect Locals, step once and verify that x is 3 before continuing to termination.

## Related skills

- [language-server-development](../language-server-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
