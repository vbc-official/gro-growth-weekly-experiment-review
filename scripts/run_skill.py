#!/usr/bin/env python3
"""Python runner and input validator for gro-growth-weekly-experiment-review."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "350",
  "slug": "gro-growth-weekly-experiment-review",
  "title": "Running Weekly Growth Experiment Reviews and Learning Repositories",
  "description": "Runs disciplined weekly growth experiment review meetings and maintains a searchable learning repository so teams compound wins and stop repeating failed tests.",
  "category": "Growth, Paid Ads & CRO",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Active & Completed Experiments",
      "detail": "List of tests launched, concluded, or paused in the past 7 days with primary and guardrail metrics."
    },
    {
      "field": "Prioritized Backlog",
      "detail": "Top 5-10 scored hypotheses ready for next sprint's launch."
    },
    {
      "field": "Cross-Functional Stakeholders",
      "detail": "Growth lead, paid media, lifecycle, product/eng, and design owners."
    },
    {
      "field": "North Star & Guardrail Metrics",
      "detail": "Primary growth KPIs and non-negotiable guardrail thresholds reviewed each week."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Enforce Pre-Read Discipline (24h Before Meeting)",
      "actions": [
        "Require owners to update test metrics, sample size status, and preliminary takeaways in the repository 24 hours prior.",
        "Flag any tests hitting statistical significance, sample-size completion, or guardrail violations."
      ]
    },
    {
      "stepTitle": "Run the Structured 45-Minute Weekly Review",
      "actions": [
        "Minutes 0-10: Review North Star & AARRR guardrail metrics (flag anomalies only).",
        "Minutes 10-25: Review completed experiments -> decide Ship Winner, Iterate Hypothesis, or Kill & Archive.",
        "Minutes 25-40: Unblock in-flight tests and commit next week's launch slate. Minutes 40-45: Confirm owners and dates."
      ]
    },
    {
      "stepTitle": "Log Results in the Learning Repository",
      "actions": [
        "Record: Hypothesis, Channel/Page, Variants (with screenshots), Sample Size, Primary Metric Lift, Guardrails, Decision, and 'Why We Think This Happened'.",
        "Tag each entry by Funnel Stage (AARRR), Audience, and Lever so future teams can search in seconds."
      ]
    },
    {
      "stepTitle": "Track Experiment Velocity and Win Rate",
      "actions": [
        "Track tests launched per week, % reaching clean statistical conclusion, and % winning rate (healthy range: 20-35%).",
        "If win rate > 60%, challenge the team to test bolder hypotheses; if < 10%, audit research quality and MDE."
      ]
    },
    {
      "stepTitle": "Publish Monthly Growth Digest",
      "actions": [
        "Summarize top 3 shipped wins, top 2 surprising learnings, and cumulative annualized impact for leadership.",
        "Archive stale backlog ideas (> 90 days untouched) to keep the queue sharp."
      ]
    }
  ],
  "rules": [
    "Healthy Experiment Win Rate: 20-35% (too high = timid tests; too low = weak research).",
    "Experiment Velocity Target: Define a realistic weekly launch cadence (e.g., 2-4 tests/week across paid, lifecycle, and CRO).",
    "Every concluded test must have a screenshot and a 2-sentence takeaway in the repository within 48 hours."
  ],
  "pitfalls": [
    "Turning the weekly growth meeting into a 60-minute status read-out with zero decisions.",
    "Deleting losing test records or forgetting to document creative/copy screenshots.",
    "Counting 'launched' tweaks without pre-defined hypotheses or measurement plans as experiments."
  ],
  "checklist": [
    "45-minute Weekly Growth Review meeting agenda and pre-read template.",
    "Searchable Experiment Repository schema (tags, metrics, screenshots, learnings).",
    "Velocity, conclusion-rate, and win-rate tracking dashboard.",
    "Monthly executive Growth Digest template."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
