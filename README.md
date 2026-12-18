# Running Weekly Growth Experiment Reviews and Learning Repositories (Vận hành họp đánh giá thử nghiệm tăng trưởng hàng tuần và kho tri thức)

> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-growth-weekly-experiment-review` | **License:** MIT

- **EN:** Runs disciplined weekly growth experiment review meetings and maintains a searchable learning repository so teams compound wins and stop repeating failed tests.
- **VI:** **Vận hành họp đánh giá thử nghiệm tăng trưởng hàng tuần và kho tri thức** - Tổ chức buổi đánh giá thử nghiệm tăng trưởng kỷ luật mỗi tuần và duy trì kho lưu trữ bài học có thể tra cứu giúp đội ngũ nhân rộng chiến thắng và tránh lặp lại thất bại.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Running Weekly Growth Experiment Reviews and Learning Repositories** (**Vận hành họp đánh giá thử nghiệm tăng trưởng hàng tuần và kho tri thức**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Growth teams run ad-hoc tests every week without documenting outcomes or sharing learnings across marketing and product.
- New hires or agencies keep proposing the exact same experiments that failed 6 months ago.
- Leadership needs clear accountability on experiment velocity, win rate, and cumulative revenue impact.

**Sample Prompts (EN / VI):**
- *"Use `gro-growth-weekly-experiment-review` to execute Running Weekly Growth Experiment Reviews and Learning Repositories for my current project."*
- *"Áp dụng skill `gro-growth-weekly-experiment-review` (Vận hành họp đánh giá thử nghiệm tăng trưởng hàng tuần và kho tri thức) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Running Weekly Growth Experiment Reviews and Learning Repositories."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Celebrate high-quality learnings from failed tests just as much as winning tests.
- Keep the weekly meeting focused on decisions (ship, iterate, kill) rather than reading status updates aloud.
- Maintain one central, searchable Experiment Repository as institutional memory.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Active & Completed Experiments** | List of tests launched, concluded, or paused in the past 7 days with primary and guardrail metrics. |
| **Prioritized Backlog** | Top 5-10 scored hypotheses ready for next sprint's launch. |
| **Cross-Functional Stakeholders** | Growth lead, paid media, lifecycle, product/eng, and design owners. |
| **North Star & Guardrail Metrics** | Primary growth KPIs and non-negotiable guardrail thresholds reviewed each week. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Active & Completed Experiments": "<List of tests launched, concluded, or paused in >",
  "Prioritized Backlog": "<Top 5-10 scored hypotheses ready for next sprint>",
  "Cross-Functional Stakeholders": "<Growth lead, paid media, lifecycle, product/eng,>",
  "North Star & Guardrail Metrics": "<Primary growth KPIs and non-negotiable guardrail>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Enforce Pre-Read Discipline (24h Before Meeting)
  - Require owners to update test metrics, sample size status, and preliminary takeaways in the repository 24 hours prior.
  - Flag any tests hitting statistical significance, sample-size completion, or guardrail violations.

### Step 2: Run the Structured 45-Minute Weekly Review
  - Minutes 0-10: Review North Star & AARRR guardrail metrics (flag anomalies only).
  - Minutes 10-25: Review completed experiments -> decide Ship Winner, Iterate Hypothesis, or Kill & Archive.
  - Minutes 25-40: Unblock in-flight tests and commit next week's launch slate. Minutes 40-45: Confirm owners and dates.

### Step 3: Log Results in the Learning Repository
  - Record: Hypothesis, Channel/Page, Variants (with screenshots), Sample Size, Primary Metric Lift, Guardrails, Decision, and 'Why We Think This Happened'.
  - Tag each entry by Funnel Stage (AARRR), Audience, and Lever so future teams can search in seconds.

### Step 4: Track Experiment Velocity and Win Rate
  - Track tests launched per week, % reaching clean statistical conclusion, and % winning rate (healthy range: 20-35%).
  - If win rate > 60%, challenge the team to test bolder hypotheses; if < 10%, audit research quality and MDE.

### Step 5: Publish Monthly Growth Digest
  - Summarize top 3 shipped wins, top 2 surprising learnings, and cumulative annualized impact for leadership.
  - Archive stale backlog ideas (> 90 days untouched) to keep the queue sharp.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Healthy Experiment Win Rate: 20-35% (too high = timid tests; too low = weak research).
- Experiment Velocity Target: Define a realistic weekly launch cadence (e.g., 2-4 tests/week across paid, lifecycle, and CRO).
- Every concluded test must have a screenshot and a 2-sentence takeaway in the repository within 48 hours.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Turning the weekly growth meeting into a 60-minute status read-out with zero decisions.
- [!] Deleting losing test records or forgetting to document creative/copy screenshots.
- [!] Counting 'launched' tweaks without pre-defined hypotheses or measurement plans as experiments.

### Verification Checklist
- [ ] 45-minute Weekly Growth Review meeting agenda and pre-read template.
- [ ] Searchable Experiment Repository schema (tags, metrics, screenshots, learnings).
- [ ] Velocity, conclusion-rate, and win-rate tracking dashboard.
- [ ] Monthly executive Growth Digest template.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/gro-growth-weekly-experiment-review.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\gro-growth-weekly-experiment-review` (Windows) or `~/.gemini/config/plugins/gro-growth-weekly-experiment-review` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/gro-growth-weekly-experiment-review/` into `.agents/skills/gro-growth-weekly-experiment-review` or `.claude/skills/gro-growth-weekly-experiment-review`.

### Repository Layout / Cấu trúc tệp
```text
gro-growth-weekly-experiment-review/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/gro-growth-weekly-experiment-review/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
