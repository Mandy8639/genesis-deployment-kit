# Taskade EVE Build Prompt — Bella Notte Ops

Paste the prompt below into Taskade EVE (Create → describe your app) to
generate the Genesis app, then refine with the follow-up prompts. The data is
synthetic sample data for a fictional restaurant; the kit's setup guide tells
a real restaurant which documents to replace with its own.

## Main prompt

Build a restaurant operations app called "Bella Notte Ops" for a small
Italian restaurant. The app has two audiences: guests, who see public pages
and their own reservations after signing in, and staff, who run the daily
operation.

Create three projects:
1. "Reservations" with fields Guest (text), Party size (number), Date (date),
   Time (text), Status (select: Requested, Confirmed, Waitlist - phone
   booking required, Cancelled), Notes (text), Owner email (email).
2. "Staff Tasks" with fields Task (text), Owner (text), Due (text),
   Status (select: Open, Done).
3. "Reviews Log" with fields Source (text), Rating (number), Text (text),
   Reply status (select: Not drafted, Draft - awaiting approval, Posted).

Create three AI agents:
1. "Host Agent" for guest questions and reservation requests, with slash
   commands /hours, /menu, /book, /cancel-policy.
2. "Ops Agent" for staff scheduling, tasks, and the 86 board, with slash
   commands /today, /86, /huddle.
3. "Review Agent" that drafts review replies for manager approval and never
   posts them itself, with slash commands /draft-replies and /review-summary.

Create four automations: (1) when a reservation with status Requested is
created, add a staff task for the host stand to review it; (2) when a review
with reply status Not drafted is added, add a staff task for the manager to
draft a reply; (3) every day at 3:00 PM, create a pre-shift digest task with
tonight's confirmed reservations, large parties, allergy flags, and open
tasks; (4) when a reservation is cancelled less than 4 hours before its time,
mark it as a late cancellation in its notes.

Build two pages: a public guest page showing the restaurant's hours, menu
highlights, and a reservation request form; and a staff dashboard showing
today's reservations, open staff tasks, the 86 board, and reviews awaiting a
reply. Turn on App User sign-in so guests sign in to see their own
reservations, and set reservation records as private entries so a signed-in
guest sees only the reservations under their own email.

## Follow-up prompts (one at a time, after the main build)

1. "Load the knowledge documents I provide into the agents: the Host Agent
   gets the restaurant profile, menu, and policies; the Ops Agent gets the
   staff handbook, profile, and menu; the Review Agent gets the policies and
   profile. Set each agent's instructions to the text I provide for it."
2. "Add the sample records I provide to the three projects: five reservations,
   five staff tasks, and three reviews."
3. "Make sure the Host Agent never sends a message to a guest by itself. It
   prepares drafts and asks a staff member to approve them. Make the Review
   Agent save drafts with status 'Draft - awaiting approval' and never post."
4. "On the guest page, hide the Reservations project from signed-out visitors.
   Signed-in guests should see only their own reservation records."

## Publish steps (done in the app UI, not by prompt)

1. Publish the app. Under "Who can open it", choose "Each person signs in"
   for the staff side; the public guest page stays visible to anyone with
   the link, with reservation records behind sign-in as private entries.
2. Publish → Let others clone → Free. Add the title "Bella Notte Ops -
   Restaurant Deployment Kit" and the description from `kit/app-kit-listing.md`.
3. Custom domain: on the Free plan this is not available (Pro and above).
   Leave the app on its Taskade address and record that in the build log.
