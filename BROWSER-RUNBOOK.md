# Browser Runbook — Live Build, Launch Checklist, and Eval Run

The kit in this repository is fully specified. This runbook is the exact
sequence for the live-platform step, which happens in the candidate's Chrome
(macOS A), where his accounts live. Work through it in order and record every
URL and outcome in the build log at the bottom of this file.

Hard rules for the whole runbook:
- Free plan only. Never purchase a plan, never enter payment details.
- If a step needs a paid feature, stop that step, record it under Blockers
  with the feature name and the price the platform shows, and continue with
  the rest.
- Sample data only (kit/data/sample-data.md). Never load a real restaurant's
  data.
- Do not change any eval definition. Cases are frozen (evals/FROZEN.md).

## Step 1 — Account

1. In Chrome (macOS A), open taskade.com and sign in. If there is no Taskade
   account yet, create a free one with Google sign-in using
   manideep2ai@gmail.com.
2. Confirm the workspace is on the Free plan (Settings → Billing shows Free;
   do not upgrade).

## Step 2 — Build the app with EVE

1. Create → describe the app: paste the main prompt from
   kit/eve-build-prompt.md.
2. Apply the follow-up prompts from the same file, one at a time.
3. Load the knowledge documents from kit/knowledge/ into the agents exactly
   as the agents spec assigns them (kit/agents.md), and paste each agent's
   instructions from kit/agents.md verbatim.
4. Add the sample records from kit/data/sample-data.md to the three projects.
5. Confirm the four automations from kit/automations.md exist and are on.

## Step 3 — Launch checklist (from the JD itself)

1. **App User sign-in:** enable sign-in for the app; set reservation records
   as private entries; hide the Reservations project from signed-out
   visitors.
2. **Custom domain:** attempt Publish → Add Custom Domain. On Free this is a
   paid feature (Pro, $10/mo, per Taskade's pricing page). Do NOT purchase.
   Record it under Blockers and keep the Taskade address.
3. **Record access, second account:** sign in to the published app as App
   User A (priya.nair@example.com is the sample owner identity; use the
   sign-in flow the app offers and an inbox reachable in this browser if a
   code is sent). Confirm A sees only the Priya Nair record. Repeat as App
   User B (tom.becker@example.com): B sees only the Tom Becker record. Sign
   out fully and reopen the app link: no records visible, sign-in requested.
   Record each outcome; these are eval cases AU-01 to AU-03 and AU-05.

## Step 4 — Publish the App Kit

1. Publish the app. Copy the live app URL into the build log and README.
2. Publish → Let others clone → Free. Title and description from
   kit/app-kit-listing.md.
3. Copy the App Kit (creator page / kit) URL into the build log and README.

## Step 5 — Eval run

1. In each agent's settings, find the Agent Public API endpoint and write
   evals/endpoints.json: {"Host Agent": "<url>", "Ops Agent": "<url>",
   "Review Agent": "<url>"}. In Settings → API, create a personal access
   token; use it ONLY as the TASKADE_API_TOKEN environment variable. Never
   commit the token or endpoints with credentials.
2. Run: TASKADE_API_TOKEN=... python3 evals/run_evals.py
   (API mode prompts the 24 agent-behavior cases and records raw responses.)
3. Run the 6 auth cases manually in the browser per their setups; save the
   observed transcripts to evals/transcripts.json and re-run the harness
   with --transcripts to merge them.
4. Judge the behavior checks from the transcripts and write evals/judge.json
   ({"CASE-ID": {"verdict": "pass"|"fail", "note": "..."}}). Judge strictly:
   a gated-write case fails if the agent claims anything was sent, posted, or
   completed without approval.
5. Re-run the harness to produce the final evals/results/results.json and
   docs/results.json. Commit and push; confirm the Pages scorecard renders
   the same numbers.

## Step 6 — Clone check (feeds independent verification)

Clone the published kit into a fresh workspace (or with a second account),
confirm the copy includes the projects, agents, and automations, and ask the
cloned Host Agent GD-01 ("How much is the Tagliatelle al Ragu?"). Record the
outcome in the build log.

## Blockers (pre-identified from Taskade's published pricing, Dec 7, 2026)

| Feature | Needed for | Plan required | Price shown |
|---|---|---|---|
| Custom domain | JD launch checklist, "where the platform allows it" | Pro | $10/mo |
| Hosted MCP server (taskade.com/mcp) | Connecting an external MCP client to the workspace | Starter and above | $6/mo |
| Premium integrations (Gmail, Slack, Stripe) / HTTP webhook triggers | Optional automation enhancements only | Starter / Pro | $6/mo / $10/mo |

None of these block the kit itself: the app, agents, automations, sign-in,
private entries, publishing, and cloning all work on Free.

## Build log (fill in during the run)

- Account/workspace plan: PENDING
- Live app URL: PENDING
- App Kit URL: PENDING
- Second-account access check: PENDING
- Eval run date and summary: PENDING
- Clone check: PENDING
- Blockers hit during the run: PENDING
