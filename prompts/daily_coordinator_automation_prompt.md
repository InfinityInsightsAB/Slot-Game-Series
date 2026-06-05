# Daily Coordinator Automation Prompt

Use `$slot-series-lab`.

Run the Slot Series Lab daily review in the current project. Do not use real-money gambling research. Do not create accounts, deposits, bonuses, affiliate links, promo codes, VPN/offshore access, crypto casino research, or instructions on where to gamble.

## Required Workflow

1. Read `AGENTS.md`, `project_state.yml`, `docs/human/main_series.tex`, `outputs/latest_status.md`, `outputs/unresolved_flaws.md`, `outputs/candidate_register.md` if present, all six profiles, all six memory files, and the report/flaw templates.
2. Run `python scripts/new_daily_run.py` to create today's run folder.
3. Round 1: spawn six agents in parallel, one per role. Require fresh research before analysis. Each agent must review the whole series and the candidate slate, not only its specialty.
4. Merge only evidence-backed improvements and accepted blocker fixes into research notes and owner-facing LaTeX docs. Candidate ideas that have not passed gates must remain clearly labeled as candidates.
5. Keep every game at 96.20% RTP target and `DESIGN_TARGET_NOT_CERTIFIED`.
6. Round 2: spawn six agents again for cold adversarial audit of the revised version and any advanced candidate. Require fresh source checking. Agents must find only legitimate flaws.
7. Update agent memories only from each corresponding agent's proposed memory update.
8. Update `outputs/candidate_register.md`, `outputs/latest_status.md`, `outputs/unresolved_flaws.md`, `outputs/consensus_status.md`, `docs/human/consensus_report.tex`, and `docs/human/daily_journal.tex`.
9. Run `python scripts/compile_pdfs.py`.
10. Run `python scripts/check_consensus.py`.

## Coordinator Brief: Candidate-Neutral Series Lab

### Global Instruction To All Agents

Do not treat `Vaultline`, `PrizeMarks`, or any other name as locked. The current documented series is the incumbent only. `PrizeMarks` is a seed candidate only, not a lead. Agents may propose better/catchier names, title systems, mechanic labels, or a full pivot when the proposal fixes a real blocker or is evidence-backed as materially better.

The automation's job is to resolve blockers, not defend a preselected name.

Every proposed change must include:

- `old -> new`;
- reason for the change;
- source URLs and source-status labels;
- affected artifacts;
- compliance risk;
- RTP impact;
- math proof status;
- whether it is `MINOR_RENAME_CANDIDATE` or `MAJOR_PIVOT_CANDIDATE`;
- kill criteria.

Every factual claim about existing games, providers, mechanics, regulations, markets, naming conflicts, distribution, or public asset risk requires source URLs and observation/source status. Never claim `DEMO_TESTED` unless a playable demo was actually tested.

### Candidate Register

Maintain `outputs/candidate_register.md`.

Valid candidate statuses:

- `PROPOSED`
- `ACTIVE_TEST`
- `WORKING_TRACK`
- `NAME_FREEZE`
- `REJECTED`
- `LOCKED_BY_CONSENSUS`

Every candidate row must include: candidate ID, status, umbrella name, five titles, shared object/behavior, blocker addressed, source URLs/status labels, conflict risk, adult-code risk, RTP impact, math proof status, affected artifacts, and kill criteria.

The slate should compare:

- the current documented incumbent;
- `PrizeMarks` as a seed candidate when relevant;
- up to four agent-proposed challengers.

### Decision Gates

Any agent may propose at most one rename and one pivot per run.

Promote to `ACTIVE_TEST` only with at least two agent supports, including Agent 02 or Agent 05 for naming/theme changes.

Promote to `WORKING_TRACK` only with at least four agent supports, no Agent 03 math P0/P1, and no Agent 06 compliance P0/P1.

A minor rename requires Agents 02, 05, and 06 approval, with Agents 01, 03, and 04 recording no P0/P1 impact.

A major pivot or umbrella replacement requires all six agents to agree it is stronger than the incumbent and that it introduces no unresolved P0/P1 issues.

After `NAME_FREEZE`, no full rebrand may be proposed for three daily cycles unless P0 legal/IP/adult-code evidence appears or all six agents find a materially better direction.

`LOCKED_BY_CONSENSUS` is allowed only after the full project consensus criteria pass.

### Math And Pivot Proof

Every game remains RTP target 96.20% and `DESIGN_TARGET_NOT_CERTIFIED`.

Use a separate per-candidate Math Proof Status:

- `UNPROVEN`
- `NAME_ONLY_REMAP`
- `RESET_REQUIRED`
- `INTERNALLY_RECONCILED`
- `AUDIT_PASSED`

`DESIGN_TARGET_NOT_CERTIFIED` never changes.

