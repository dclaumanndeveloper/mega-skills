---
name: windows-wsl-setup
description: Use when installing WSL on Windows, diagnosing an existing WSL distribution, migrating from WSL 1 to WSL 2, or configuring Git, Docker, and VS Code for WSL development. Use também para diagnosticar WSL no Windows, instalar distribuições e configurar Git, Docker e VS Code.
---

# WSL development environment on Windows

Choose installation or diagnosis based on the computer's current state. For each command, specify whether it runs in Windows PowerShell or the Linux distribution's terminal.

**Execution mode.** For reviews and audits, work in read-only mode and deliver an assessment and prioritized plan. Change files, CI, deployments, or the environment only when the request explicitly authorizes implementation.

## 1. Verify the environment

- Confirm the Windows version, virtualization support, permissions, and applicable policies. In PowerShell, check `wsl --status`, `wsl --version`, and `wsl --list --verbose` when available. If a command is unavailable, consult the installed version's help and official prerequisites.
- Identify the intended distribution, current installation versions, relevant data, and tools the project requires. Preserve individual settings and keep credentials private.

## 2. Install or repair

| Situation | Action |
| --- | --- |
| New installation | Check `wsl --list --online` and run `wsl --install -d <Distribution>` in PowerShell with elevation when required. Use the project distribution or Ubuntu LTS by default. If a reboot is pending, save in-progress work, record where to resume, and restart only when authorized. Open the distribution, create the Linux user, and verify its version with `wsl --list --verbose`. |
| Existing WSL 1 distro | Check whether WSL 2 is required and supported. Verify free space and use `wsl --export` to prepare a protected backup outside the distribution. Verify the backup before converting with `wsl --set-version <Distribution> 2`. The command `wsl --set-default-version 2` affects future installations. |
| Installation error | Capture the error and locate the affected layer, such as Windows, virtualization, WSL, the distribution, networking, storage, or tooling. Consult version-specific docs and prefer reversible fixes. Before shutting down WSL or restarting Windows, verify authorization and preserve running work. |

If conversion fails, retain the distribution and backup. Diagnose the cause. When testing recovery, import a distribution under a distinct name and verify its files before switching environments. Removing a distribution deletes its data and requires explicit authorization.

## 3. Configure tools

- **Git:** Check `git --version` inside the distribution and use its package manager if installation is needed. Configure identity and authentication according to the project. Prefer the Linux filesystem for repositories used mostly by Linux processes. Follow `.gitattributes` and existing conventions.
- **Docker:** Identify the backend. For Docker Desktop, enable the WSL 2 backend and integration for the intended distribution in Windows settings. Inside Linux, check `docker context show` and `docker version`. If a Linux daemon already exists, identify which daemon should serve the project and preserve its data. Limit exposure of the Docker socket and API.
- **VS Code:** Enable the WSL extension in Windows VS Code. Run `code .` from the Linux project directory. Check that the remote indicator shows the distribution and that the integrated terminal runs Linux commands.
- **Project dependencies:** Install runtimes and tools using repository instructions and versions. Preserve existing settings in `.wslconfig` or `/etc/wsl.conf` and document the scope of changes.

## 4. Verify and deliver

Verify the distribution starts with the expected version and user. Check in-scope Git, Docker, and VS Code functionality and run a project development command when available. Report the distribution, version, verified tools, and pending restart, permissions, or policy issues. Use `Severity | Source | Evidence | Applicability/Status | Recommended action` for findings.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a Windows development environment, install WSL 2 with a distribution, keep projects in the Linux filesystem, configure Git, Docker, and VS Code, and verify that the project builds there.

### Official references

- [Install WSL](https://learn.microsoft.com/windows/wsl/install)
- [WSL commands](https://learn.microsoft.com/windows/wsl/basic-commands)
- [WSL troubleshooting](https://learn.microsoft.com/windows/wsl/troubleshooting)
- [Docker Desktop with WSL](https://docs.docker.com/desktop/features/wsl/)
- [VS Code with WSL](https://code.visualstudio.com/docs/remote/wsl)
