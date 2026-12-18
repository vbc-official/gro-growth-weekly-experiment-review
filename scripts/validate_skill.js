#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
