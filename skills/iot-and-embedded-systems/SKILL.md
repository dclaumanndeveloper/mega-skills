---
name: iot-and-embedded-systems
description: "Use when designing, building, or reviewing IoT devices and embedded software: firmware structure, connectivity (MQTT), power and memory limits, secure boot and updates, device identity, and fleet operations. Use para projetar, construir ou revisar dispositivos IoT e software embarcado: estrutura do firmware, conectividade (MQTT), limites de energia e memória, boot seguro e atualizações, identidade do dispositivo e operação de frotas."
---

# IoT and embedded systems

This skill covers **devices, firmware, and their cloud connection**. See `../cryptographic-key-lifecycle/SKILL.md` and `../tls-certificate-and-pki-management/SKILL.md` for keys and certificates, `../time-series-data-modeling/SKILL.md` for data ingestion, `../rabbitmq-implementation/SKILL.md` and `../kafka-stream-processing/SKILL.md` for messaging, `../microservices-observability/SKILL.md` for observability, `../cybersecurity-review/SKILL.md` for security review, and `../home-and-office-network-optimization/SKILL.md` for local networking.

## Part 1 — Reading and assessment

1. Define the product and its constraints, including microcontroller or board (for example, ESP32, STM32, or Raspberry Pi), OS or RTOS, memory, battery or mains power, connectivity (Wi-Fi, BLE, LoRa, or cellular), operating environment, and expected service life.
2. Review firmware structure, including hardware abstraction, interrupt handling, predictable memory allocation, tasks and priorities, the watchdog and failure recovery, and testability away from the hardware.
3. Review connectivity protocols such as MQTT, CoAP, or HTTP, quality of service, reconnection with backoff, offline buffering, clock synchronization, and power and data usage.
4. Review per-device identity using a certificate or a key in a secure element, secure boot, signed updates with rollback, disabled production debug interfaces, encrypted communications, and data minimization. Keep credentials unique to each device.
5. Review fleet provisioning, staged over-the-air (OTA) updates, health telemetry, revocation of compromised devices, end-of-life procedures, and user data privacy.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action` without flashing firmware or accessing devices.

## Part 2 — Implementation and validation

1. Layer the firmware so logic can be unit-tested on a computer with simulation or hardware stubs. Isolate hardware access in thin drivers. Enable the watchdog and handle communications failures.
2. Provision unique credentials at manufacturing time. Enable secure boot, verify signed updates before applying them, and provide a rollback partition.
3. Measure power, memory, and CPU use on physical hardware. Verify behavior after power loss during an update, unstable connectivity, temperature extremes, and repeated restarts.
4. Roll out remote updates gradually. Define the fleet percentage, deployment window, and automatic stop conditions. Add health telemetry and test device revocation.
5. Document hardware, flashing, security, and end-of-life procedures. Record checks that remain unverified on physical devices.

## Deliverables

Deliver the architecture, firmware or findings, simulation and hardware test results, power and memory measurements, fleet update and security plans, and outstanding checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a battery-powered sensor reboots when MQTT disconnects, add reconnection with backoff, buffer recent readings locally, and enable a watchdog. On the hardware, verify automatic rollback after power loss during an OTA update.

In a partial installation, apply the equivalent minimum checks and record any pending work.
