---
name: compiler-backend-and-native-codegen
description: "Use when building an ahead-of-time compiler backend for native code generation, instruction selection, register allocation and ABI correctness. Use para gerar código nativo a partir de uma representação intermediária, selecionar instruções, alocar registradores e fazer compilação cruzada."
---

# Compiler backends and native code generation

## Part 1 — Analysis and planning

1. Identify input IR, numeric semantics, observable errors and baseline interpreter. Reject unsupported operations before creating artifacts.
2. Choose the target triple, object format, assembler, linker and sysroot. Compare x86-64 System V, AArch64 AAPCS64 and RV64 psABI argument registers, preserved registers and alignment.
3. Map IR operations to target instructions or a maintained backend. Define legal operand widths, overflow behavior, calling convention, relocation model and debug locations.
4. Estimate register pressure from live ranges. Plan spill slots, prologue, epilogue and stack alignment. Record toolchain versions and available native or emulated targets.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Verify the IR and lower each operation to typed temporaries. Preserve evaluation order, intermediate traps and source locations. Never interpolate source text into assembler or shell commands.
2. Select instructions and allocate registers directly or delegate to the toolchain. Inspect assembly for unnecessary moves, spills, preserved registers, aligned calls and correct return paths.
3. Assemble objects, inspect architecture, symbols and relocations, then link with the target runtime. Keep build outputs separate and avoid overwriting existing files.
4. Cross-compile with matching compiler and sysroot. Check the executable on a target device or emulator and record which was used. Avoid comparing emulator timings with native performance.
5. Compare native results to the interpreter on shared inputs. Test invalid IR, boundaries, intermediate overflow and ABI calls. Benchmark optimization levels separately from process startup.

## Executable reference

Keep the sibling compiler installed. In `scripts/` on Linux with Python 3.10+ and GCC run `python3 -B native.py '2+3*x' build` then `./build/program 4`. Expect 14. Use a new output directory each time.
The adapter converts stack instructions into checked C temporaries. GCC handles instruction selection, registers and stack layout. Outputs are compute.c, compute.s, compute.o and program. The executable requires the target C runtime. It accepts one signed 64-bit integer x and exits with 1 for invalid input or 2 for arithmetic overflow.
Run `python3 -B test_native.py` and `python3 -B benchmark.py`. For ARM64 add `--cc aarch64-linux-gnu-gcc` to the build and run `qemu-aarch64 -L /usr/aarch64-linux-gnu build/program 4` with matching packages. Use riscv64 equivalents for RV64.

## Delivery

Deliver the backend, target matrix, ABI contract, reproducible build steps, equivalence tests, measurements and limits. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, install the sibling compiler or adapt lower to the local IR. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Build `(x+1)-1` with optimization enabled. Confirm the executable returns x for 4 and reports overflow for the maximum signed 64-bit value.

## Related skills

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [compiler-optimization-and-ir-development](../compiler-optimization-and-ir-development/SKILL.md)
- [assembler-and-linker-development](../assembler-and-linker-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
