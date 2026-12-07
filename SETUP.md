# Setup Guide — Bella Notte Ops App Kit

For the restaurant team cloning this kit. Budget about an hour. You need a
Taskade account (the Free plan is enough) and your own menu, hours, and
policies in any text form.

## 1. Clone the kit

Open the App Kit listing in the Taskade App Factory and choose **Clone**
(Free). Pick your workspace. You get your own copy of the app: three projects
(Reservations, Staff Tasks, Reviews Log), three agents (Host, Ops, Review),
and four automations. Nothing you change affects the original kit.

## 2. Replace the knowledge documents

The agents answer only from four documents. Replace the sample (fictional)
ones with yours:

1. **Restaurant profile** — name, address, phone, hours, capacity, largest
   party you accept.
2. **Menu** — every dish with its price and allergen notes. Add a line for
   anything guests ask about that you do NOT serve; the agents refuse from
   this list instead of improvising.
3. **Policies** — reservation hold time, cancellation window, deposits,
   allergy wording, review and message approval rules.
4. **Staff handbook** — your daily rhythm: prep time, line check, huddle,
   closing tasks, escalation rules.

Keep the allergy wording conservative: the agents will never call a dish
100% safe, and your document should not either.

## 3. Replace the sample records

Delete the sample reservations, tasks, and reviews, or keep them for a day of
practice. The fields are: Reservations (Guest, Party size, Date, Time,
Status, Notes, Owner email), Staff Tasks (Task, Owner, Due, Status), Reviews
Log (Source, Rating, Text, Reply status). The Owner email field is what ties
a reservation to a signed-in guest, so keep it filled.

## 4. Check the agents

Open each agent and read its instructions (they are in `kit/agents.md` in the
repository). Two rules must survive any edit you make:

- **Grounding:** answer only from the documents and records; if it is not
  there, say so and offer the phone number.
- **Write gate:** agents draft guest messages and review replies and prepare
  changes, but a staff member approves before anything is sent, posted, or a
  confirmed reservation's status changes.

Try the slash commands: /hours, /menu, /book, /cancel-policy (Host);
 /today, /86, /huddle (Ops); /draft-replies, /review-summary (Review).

## 5. Turn on sign-in and private entries

In Publish settings, enable App User sign-in and set reservation records as
private entries, so a signed-in guest sees only the reservations under their
own email. Keep the Reservations project hidden from signed-out visitors.

## 6. Verify access with a second account (do not skip)

This is the launch check the kit was built around:

1. Create or borrow a second email address and sign in to the app with it.
2. Add one reservation under that email in the Reservations project.
3. Sign in as the second account: you should see that reservation and no
   one else's.
4. Sign in as a regular guest: you should not see the second account's
   record, and signed out you should see no records at all.
5. Sign out fully and open the app link again: the reservations view must
   ask for sign-in, not show data.

If any step shows someone else's records, do not launch; fix the private
entries setting and repeat.

## 7. Go live

Publish the app and share the link. A custom domain is a Pro-plan feature in
Taskade; the Taskade address works fine on Free. Review the four automations
once (they are listed in `kit/automations.md`) and confirm the daily digest
time matches your prep schedule.

## What this kit does not do

- It does not send guest messages or post review replies by itself, by
  design. A human approves every outbound word.
- It does not take payments or deposits.
- The sample data is fictional. If any sample record survives into your live
  app, it will confuse the agents; clear step 3 before launch.
