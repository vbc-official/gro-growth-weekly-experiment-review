<#
.SYNOPSIS
PowerShell runner for standalone skill repository gro-growth-weekly-experiment-review.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/gro-growth-weekly-experiment-review'
)

$ErrorActionPreference = 'Stop'
$SkillId = '350'
$SkillSlug = 'gro-growth-weekly-experiment-review'
$RepoUrl = 'https://github.com/vbc-official/gro-growth-weekly-experiment-review.git'

$RequiredInputs = @(
    @{ Field = 'Active & Completed Experiments'; Detail = 'List of tests launched, concluded, or paused in the past 7 days with primary and guardrail metrics.' },
    @{ Field = 'Prioritized Backlog'; Detail = 'Top 5-10 scored hypotheses ready for next sprint''s launch.' },
    @{ Field = 'Cross-Functional Stakeholders'; Detail = 'Growth lead, paid media, lifecycle, product/eng, and design owners.' },
    @{ Field = 'North Star & Guardrail Metrics'; Detail = 'Primary growth KPIs and non-negotiable guardrail thresholds reviewed each week.' }
)
$Checklist = @(
    '45-minute Weekly Growth Review meeting agenda and pre-read template.',
    'Searchable Experiment Repository schema (tags, metrics, screenshots, learnings).',
    'Velocity, conclusion-rate, and win-rate tracking dashboard.',
    'Monthly executive Growth Digest template.'
)

$WorkflowSteps = @(
    @{ Step = 'Enforce Pre-Read Discipline (24h Before Meeting)'; Actions = @('Require owners to update test metrics, sample size status, and preliminary takeaways in the repository 24 hours prior.', 'Flag any tests hitting statistical significance, sample-size completion, or guardrail violations.') },
    @{ Step = 'Run the Structured 45-Minute Weekly Review'; Actions = @('Minutes 0-10: Review North Star & AARRR guardrail metrics (flag anomalies only).', 'Minutes 10-25: Review completed experiments -> decide Ship Winner, Iterate Hypothesis, or Kill & Archive.', 'Minutes 25-40: Unblock in-flight tests and commit next week''s launch slate. Minutes 40-45: Confirm owners and dates.') },
    @{ Step = 'Log Results in the Learning Repository'; Actions = @('Record: Hypothesis, Channel/Page, Variants (with screenshots), Sample Size, Primary Metric Lift, Guardrails, Decision, and ''Why We Think This Happened''.', 'Tag each entry by Funnel Stage (AARRR), Audience, and Lever so future teams can search in seconds.') },
    @{ Step = 'Track Experiment Velocity and Win Rate'; Actions = @('Track tests launched per week, % reaching clean statistical conclusion, and % winning rate (healthy range: 20-35%).', 'If win rate > 60%, challenge the team to test bolder hypotheses; if < 10%, audit research quality and MDE.') },
    @{ Step = 'Publish Monthly Growth Digest'; Actions = @('Summarize top 3 shipped wins, top 2 surprising learnings, and cumulative annualized impact for leadership.', 'Archive stale backlog ideas (> 90 days untouched) to keep the queue sharp.') }
)
$Rules = @(
    'Healthy Experiment Win Rate: 20-35% (too high = timid tests; too low = weak research).',
    'Experiment Velocity Target: Define a realistic weekly launch cadence (e.g., 2-4 tests/week across paid, lifecycle, and CRO).',
    'Every concluded test must have a screenshot and a 2-sentence takeaway in the repository within 48 hours.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Running Weekly Growth Experiment Reviews and Learning Repositories'
            Category = 'Growth, Paid Ads & CRO'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
