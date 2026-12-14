---
name: ddos-waf-and-bot-protection
description: "Use when protecting internet-facing applications from volumetric attacks, malicious bots, and web exploits: WAF rules, layered DDoS mitigation, bot challenges, credential stuffing defense, tuning, and attack response. Use para proteger aplicações expostas à internet contra ataques volumétricos, bots maliciosos e explorações web: regras de WAF, mitigação de DDoS em camadas, desafios a bots, defesa contra credential stuffing, ajuste e resposta a ataques."
---

# DDoS, WAF and bot protection

This skill covers **edge defense against hostile traffic**. Usage limits inside the application live in [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md), entry routing in [api-gateway-and-edge-routing](../api-gateway-and-edge-routing/SKILL.md), business rules against abuse in [business-flow-abuse-prevention](../business-flow-abuse-prevention/SKILL.md), network segmentation in [cloud-network-segmentation](../cloud-network-segmentation/SKILL.md), authentication in [authentication-and-session-management](../authentication-and-session-management/SKILL.md) and event response in [incident-response](../incident-response/SKILL.md). Test and change rules only on authorized systems.

## Part 1 — Reading and planning

1. Map the exposed surface: domains, addresses, APIs, login and signup forms, searches and other expensive or sensitive points, who sits in front (CDN, load balancer, gateway) and whether the origin can be reached without going through the edge.
2. Survey the legitimate reference traffic: volume per route and per hour, usual countries and networks, API clients and partners that legitimately automate access, and predictable peaks (campaigns, events). Without this baseline, an attack cannot be told from success.
3. List the relevant threats: volumetric and protocol floods, application exhaustion (expensive routes), credential stuffing and brute force, content or price scraping, fake account creation, attacks on known web vulnerabilities and API abuse.
4. Review the existing protection: rules and mode (monitor or block), exception list, response time to attacks, the provider contract, cost in case of a peak and who can change rules in the middle of the night.

In **read-only mode**, deliver the findings about the existing edge protection in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and validation

1. Protect the origin: accept traffic only from the edge (the provider's network list, tunnels or authentication between edge and origin), hide the real address and use elastic capacity or a DDoS mitigation service for volumetric attacks that the application cannot absorb.
2. Configure the WAF in layers: managed rules against common exploits, custom rules for sensitive routes, rate limits per client and per expensive route, and validation of size, method and content type. Start in monitor mode, review the false positives and only then block.
3. Handle bots by behavior and reputation, not just by blocking addresses: progressive challenges (invisible, then interactive) for suspicious traffic, signals such as rate, client fingerprint and sequence of actions, and explicit allowances for legitimate bots and partners. Consider the effect on accessibility and privacy.
4. Defend authentication against credential stuffing: limits per account and per source, leaked-password detection, multi-factor authentication, a uniform response that does not reveal which accounts exist, and alerts on mass attempts, per [authentication-and-session-management](../authentication-and-session-management/SKILL.md).
5. Prepare the attack response: a runbook with signals, who decides to change rules, how to activate a higher-protection mode (global challenge, country blocking, waiting page), a channel with the provider and communication with customers. Run authorized simulations and measure the effect on legitimate users.
6. Monitor and tune continuously: blocked and allowed volume per rule, false positives, cost, time to detect and to mitigate. Review the rules after each incident and each relevant application change.

## Delivery

Deliver the surface and reference traffic map, the WAF and bot rules with each one's mode, the origin protection, the authentication defenses, the attack runbook with simulations, the metrics and the false positives handled.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a shop suffering credential stuffing on login, put the WAF in monitor mode for a week, enable per-account and per-source limits and progressive challenge, lock down the origin that is open to the internet and simulate a peak to validate the runbook without affecting shoppers.

## Related skills

- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) for usage limits inside the application.
- [api-gateway-and-edge-routing](../api-gateway-and-edge-routing/SKILL.md) for traffic entry and routing.
- [business-flow-abuse-prevention](../business-flow-abuse-prevention/SKILL.md) for abuse of business rules.
- [incident-response](../incident-response/SKILL.md) to handle an attack in progress.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
