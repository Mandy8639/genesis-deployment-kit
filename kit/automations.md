# Automations Spec — Bella Notte Ops (Genesis Deployment Kit)

Four automations. All of them respect the write gate: automations move records
inside the app and prepare drafts; none of them sends a guest-facing message
or posts anything without a staff approval step inside the flow.

Plan note (checked against Taskade's published pricing, Dec 7, 2026): the Free
plan includes basic automations and the standard connectors; the premium
integration set (Gmail, Slack, Stripe, and similar) and HTTP webhook triggers
require a paid plan. This kit is designed to run end to end on the Free plan
using in-Taskade triggers and actions only. The two optional paid-plan
enhancements are listed at the bottom and are NOT required.

## A1. New reservation request → host stand task
- Trigger: a record is created in Reservations with Status = Requested.
- Actions: create a Staff Task "Review reservation request: {Guest}, party of
  {Party size}, {Date} {Time}" assigned to Host stand; add the reservation to
  tonight's huddle notes source list.
- Gate: the automation does not message the guest. Confirmation happens only
  after a staff member approves the draft the Host Agent prepares.

## A2. New review logged → draft task
- Trigger: a record is created in the Reviews Log with Reply status =
  Not drafted.
- Actions: create a Staff Task "Draft reply to {Rating}-star review from
  {Source}" assigned to Manager on duty; flag reviews mentioning illness or
  allergic reaction as "ESCALATE - no public reply" instead.

## A3. Daily 3:00 PM pre-shift digest
- Trigger: schedule, daily at 3:00 PM (restaurant local time).
- Actions: create a Staff Task "Read today's pre-shift digest" containing:
  tonight's confirmed reservations, parties of 6 or more, allergy flags from
  reservation notes, open staff tasks, and reviews still awaiting a draft.
- Gate: internal only; nothing leaves the app.

## A4. Late-cancellation marker
- Trigger: a reservation's Status changes to "Cancelled" less than 4 hours
  before its Date/Time.
- Actions: append "(late cancellation)" to the record's Notes and increment
  the count in the Notes field, per the cancellation policy (three in 6 months
  means future reservations require a deposit).
- Gate: the automation never charges anything; there is no cancellation fee.

## Optional paid-plan enhancements (not required, not enabled on Free)
- Send the approved confirmation through Gmail instead of the in-app message
  step (Gmail is a premium integration; Starter plan and above).
- Fire an outbound webhook to an external POS or messaging system when a
  reservation is confirmed (HTTP webhook triggers start on Pro).