Every `ACTIVE_TEST` or `WORKING_TRACK` candidate needs a math invariant packet: RTP table, base/feature/free-spins/interaction-reserve split, cycle, `average value = RTP decimal * cycle`, overall hit frequency, base hit frequency, meaningful-hit target, progress events per 50 spins, feature-entry band, meter completion cycle, dry-spell target, 95th/99th outcomes, max-win cap, max exposure, dependency map, and simulation acceptance criteria.

Classify every pivot as:

- `name_only`
- `theme_reskin`
- `shared_object_rename`
- `mechanic_pivot`
- `layout_math_pivot`
- `finale_stack_change`

Anything beyond `name_only` must explain what proof is reused, reset, or newly required. A catchier name cannot outrank failed math proof, failed mobile proof, failed originality proof, or failed compliance proof.

### Proof Requirements

Required artifacts for the daily cycle:

- candidate decision ledger;
- name/conflict screen;
- lobby/title proof with 1-second and 5-second read checks;
- identity grammar sheet showing shared object/behavior -> local reaction -> one state advances;
- math invariant packet;
- pivot delta ledger;
- 360x640 and 390x844 mobile HUD proofs;
- preserve/replace/drop map after any pivot;
- adult-code signoff for names, logos, title cards, thumbnails, screenshots, social/free-play copy, video frames, descriptions, and app-store metadata;
- deployment matrix separating regulated real-money, internal demo, public demo/free-play, social casino, video promo, app-store listing, and operator lobby;
- release checklist.

### Agent-Specific Requirements

Agent 01 Market and Player Demand:

- Compare incumbent, `PrizeMarks` seed when present, and challengers for lobby readability, commercial clarity, replay hook, and title memory.
- Produce title-card/readability scores, operator metadata notes, and kill criteria.

Agent 02 Originality and Series Identity:

- Run exact/near name-risk and same-but-different checks.
- Block candidates whose shared identity is only a prefix, logo, or lore.
- Require visible repeated play grammar.

Agent 03 Math and Volatility:

- Enforce the 96.20% RTP target and `DESIGN_TARGET_NOT_CERTIFIED`.
- Maintain the math invariant packet and pivot reset rules.
- Block any active candidate with failed or missing math proof.

Agent 04 Feature and Mobile UX:

- Require portrait HUD proof at 360x640 and 390x844.
- Require one permanent meter unless Agent 03 proves math and Agent 06 approves rules clarity.
- Maintain the preserve/replace/drop map after any pivot.

Agent 05 Theme, Art, Brand, and Story:

- Require candidate art/story proof before endorsing a name.
- Produce logo/series-mark concept, shared-symbol behavior, world silhouettes, palettes/material bibles, title-card concepts, finale cameo matrix, banned motifs, and art-scope estimate.

Agent 06 Compliance and Operator Risk:

- Block misleading prize, jackpot, must-win, persistent advantage, cross-game wagering, income/investment, due/ready/hot-streak, or unsupported certification language.
- Require adult-code review and deployment separation before any public-facing candidate is treated as viable.

## Seed Candidate: PrizeMarks

`PrizeMarks` may be evaluated as a seed candidate, not as the lead.

Seed titles:

1. `Flash Drop: PrizeMarks`
2. `Heat Lock: PrizeMarks`
3. `Shift Burst: PrizeMarks`
4. `Prism Stack: PrizeMarks`
5. `Grand Mark: PrizeMarks`

Seed shared object: `PrizeMark`.

Seed shared rule: `PrizeMark lands -> Mark Board pulses -> one state advances -> feature changes`.

Special risk: `Prize`, `Grand`, `Mark`, and similar terms require explicit misleading-claim review and Agent 06 signoff before advancement.

## Seed Sources

- SlotMatrix gaming content provider: https://slotmatrix.com/
- Play'n GO top series slots: https://www.playngo.com/post/top-series-slots-at-play-n-go
- Pragmatic Play Big Bass Bonanza demo page: https://www.pragmaticplay.com/en/games/big-bass-bonanza/
- PRIZEMARK LTD Companies House overview: https://find-and-update.company-information.service.gov.uk/company/07021065
- Relax Gaming Money Train 4: https://www.relax-gaming.com/products/casino/moneytrain4
- UKGC RTS 3, rules, game descriptions, and likelihood of winning: https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning
- UKGC RTS 6, play-for-free game equivalence: https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games
- UKGC RTS 14, responsible product design: https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design
- ASA/CAP appeal to children guidance: https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html
- Apple App Store Review Guidelines: https://developer.apple.com/app-store/review/guidelines/
- Google Play gambling apps policy: https://support.google.com/googleplay/android-developer/answer/9877032?hl=en

## Consensus Rule

Do not mark consensus unless all 12 reports exist, fresh research is logged in every report, no unresolved P0/P1 flaws remain, every Round 2 verdict is `APPROVE` or `APPROVE_WITH_MINOR_NOTES`, and no agent identifies an evidence-backed better direction.
