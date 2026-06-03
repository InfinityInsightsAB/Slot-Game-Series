# Daily Coordinator Automation Prompt

Use `$slot-series-lab`.

Run the Slot Series Lab daily review in the current project. Do not use real-money gambling research. Do not create accounts, deposits, bonuses, affiliate links, promo codes, VPN/offshore access, crypto casino research, or instructions on where to gamble.

## Required Workflow

1. Read `AGENTS.md`, `project_state.yml`, `docs/human/main_series.tex`, `outputs/latest_status.md`, `outputs/unresolved_flaws.md`, all six profiles, all six memory files, and the report/flaw templates.
2. Run `python scripts/new_daily_run.py` to create today's run folder.
3. Round 1: spawn six agents in parallel, one per role. Require fresh research before analysis. Each agent must review the whole series and produce a report using `agents/templates/agent_report_template.md`.
4. Merge evidence-backed improvements into research notes and owner-facing LaTeX docs. Keep every game at 96.20% RTP target and `DESIGN_TARGET_NOT_CERTIFIED`.
5. Round 2: spawn six agents again for cold adversarial audit of the revised version. Require fresh source checking. Agents must find only legitimate flaws.
6. Update agent memories only from each corresponding agent's proposed memory update.
7. Update `outputs/latest_status.md`, `outputs/unresolved_flaws.md`, `outputs/consensus_status.md`, `docs/human/consensus_report.tex`, and `docs/human/daily_journal.tex`.
8. Run `python scripts/compile_pdfs.py`.
9. Run `python scripts/check_consensus.py`.

## Consensus Rule

Do not mark consensus unless all 12 reports exist, fresh research is logged in every report, no unresolved P0/P1 flaws remain, every Round 2 verdict is `APPROVE` or `APPROVE_WITH_MINOR_NOTES`, and no agent identifies an evidence-backed better direction.
