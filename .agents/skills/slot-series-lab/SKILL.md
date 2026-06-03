---
name: slot-series-lab
description: Use this for strict daily multi-agent research, critique, math review, and LaTeX/PDF updating for the original five-game slot series project. Trigger when running the Slot Series Lab daily coordinator, researching or revising the series, checking consensus, updating agent memories, or auditing the 96.20% RTP breakdowns.
---

# Slot Series Lab Workflow

Use this skill to run the project workflow for the five-game slot series.

## Required First Reads

Read these before analysis or edits:

1. `project_state.yml`
2. `docs/human/main_series.tex`
3. `outputs/latest_status.md`
4. `outputs/unresolved_flaws.md`
5. All files in `agents/profiles/`
6. Relevant files in `agents/memories/`
7. `agents/templates/flaw_standard.md`
8. `agents/templates/agent_report_template.md`

## Research Rules

- Research before analysis in every daily run.
- Use official provider pages, regulator pages, distribution partner pages, public videos, and clearly labeled demo/free-play sources only.
- Do not use real-money play, account creation, deposits, bonuses, affiliate links, promo codes, VPN/offshore access, or gambling instructions.
- Cite source URLs for every factual claim.
- Record source tier and observation status.

## Daily Coordinator Workflow

Run two independent rounds in one daily coordinator run.

### Round 1: Research And Improvement

1. Create a new daily run folder with `python scripts/new_daily_run.py`.
2. Spawn six agents in parallel, one per project agent role.
3. Instruct every agent to review the whole series, not only its specialty.
4. Require every agent to research first and produce a report using `agents/templates/agent_report_template.md`.
5. Merge only evidence-backed improvements into research notes and LaTeX docs.
6. Keep all math as `DESIGN_TARGET_NOT_CERTIFIED`.

### Round 2: Cold Adversarial Audit

1. Spawn the same six agents again after Round 1 revisions.
2. Require fresh research or explicit re-checking of sources.
3. Ask agents to find legitimate P0/P1/P2 flaws and better directions.
4. Do not accept invented flaws or pure preference.
5. Update `outputs/unresolved_flaws.md`, `outputs/latest_status.md`, `docs/human/consensus_report.tex`, and `docs/human/daily_journal.tex`.

## Memory Updates

- Each agent may propose updates only to its own file in `agents/memories/`.
- The coordinator applies memory updates serially after checking that claims include source URLs and explain why the memory matters.

## Consensus

Run `python scripts/check_consensus.py`. Consensus requires:

- Six Round 1 reports and six Round 2 reports.
- Fresh research logged in every report.
- No unresolved P0/P1 flaws.
- All Round 2 verdicts are `APPROVE` or `APPROVE_WITH_MINOR_NOTES`.
- No report contains an evidence-backed better direction.

## PDF Build

After human doc changes, run:

```powershell
python scripts/compile_pdfs.py
```

If PDF compilation fails, preserve the LaTeX source and read `build/PDF_BUILD_FAILED.txt`.
