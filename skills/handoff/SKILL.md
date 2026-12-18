---
name: paid-work-handoff
description: Preserve the evidence and next action without handing over authority.
---
# Evidence handoff

Record: task_ref, observed_at_utc, payer, offer_kind, original_source, acceptance_conditions, seat_status, funding_evidence, gross_amount, denomination, estimated_net, payment_rail, payout_gate, status, next_check, and owner. Link evidence by immutable reference if available; keep supporting artifacts alongside the record. Record assertions as attributed statements rather than verified facts.

The handoff status is one of PROPOSED, HELD, ASSIGNED, DELIVERED, ACCEPTED or SETTLED. Do not jump from ASSIGNED to ACCEPTED just because a patch is submitted. A replacement worker checks that the source is still current, the assignment permits continuation and the deliverable was not already submitted. Keep operator approval separate: this record cannot authorize spending, public posting, credentials, or a change to the payout address.

Before repeating an externally visible command, check for an existing receipt or operation identifier. If the outcome of a prior attempt is uncertain, mark it unresolved and inspect rather than resubmitting. Avoid putting credentials, schedules or sensitive counterparty records into open packs.
