---
name: appointment-booking-and-availability
description: "Use when implementing appointment scheduling with staff or resource availability, time slots, concurrent bookings, and rescheduling. Use para implementar agendamentos com disponibilidade de pessoas e recursos, horários, reservas concorrentes e remarcação."
---

# Appointment booking and availability

## Part 1 — Review and planning

1. Identify services, durations, required staff and resources, capacities, working hours, exceptions, buffers and booking windows. Define the authoritative calendar and the time zone of each schedule. Use [date-time-and-timezone-handling](../date-time-and-timezone-handling/SKILL.md) for recurrence and daylight-saving rules.
2. Define confirmed, held, canceled and expired states where applicable. Document permissions, cancellation and rescheduling rules, and behavior when an external calendar is stale or unavailable. In read-only mode, deliver the availability and booking contract.

## Part 2 — Implementation and validation

1. Compute availability by intersecting eligible resource calendars, excluding active bookings and blocks, and applying duration and buffers. Use half-open intervals and bounded search windows. Treat displayed availability as provisional.
2. Recheck conflicts and capacity at commit using the authoritative store. Reserve all required resources atomically using supported constraints or serialized updates. Use stable request IDs and reconcile uncertain results before retrying.
3. Reschedule by securing the new interval and releasing the old one in the same transaction where possible. Otherwise keep the original booking valid until the replacement is secured and reconcile any partial transition. Release canceled or expired holds once. Send notifications after committed changes and deduplicate deliveries.
4. Test competing requests for the same slot, shared resources, back-to-back appointments, time-zone transitions, retries, stale external calendars and unsuccessful rescheduling. Deliver the implementation, booking rules, test evidence and unresolved capacity or integration limits.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Two customers request the same technician and room at 10 a.m. Verify one confirmation and check that a failed reschedule leaves the confirmed appointment available to its owner.

In a partial installation, use equivalent date and calendar checks and record pending work.
