# Slot Series Lab

Research and design lab for a connected five-game online slot series.

The project is intentionally research-first. Owner-facing documents live in
`docs/human/*.tex` and compile to `build/*.pdf`. Agent-facing material lives in
Markdown under `agents/`, `research/`, `prompts/`, and `outputs/`.

## Current Defaults

- Creative direction: broad-market original, not a Fantasma clone.
- Fantasma role: light benchmark for polished mobile-first slots and approachable volatility only.
- RTP target: 96.20% for every concept, marked `DESIGN_TARGET_NOT_CERTIFIED`.
- Volatility: mostly Low, Low-Medium, or Medium. A higher-volatility exception needs unanimous evidence from all six agents.
- Research safety: demo/free-play and public research only. No real-money play, account creation, deposits, affiliate links, promo codes, VPN/offshore access, or gambling instructions.

## Useful Commands

```powershell
python scripts/compile_pdfs.py
python scripts/new_daily_run.py
python scripts/check_consensus.py
```

## Main Files

- `docs/human/main_series.tex` -> master owner document.
- `build/main_series.pdf` -> compiled PDF when LaTeX is available.
- `outputs/latest_status.md` -> current project status for agents.
- `outputs/unresolved_flaws.md` -> open flaw ledger.
- `prompts/daily_coordinator_automation_prompt.md` -> prompt for the later daily automation.
