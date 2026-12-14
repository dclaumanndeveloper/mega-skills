---
name: home-and-office-network-optimization
description: "Use when diagnosing or improving a home or small-office internet connection through the router: slow speeds, latency, jitter, packet loss, Wi-Fi coverage, channel congestion, DNS, or QoS. Use para diagnosticar e melhorar a internet de casa ou escritório pelo roteador: lentidão, latência, jitter, perda de pacotes, cobertura Wi-Fi, canais congestionados, DNS e QoS."
---

# Home and small-office network optimization

This skill covers **local networks and internet access**, including routers, Wi-Fi, cabling, and client DNS. See `../cross-platform-performance/SKILL.md` and `../windows-resource-management/SKILL.md` for machine performance, `../cloud-network-segmentation/SKILL.md` for cloud segmentation, and `../dns-and-domain-security/SKILL.md` for domains and DNS zones. From a remote environment, guide local tests and interpret the user's measurements.

## Part 1 — Reading and diagnosis

1. Define the symptom and goal, such as low speeds, dropped video calls, gaming lag, weak signal in a room, or intermittent outages. Record the internet plan, modem, router and extenders, affected devices, and times.
2. Isolate the source by testing Ethernet directly at the router, then Wi-Fi near and far from it. Compare with the plan. At multiple times, measure throughput, latency, jitter, and packet loss, using tools such as `ping` and `traceroute` to the router and an external endpoint. If Ethernet reproduces the symptom, investigate the ISP, modem, and router before tuning Wi-Fi.
3. For Wi-Fi, check the 2.4 and 5 GHz bands, channels and widths, neighboring networks, signal by room, router placement, obstacles, and older clients that limit throughput. Compare response times for the current DNS resolver and alternatives.
4. Check baseline security before making changes. Review outdated firmware, default administrator passwords, WPS, exposed remote management, and weak encryption. Prefer WPA2 or WPA3.

In **read-only mode**, deliver findings and a tuning plan using `Severity | Source | Evidence | Applicability/Status | Recommended action` without requesting configuration changes.

## Part 2 — Implementation and validation

1. Save current settings with screenshots or a router backup before changes so they can be restored.
2. Change one variable at a time with a clear expected benefit. Consider central, elevated placement away from metal and microwaves, less congested channels, separate or combined bands, firmware updates, replacing faulty cables, and wiring stationary devices. For coverage gaps, consider mesh or access points with wired backhaul.
3. Tune DNS and QoS only when measurements support a benefit. Consider privacy when choosing a resolver and prioritize calls and work traffic over downloads during peaks. Avoid unnecessary optimizer utilities or unofficial firmware.
4. Retest under the same conditions and report variability. Discard changes within measurement noise and revert changes that do not help.
5. If wired throughput remains below the contracted plan, collect times, test conditions, and results for the ISP.

## Deliverables

Deliver the baseline, affected network layer, changes made or recommended, before-and-after measurements, rollback steps, and outstanding measurements.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If wired speed meets the plan but a wall weakens 5 GHz in the living room and nearby networks congest 2.4 GHz, try a more central router placement and a less congested channel. Verify throughput and latency in the living room and record the original settings for rollback.

In a partial installation, apply the equivalent minimum checks and record any pending work.
