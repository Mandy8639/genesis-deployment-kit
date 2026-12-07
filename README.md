# Genesis Deployment Kit

A complete, clonable deployment of a restaurant operations workflow on
**Taskade Genesis**, built the way a forward deployed engineer would ship it:
scoped from a real workflow, built as a live app with a multi-agent team,
launched through the platform's own checklist (App User sign-in, record
access verified with a second account), published as a free App Kit, and
measured with a frozen eval suite whose definitions were hash-locked before
the first run.

**Status (Dec 7, 2026):** kit specification, knowledge pack, sample data, and
frozen eval suite are complete in this repository. The live-app build in
Taskade is executed as a separate browser step (see BROWSER-RUNBOOK.md); live
URLs and measured results are filled in below and in `evals/results/` as they
are produced. Nothing in this repository claims a result that has not been
measured.

- Live app: PENDING (browser build step)
- App Kit (clone link): PENDING (browser build step)
- Eval scorecard: this repository's GitHub Pages site (docs/), rendering
  `docs/results.json` from the frozen suite

## What the app does

"Bella Notte Ops" runs the front of house of a small restaurant:

- **Host Agent** — answers guest questions (hours, menu, policies) grounded in
  the restaurant's own documents, with citations, and takes reservation
  requests. It never confirms a booking by itself and never sends a guest a
  message without staff approval.
- **Ops Agent** — runs the staff rhythm: prep list, 86 board, pre-shift
  huddle notes, staff tasks.
- **Review Agent** — drafts review replies for manager approval. It never
  posts a reply on its own.
- **Four automations** — reservation-request triage, review-draft tasks, a
  daily pre-shift digest, and a late-cancellation marker that follows the
  house policy.
- **App User sign-in with private entries** — a signed-in guest sees only
  their own reservations.

All restaurant data in this kit is **synthetic sample data** for a fictional
restaurant, Bella Notte. No real restaurant's data is used anywhere. The app
is a demonstration deployment by Manideep Gouraram; it does not imply
employment by, or partnership with, Taskade or any restaurant.

## Repository layout

- `kit/knowledge/` — the four knowledge documents the agents are grounded in
  (profile, menu, policies, staff handbook)
- `kit/data/` — sample project records (reservations, staff tasks, reviews)
- `kit/agents.md` — the three agents: instructions, tools, slash commands,
  routing, and the write-gate rule
- `kit/automations.md` — the four automations and their gates
- `kit/eve-build-prompt.md` — the exact Taskade EVE prompt that builds the app
- `kit/app-kit-listing.md` — the App Kit listing copy
- `SETUP.md` — the setup guide a restaurant follows after cloning the kit
- `evals/` — the frozen eval suite (30 cases), the runner, and the results
- `docs/` — the eval scorecard page (GitHub Pages)
- `BROWSER-RUNBOOK.md` — the exact steps for the in-browser build, launch
  checklist, and eval run

## Frozen evals

30 cases, defined and hash-frozen on Dec 7, 2026 before the first run
(`evals/FROZEN.md`): 24 agent-behavior cases (routing, grounded answers with
citation, unsupported-request refusal, gated writes) and 6 auth-path cases
(unauthenticated blocked, authenticated sees only their own records,
second-account isolation, expired session fails closed). Results are recorded
as measured; failures stay failures with transcripts and reasons.

## Plan limits found while designing (Taskade, checked Dec 7, 2026)

- Free plan: 3 Genesis apps; publishing and App User sign-in work on Free.
- Custom domain requires Pro ($10/mo) or above. The kit ships on its Taskade
  address on the Free plan.
- Taskade's hosted MCP server requires a paid plan (Starter, $6/mo, and
  above). The kit's agents and automations run inside Taskade and do not
  depend on the hosted MCP server; connecting an external MCP client to the
  workspace is the one capability left behind the paywall, and it is recorded
  as such rather than worked around.
- Premium integrations (Gmail, Slack, Stripe) and HTTP webhook triggers are
  paid-plan features; the kit's automations use in-Taskade triggers only, so
  the kit runs end to end on Free.

## License and credit

Built by Manideep Gouraram as a demonstration deployment. Sample data is
synthetic and free to reuse with the kit.
