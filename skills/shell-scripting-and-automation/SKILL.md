---
name: shell-scripting-and-automation
description: "Use when writing, reviewing, or hardening shell scripts (Bash, POSIX sh, PowerShell) for automation: safety, portability, quoting, error handling, idempotence, and testing. Use para escrever, revisar e reforçar scripts de shell (Bash, POSIX sh, PowerShell) em automações: segurança, portabilidade, aspas, tratamento de erros, idempotência e testes."
---

# Shell scripting and automation

This skill covers **shell scripts** for automation, CI, and operations. See `../cli-design-and-development/SKILL.md` for command-line tools with public contracts, `../reproducible-development-environments/SKILL.md` for development environments, `../windows-wsl-setup/SKILL.md` for WSL, `../ci-cd-workflow-hardening/SKILL.md` for pipelines, and `../injection-and-ssrf-prevention/SKILL.md` for injection prevention. Consider a general-purpose language when the script grows to handle complex logic, structured data, or extensive tests.

## Part 1 — Reading and assessment

1. Identify the interpreter (Bash, POSIX `sh`, or PowerShell), versions, and target platforms, including Linux, macOS, Windows, Alpine/BusyBox, and containers as applicable. Record the purpose, permissions, and effects on data or services.
2. Review error and exit-status handling, cleanup with `trap`, unset variables, and failures in pipelines and command substitutions. Understand the limits of `set -euo pipefail` before relying on it.
3. Review quoting, globbing, word splitting, names with spaces or leading hyphens, unsafe interpretation of user input, and predictable temporary filenames. Use `mktemp` where supported.
4. Check for secrets exposed through arguments, history, or logs, execution of unverified downloads, untrusted `PATH` entries, unnecessary privilege escalation, and insecure file permissions. See `../secrets-and-credential-management/SKILL.md`.
5. Review portability and idempotence. Check Bash-specific features in POSIX scripts, GNU and BSD differences, line endings, encoding, and whether running the script twice is safe. Verify state before creating or deleting resources.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Perform the review without running the script or changing files.

## Part 2 — Implementation and validation

1. Run the appropriate static analysis and formatting checks, such as ShellCheck and `shfmt` for shell or PSScriptAnalyzer for PowerShell. Resolve or justify warnings.
2. Quote expansions, use `--` before variable operands where supported, validate inputs, and provide clear errors on `stderr` and useful exit codes. Support `--dry-run` for destructive operations.
3. Make the script safe to rerun. Use `trap` for cleanup where supported and create temporary files safely.
4. Test in an isolated directory or container on declared platforms and interpreters. Cover spaces and special characters in filenames, mid-run failure, missing dependencies, and repeated execution. Use a tool such as Bats for automated shell tests.
5. Integrate checks into CI and document usage, dependencies, and effects.

## Deliverables

Deliver the corrected script, analysis results, test results by platform, known limitations, and outstanding checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a cleanup script, require a nonempty target directory, quote it, and verify that it is within the approved root before removing files. Offer `--dry-run` and test with a directory name containing spaces.

## Related skills

- [workflow-automation-and-integrations](../workflow-automation-and-integrations/SKILL.md) for workflows that connect systems.

In a partial installation, apply the equivalent minimum checks and record any pending work.
