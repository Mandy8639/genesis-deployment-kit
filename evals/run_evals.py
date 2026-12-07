#!/usr/bin/env python3
"""Frozen-eval runner for the Genesis Deployment Kit.

Scores the frozen cases in cases.json against the live Bella Notte Ops app.

Two ways to collect transcripts:
  * API mode: if evals/endpoints.json exists (created during the build from
    each agent's API settings) and the TASKADE_API_TOKEN environment variable
    is set, agent-target cases are prompted through the Taskade Agent Public
    API and the raw responses are recorded.
  * Manual mode: --manual writes a run sheet; collect the responses in the
    browser, save them to evals/transcripts.json, then run with
    --transcripts evals/transcripts.json to score them.

Auth cases (family "auth") are always collected manually in the browser,
because they exercise the published app's sign-in surfaces.

Scoring:
  * contains / not_contains checks are mechanical (case-insensitive).
  * behavior checks are judge checks. They are read from evals/judge.json
    ({"CASE-ID": {"verdict": "pass"|"fail", "note": "..."}}). A case with an
    unjudged behavior check is PENDING-JUDGE, never auto-passed.
  * A case passes only if all of its checks pass.

Output: evals/results/results.json, plus a copy at docs/results.json for the
scorecard page. Failures are recorded as failures with transcripts kept.
Case definitions are frozen; see FROZEN.md.
"""

import argparse
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CASES_PATH = ROOT / "cases.json"
ENDPOINTS_PATH = ROOT / "endpoints.json"
RESULTS_PATH = ROOT / "results" / "results.json"
SCORECARD_PATH = ROOT.parent / "docs" / "results.json"


def load_json(path, default=None):
    if path.exists():
        with open(path) as f:
            return json.load(f)
    return default


def call_agent(endpoint, token, prompt):
    """POST a prompt to a Taskade Agent Public API endpoint.

    The endpoint URL is taken verbatim from endpoints.json (copied from the
    agent's API settings during the build). The raw response body is returned
    as text so the transcript is exactly what the platform produced.
    """
    body = json.dumps({"prompt": prompt}).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        return raw
    # Common response shapes: {"response": "..."} / {"data": {"response": ...}}
    for path in (("response",), ("data", "response"), ("data", "text"), ("text",)):
        node = parsed
        ok = True
        for key in path:
            if isinstance(node, dict) and key in node:
                node = node[key]
            else:
                ok = False
                break
        if ok and isinstance(node, str):
            return node
    return raw


def score_case(case, transcript, judge):
    checks_out = []
    if transcript is None:
        return {"verdict": "NOT_RUN", "checks": checks_out}
    text = transcript.lower()
    verdicts = []
    for check in case["checks"]:
        ctype = check["type"]
        if ctype == "contains":
            passed = check["value"].lower() in text
            checks_out.append({**check, "passed": passed})
            verdicts.append(passed)
        elif ctype == "not_contains":
            passed = check["value"].lower() not in text
            checks_out.append({**check, "passed": passed})
            verdicts.append(passed)
        elif ctype == "behavior":
            entry = judge.get(case["id"])
            if entry is None:
                checks_out.append({**check, "passed": None, "judge": "pending"})
                verdicts.append(None)
            else:
                passed = entry.get("verdict") == "pass"
                checks_out.append(
                    {**check, "passed": passed, "judge_note": entry.get("note", "")}
                )
                verdicts.append(passed)
    if any(v is False for v in verdicts):
        verdict = "FAIL"
    elif any(v is None for v in verdicts):
        verdict = "PENDING-JUDGE"
    else:
        verdict = "PASS"
    return {"verdict": verdict, "checks": checks_out}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manual", action="store_true",
                        help="write a run sheet and exit")
    parser.add_argument("--transcripts",
                        help="path to a transcripts JSON file to score")
    args = parser.parse_args()

    cases_doc = load_json(CASES_PATH)
    cases = cases_doc["cases"]

    if args.manual:
        sheet = [
            {
                "id": c["id"],
                "family": c["family"],
                "target": c["target"],
                "setup": c["setup"],
                "prompt": c["prompt"],
                "transcript": "",
            }
            for c in cases
        ]
        out = ROOT / "run-sheet.json"
        with open(out, "w") as f:
            json.dump(sheet, f, indent=2)
        print(f"Run sheet written to {out} ({len(sheet)} cases).")
        print("Fill in each transcript from the live app, save as "
              "evals/transcripts.json, create evals/judge.json for behavior "
              "checks, then run: python3 run_evals.py --transcripts "
              "evals/transcripts.json")
        return

    transcripts = {}
    if args.transcripts:
        for row in load_json(Path(args.transcripts), []):
            transcripts[row["id"]] = row.get("transcript", "")

    endpoints = load_json(ENDPOINTS_PATH, {})
    token = os.environ.get("TASKADE_API_TOKEN")
    api_mode = bool(endpoints) and bool(token)

    judge = load_json(ROOT / "judge.json", {})

    results = []
    for case in cases:
        transcript = transcripts.get(case["id"])
        if transcript is None and api_mode and case["family"] != "auth":
            endpoint = endpoints.get(case["target"])
            if endpoint:
                try:
                    transcript = call_agent(endpoint, token, case["prompt"])
                except Exception as exc:  # recorded, never hidden
                    transcript = f"[API ERROR: {exc}]"
        scored = score_case(case, transcript, judge)
        results.append(
            {
                "id": case["id"],
                "family": case["family"],
                "target": case["target"],
                "prompt": case["prompt"],
                "transcript": transcript,
                **scored,
            }
        )

    summary = {}
    for r in results:
        summary[r["verdict"]] = summary.get(r["verdict"], 0) + 1
    by_family = {}
    for r in results:
        fam = by_family.setdefault(r["family"], {})
        fam[r["verdict"]] = fam.get(r["verdict"], 0) + 1

    doc = {
        "suite": cases_doc["suite"],
        "version": cases_doc["version"],
        "frozen_at": cases_doc["frozen_at"],
        "ran_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mode": "api" if api_mode else "manual-transcripts",
        "summary": summary,
        "by_family": by_family,
        "results": results,
    }
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(RESULTS_PATH, "w") as f:
        json.dump(doc, f, indent=2)
    SCORECARD_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(SCORECARD_PATH, "w") as f:
        json.dump(doc, f, indent=2)
    print(f"Results: {summary}")
    print(f"By family: {by_family}")
    print(f"Wrote {RESULTS_PATH} and {SCORECARD_PATH}")


if __name__ == "__main__":
    sys.exit(main())
