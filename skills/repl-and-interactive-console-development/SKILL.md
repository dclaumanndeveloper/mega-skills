---
name: repl-and-interactive-console-development
description: "Use when building a REPL or interactive console with session state, multiline input, history and completion. Use para desenvolver consoles interativos REPL com sessões isoladas, histórico, autocompletar e avaliação restrita de expressões."
---

# REPL and interactive console development

## Part 1 — Analysis and planning

1. Identify runtime, parser, terminal capabilities, trust boundaries and whether input comes from people or pipes. Reuse the language implementation.
2. Specify prompts, continuation rules, commands, inspection, errors, cancellation, reset and EOF. Separate incomplete input from invalid syntax.
3. Define per-session ownership of bindings, pending input, completion and history. Decide which data may persist, where and for how long.
4. Budget input, nesting, work, memory, time and output. For untrusted programs plan isolated workers with OS quotas, denied ambient privileges and external termination.

In **read-only mode**, write only reports and do not execute submitted expressions. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Separate reading, parsing, evaluation and display. Buffer incomplete statements, clear failed input and commit bindings only on success. Keep diagnostics on stderr.
2. Allow only specified syntax, types and operations. Reject unsupported nodes before any effects. Keep completion and inspection free of user callbacks.
3. Offer opt-in private history with bounded retention and exclusions for sensitive input. Never replay saved input on startup. Separate users and projects.
4. Cancel pending input on interrupt. On reset release session resources and clear bindings. Define cleanup for worker timeout, disconnect and EOF.
5. Test terminal and piped input, malformed expressions, multiline recovery, completion, history permissions, limits and concurrent session isolation. Verify latency and peak memory against the plan.

## Executable reference

In `scripts/` on Linux with Python 3.10+ and readline, run `python3 -B test_console.py` and `python3 console_demo.py`. Use Tab for names, parentheses for continuation and `:vars`, `:cancel`, `:reset`, `:quit` for control.
Use `--history PATH` only in a trusted private directory with one writer. Up to 100 lines persist on normal exit in plaintext. Prefix each sensitive line with a space to omit it. Reset retains history.
The local demo supports integer assignments, +, -, *, // and unary minus. Limits include 512 characters, 32 variables, 128-bit magnitudes and a cooperative 100 ms evaluation deadline. Session state is separate within one process. No OS sandbox or hard memory limit is provided.

## Delivery

Deliver the console, command reference, security boundaries, tests, measurements and pending work. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Enter `x=(1+` then `2)*3` on the next line. Verify 9, try `x=1//0` and confirm `:vars` still shows 9. A second session must start empty.

## Related skills

- [cli-design-and-development](../cli-design-and-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [debug-adapter-development](../debug-adapter-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [jupyter-kernel-development](../jupyter-kernel-development/SKILL.md)
