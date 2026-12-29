---
name: assembler-and-linker-development
description: "Use when building an assembler and static linker for a custom instruction set, with labels, relocations and symbol resolution. Use para criar montadores Assembly e linkers com símbolos, rótulos, importações, exportações e geração de bytecode."
---

# Assembler and linker development

## Part 1 — Analysis and planning

1. Identify the target instruction set, existing encoder and verifier, calling convention, entry point and executable format. Distinguish instruction indices from byte offsets.
2. Specify mnemonics, operand ranges, comments, label syntax, directives, case sensitivity and error locations. Collect valid programs and intentionally broken modules.
3. Define local and exported namespaces, explicit imports, module order and relocation types. Decide whether relocatable objects need a persistent versioned format.
4. Set limits on modules, symbols, instructions and output size. Decide how to handle duplicate definitions, overflow, unresolved names and accidental fallthrough.

In **read-only mode**, write only reports. Do not run submitted programs. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Parse each module into instructions with source locations. Record local label offsets and symbolic operands. Check arity, literals and declarations before layout.
2. Assign module bases in deterministic order. Publish declared exports only. Resolve each import once and reject missing or conflicting definitions.
3. Apply relocations using target units and signedness. Check overflow before encoding. Preserve an instruction-to-source map for verifier diagnostics.
4. Verify the complete binary before writing or executing it. Keep execution opt-in and isolate untrusted programs externally.
5. Compare disassembly and runtime results with expected values. Test forward references, cross-module calls, private names, duplicates, missing imports, invalid stacks, deterministic output and overwrite protection.

## Executable reference

Install the sibling VM skill. From `scripts/` with Python 3.10+ run `python3 -B test_assembler.py` and `python3 -B assembler.py main.asm math.asm -o demo.msv --run`. Omit both output and run flags for disassembly.
The first instruction is the entry point. Use one uppercase instruction, case-sensitive label ending in a colon, .import or .export per line. A semicolon starts a comment. PUSH accepts decimal integers. CALL, JZ and JMP require symbol names.
The demo links in-memory modules into MSV1 with absolute instruction indices and a 1,024-instruction limit. No native binaries or dynamic linking.

## Delivery

Deliver the grammar, symbol rules, assembler, linker, example modules, commands and test results. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, install the sibling VM or adapt the encoder and verifier to the project. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Link main.asm before math.asm. Confirm CALL targets instruction 6 and execution returns 42. Remove the export of twice and check the unresolved import at main.asm line 2.

## Related skills

- [virtual-machine-and-bytecode-development](../virtual-machine-and-bytecode-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
