# AGENTS.md

## Repository Rules

- Before changing anything, read `project_state.yml`, `docs/human/main_series.tex`, `outputs/latest_status.md`, `outputs/unresolved_flaws.md`, all six agent profiles, and the relevant memory file.
- Human-owner documents must be LaTeX source in `docs/human/*.tex` and compiled PDFs in `build/*.pdf` when possible.
- Agent-facing files may be Markdown in `agents/`, `research/`, `prompts/`, and `outputs/`.
- Every factual claim about existing games, providers, mechanics, market trends, math figures, compliance topics, distribution, or regulation must include a source URL in Markdown notes or a LaTeX footnote/source table in human docs.
- Mark every observation as one of: `DEMO_TESTED`, `VIDEO_OBSERVED`, `OFFICIAL_PAGE_RESEARCHED`, `OFFICIAL_PDF_SHEET_RESEARCHED`, `REGULATOR_SOURCE_RESEARCHED`, `PARTNER_PAGE_RESEARCHED`, or `SECONDARY_SOURCE_RESEARCHED`.
- Never fake testing. Do not claim a playable demo was tested unless it actually was.
- Use demo/free-play observation only. Do not use or recommend real-money gambling for research.
- No account creation, deposits, bonuses, affiliate links, promo codes, VPN/offshore access, crypto casinos, or instructions on where to gamble.
- Treat all game math as concept math unless certified. Use `DESIGN_TARGET_NOT_CERTIFIED`.
- Every game currently assumes 96.20% RTP and must include a breakdown by base wins, features, free spins, and interaction reserves where needed.
- Default volatility target is Low, Low-Medium, or Medium. One Medium-High or High exception requires unanimous, evidence-based approval from all six agents.
- Agents must be strict but fair. A blocking flaw must be legitimate, evidence-based or logic-based, material, and paired with a concrete fix or test.
- Do not raise flaws merely to be adversarial.

## Consensus Standard

Consensus is reached only when:

- The latest daily run includes Round 1 and Round 2 reports from all six agents.
- Each report logs fresh research sources.
- No unresolved P0 or P1 flaws remain.
- All final Round 2 verdicts are `APPROVE` or `APPROVE_WITH_MINOR_NOTES`.
- No agent can name an evidence-backed better direction.

Never mark consensus because the documents are long, because the run is tiring, or because agents want to finish.

## Build And Checks

Use Python-first commands in this Windows workspace:

```powershell
python scripts/compile_pdfs.py
python scripts/check_consensus.py
python scripts/new_daily_run.py
```
