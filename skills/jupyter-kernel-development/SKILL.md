---
name: jupyter-kernel-development
description: "Use when building custom Jupyter kernels for notebook cell execution, completion, inspection and rich outputs. Use para criar kernels Jupyter para linguagens próprias com execução de células, estado de sessão e visualização em notebooks."
---

# Jupyter kernel development

## Part 1 — Analysis and planning

1. Identify language, runtime, supported notebook clients, Python environment and existing interpreter or REPL. Define one cell's grammar and state lifetime.
2. Map kernel_info, execute, complete and inspect requests to runtime operations. Document shell replies, IOPub results and status, control messages, heartbeat and stdin policy.
3. Define state after errors, repeated cells, interrupts, reset and restart. Treat saved outputs and notebook metadata as untrusted inputs.
4. Define memory, time and output budgets. Isolate untrusted workloads in disposable workers with restricted credentials, filesystem and network. Protect connection files and keep local sockets on loopback.

In **read-only mode**, write only reports. Do not install kernels or run cells. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Use a maintained protocol library for framing, signatures and message correlation. Register a uniquely named kernelspec with absolute interpreter and entry point paths and the {connection_file} placeholder.
2. Route execution to a per-kernel runtime. Respect silent mode, counts and input permissions. Send structured errors and return to idle. Keep completion and inspection free of side effects.
3. Provide text/plain fallback, escaped HTML tables and bounded SVG or PNG charts. Avoid active content. Test clients that display different MIME alternatives.
4. Handle interrupts, terminate stalled workers and release resources on shutdown. Confirm that restarting clears state and independent kernels never share bindings.
5. Select the environment and kernel in JupyterLab and VS Code. Run a trusted notebook from a cold start, repeat cells out of order, interrupt, restart and compare results. Record client versions and untested paths.

## Executable reference

Keep the sibling REPL skill installed. From `scripts/` in a fresh Python 3.12 virtual environment run `python -m pip install -r requirements.txt`, then `python test_kernel.py`. The test uses a temporary kernelspec and local sockets.
Run `python kernel.py --install` once in that environment. Select Mega Integers in `example.ipynb`. Remove its printed kernelspec directory before moving the scripts or deleting the environment.
Use one integer expression or assignment per cell, up to 512 characters. Use `:vars` for a table or signed bars in alphabetical order, capped at 100 units, and `:reset` to clear bindings. This local demo has no OS sandbox.

## Delivery

Deliver the kernel, installation and removal steps, notebook, client matrix, tests and limitations. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, adapt the runtime interface or install the sibling REPL for the demo. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Set total to 21 in one cell and evaluate total*2 in another. Expect 42. Restart the kernel and confirm that total is undefined.

## Related skills

- [repl-and-interactive-console-development](../repl-and-interactive-console-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [hands-on-lab-autograding](../hands-on-lab-autograding/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
