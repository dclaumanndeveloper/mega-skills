---
name: virtual-machine-and-bytecode-development
description: "Use when building a bytecode virtual machine with opcode verification, call frames, garbage collection and disassembly. Use para criar máquinas virtuais de bytecode com instruções, pilha, chamadas de função, coleta de lixo e rastreamento."
---

# Virtual machine and bytecode development

## Part 1 — Analysis and planning

1. Identify compiler output, value model, numeric semantics, supported programs and an independent runtime for comparison. Choose stack or registers based on instruction density and dispatch cost.
2. Specify header, version, byte order, opcode numbers, operand types, stack effects, branch addressing, calling convention and incompatible version handling.
3. Map object lifetimes, roots in active and suspended frames, reference edges and collection triggers. Set limits on input, work, call depth, integer size, memory and trace volume.
4. Identify trust boundaries. Use external isolation for untrusted code and disable ambient host capabilities.

In **read-only mode**, write only reports and do not run submitted programs. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Adapt compiler output to the bytecode contract. Retain source locations separately where available. Build a disassembler using the same decoder.
2. Before dispatch, validate encoding and bounds. Propagate stack heights and types through branches and calls. Reject inconsistent joins, underflow, invalid returns and fallthrough.
3. Implement dispatch, jumps, isolated frames and returns. Charge every instruction against a budget. Record offset, opcode and depth without exposing values.
4. Mark all roots and traverse reachable references before sweeping. Force collections during calls and test cycles for linked objects. Fail deterministically when live data fills the heap.
5. Compare valid results with the original interpreter. Test malformed bytecode before dispatch, infinite loops, recursion and overflow. Benchmark representative workloads and separate verification from execution when profiling.

## Executable reference

From `scripts/` run `python3 -B vm.py` and `python3 -B test_vm.py` with Python 3.10+. Keep the compiler skill alongside this one. The adapter resolves LOAD to a constant at compile time.
MSV1 stores a four-byte header followed by a one-byte opcode and a signed nine-byte big-endian operand per instruction. Targets are zero-based instruction indices. CALL starts empty and RET returns one integer.
The demo caps code at 1,024 instructions, execution at 10,000 steps, calls at 32, frame stacks at 64, integer magnitudes at 256 bits and heap slots at 128. Its collector handles boxed integers only. Branches and calls use hand-assembled fixtures.

## Delivery

Deliver the instruction contract, VM, verifier, disassembler, tests, benchmark and limits. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, use encode and run directly or install the sibling compiler for integration tests. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Compile `2 + 3 * x` with x set to 4. Confirm MUL precedes ADD and the VM returns 14. Replace a jump target with an invalid index and confirm the trace stays empty.

## Related skills

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [untrusted-code-execution-sandboxing](../untrusted-code-execution-sandboxing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [assembler-and-linker-development](../assembler-and-linker-development/SKILL.md)
- [jit-compiler-development](../jit-compiler-development/SKILL.md)
- [compiler-optimization-and-ir-development](../compiler-optimization-and-ir-development/SKILL.md)
