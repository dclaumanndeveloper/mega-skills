---
name: smart-contract-development-and-security
description: "Use when writing, reviewing, or testing smart contracts (for example Solidity on EVM chains), including access control, reentrancy, upgradeability, testing, and safe deployment. Use para escrever, revisar e testar smart contracts (por exemplo, Solidity em redes EVM): controle de acesso, reentrância, upgrade, testes e implantação segura."
---

# Smart contract development and security

This skill covers **code that runs on-chain**, where mistakes are often irreversible. See `../cybersecurity-review/SKILL.md` for general code review, `../cryptographic-key-lifecycle/SKILL.md` for keys and wallets, `../secrets-and-credential-management/SKILL.md` for deployment secrets, `../security-testing-automation/SKILL.md` for fuzzing and static checks in CI, and `../monetary-data-and-currency-conversion/SKILL.md` for off-chain monetary values.

## Part 1 — Review and diagnosis

1. Identify the chain, language, pinned compiler version, libraries, and assets the contract holds or controls, including funds, permissions, governance state, and data. Record who can call each function and whether the contract is upgradeable.
2. Review reentrancy defenses, access control, arithmetic and conversions, reliance on `tx.origin`, `block.timestamp`, or oracle inputs, transaction ordering, `delegatecall` and `selfdestruct` usage, error handling for external calls, and unbounded loops.
3. Review least privilege through separate roles, multisig, and timelocks for critical operations. Check emergency pause limits, proxy storage layout and initialization, and use of audited dependencies.
4. Check deployment parameters, explorer source verification, testnet validation, and the incident response plan.

In **read-only mode**, deliver findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave deployment and signing outside the review.

## Part 2 — Implementation and validation

1. Use maintained, audited libraries, pin the compiler, and keep functions small. Use checks-effects-interactions, explicit access control, validated inputs, and events for material state changes.
2. Use the project's testing framework, such as Foundry or Hardhat. Cover success, failure, permissions, numeric boundaries, and property-based checks for invariants such as aggregate balances staying within the total. Validate integrations in a test environment.
3. Run static analysis and review every finding manually. Arrange independent review before mainnet deployment for contracts holding value.
4. Deploy first to a testnet with dedicated keys and keep secrets out of the repository. Verify behavior and source code before publishing, and use initial value limits.
5. Record decisions, accepted risks, and procedures for pausing, upgrading, and communicating during incidents.

## Deliverables

Deliver findings, fixes, tests including invariants, deployment configuration free of secrets, and pending checks. Mainnet signing and handling real funds require explicit authorization.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a withdrawal contract, update the balance before the external call, add reentrancy protection, and test balance and transfer invariants with synthetic data.

In a partial installation, apply equivalent minimum checks and record pending items.
