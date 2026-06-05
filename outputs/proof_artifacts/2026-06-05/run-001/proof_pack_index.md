# Proof Pack Index

Date: 2026-06-05
Run: `outputs/proof_artifacts/2026-06-05/run-001`
Latest mirror: `outputs/proof_artifacts/latest`
Coordinator phase: Daily Proof Fixer

## Run Position

Exactly six project role agents produced this proof pack. The pack creates text proof artifacts for the current P1 blockers, but it does not resolve them by itself. Cold audit must still review every artifact before any P1 row can be closed.

Candidate status remains neutral:

| Candidate | Status After Proof Fixer | Reason |
|---|---|---|
| `Vaultline: The Five Signal Cities` | `WORKING_TRACK`; not locked | Strongest current working track. Proof artifacts now exist, but cold audit has not approved them. |
| `PrizeMarks` | `PROPOSED`; not active | Shorter lobby wording, but name/conflict, prize-language, art/world, math, and deployment risks block promotion. |
| New challengers | None proposed | No role agent proposed an evidence-backed challenger in this pass. |

Math status:

- All five incumbent games remain RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`.
- Incumbent math proof status is `INTERNALLY_RECONCILED; NOT AUDIT_PASSED`.
- PrizeMarks math proof status remains `UNPROVEN`.
- No playable demo was tested and no source is labeled `DEMO_TESTED`.

## Artifact Inventory

| Owner | Artifact | P1/P2 Coverage | Acceptance State |
|---|---|---|---|
| Agent 01 Market and Player Demand | `lobby_title_cards.md` | Title/lobby proof; mobile read variants | Produced, pending cold audit |
| Agent 01 Market and Player Demand | `operator_metadata.md` | Operator package realism; metadata fields | Produced, pending cold audit |
| Agent 01 Market and Player Demand | `market_position_proof.md` | Market overlap, title-family proof, kill criteria | Produced, pending cold audit |
| Agent 01 Market and Player Demand | `candidate_decision_ledger.md` | Candidate status and recommendation | Produced, pending cold audit |
| Agent 02 Originality and Series Identity | `concept_source_of_truth.md` | Incumbent/candidate source of truth | Produced, pending cold audit |
| Agent 02 Originality and Series Identity | `series_identity_sheet.md` | Signal Key identity proof | Produced, pending cold audit |
| Agent 02 Originality and Series Identity | `name_conflict_screen.md` | Name/conflict screen; Tide/PrizeMarks risk | Produced, pending cold audit |
| Agent 02 Originality and Series Identity | `candidate_register_updates.md` | Register delta proposal and gates | Produced, coordinator-reviewed |
| Agent 02 Originality and Series Identity | `pivot_delta_ledger.md` | Pivot classifications and reset rules | Produced, pending cold audit |
| Agent 03 Math and Volatility | `math_cards.md` | RTP, hit frequency, percentiles, max exposure | Produced, pending simulation/cold audit |
| Agent 03 Math and Volatility | `meter_dependency_maps.md` | Meter cycles and dependencies | Produced, pending simulation/cold audit |
| Agent 03 Math and Volatility | `math_invariant_packet.md` | 96.20% RTP totals and invariant rules | Produced, pending simulation/cold audit |
| Agent 03 Math and Volatility | `simulation_acceptance.md` | Simulation pass/fail criteria | Produced, pending actual simulation/cold audit |
| Agent 04 Feature and Mobile UX | `portrait_hud_wireframes.md` | 360x640 and 390x844 HUD proof | Produced, pending cold audit |
| Agent 04 Feature and Mobile UX | `pacing_matrices.md` | Progress events, dry spells, animation budgets | Produced, pending cold audit |
| Agent 04 Feature and Mobile UX | `proof_preserve_replace_drop_map.md` | Pivot preservation and reset map | Produced, pending cold audit |
| Agent 04 Feature and Mobile UX | `comprehension_tests.md` | Finale 10-second comprehension script | Produced, pending cold audit |
| Agent 05 Theme, Art, Brand, Story | `art_story_bible.md` | Adult-coded worlds, palettes, art scope | Produced, pending cold audit |
| Agent 05 Theme, Art, Brand, Story | `shared_symbol_silhouettes.md` | Shared symbol behavior sheet | Produced, pending cold audit |
| Agent 05 Theme, Art, Brand, Story | `title_card_concepts.md` | Five title-card concepts and adult-code cues | Produced, pending cold audit |
| Agent 05 Theme, Art, Brand, Story | `finale_cameo_matrix.md` | Crown cameo matrix and scope bounds | Produced, pending cold audit |
| Agent 06 Compliance, Operator Risk, Production | `adult_code_signoff.md` | Public adult-code asset review | Produced, pending cold audit |
| Agent 06 Compliance, Operator Risk, Production | `deployment_matrix.md` | Demo/social/free-play/deployment separation | Produced, pending cold audit |
| Agent 06 Compliance, Operator Risk, Production | `release_checklist.md` | Production compliance release gates | Produced, pending cold audit |
| Agent 06 Compliance, Operator Risk, Production | `rules_clarity_checklist.md` | Rules/current-state clarity gates | Produced, pending cold audit |
| Agent 06 Compliance, Operator Risk, Production | `naming_safety_gate.md` | Naming safety and public-copy lint | Produced, pending cold audit |

## P1 Mapping

| P1 Blocker | Proof Artifacts Now Present | Coordinator Status |
|---|---|---|
| Title and lobby proof | `lobby_title_cards.md`, `title_card_concepts.md`, `operator_metadata.md` | Artifact produced, pending cold audit |
| Series identity and Signal Key proof | `concept_source_of_truth.md`, `series_identity_sheet.md`, `shared_symbol_silhouettes.md` | Artifact produced, pending cold audit |
| Math proof package | `math_cards.md`, `math_invariant_packet.md`, `simulation_acceptance.md` | Artifact produced; simulation not run; pending cold audit |
| Meter cycles and dependency math | `meter_dependency_maps.md`, `math_invariant_packet.md`, `simulation_acceptance.md` | Artifact produced; simulation not run; pending cold audit |
| Portrait mobile UX and pacing | `portrait_hud_wireframes.md`, `pacing_matrices.md`, `comprehension_tests.md` | Artifact produced, pending cold audit |
| Public adult-code asset review | `adult_code_signoff.md`, `title_card_concepts.md`, `art_story_bible.md`, `naming_safety_gate.md` | Artifact produced, pending cold audit |
| Tide Exchange differentiation | `name_conflict_screen.md`, `art_story_bible.md`, `shared_symbol_silhouettes.md`, `title_card_concepts.md`, `naming_safety_gate.md` | Artifact produced, pending cold audit |
| Crown Garden scope and EV clarity | `finale_cameo_matrix.md`, `comprehension_tests.md`, `math_cards.md`, `simulation_acceptance.md` | Artifact produced; simulation not run; pending cold audit |
| Demo/social/free-play deployment | `deployment_matrix.md`, `adult_code_signoff.md`, `release_checklist.md` | Artifact produced, pending cold audit |
| Production compliance acceptance | `release_checklist.md`, `rules_clarity_checklist.md`, `naming_safety_gate.md` | Artifact produced, pending cold audit |

## Source Controls

Every artifact includes source URLs and observation/status labels. Consolidated source notes are in `research/proof_fixer_sources.md`.

Primary checked sources include official provider pages, regulator pages, partner/platform pages, and internal project status documents:

- `OFFICIAL_PAGE_RESEARCHED`: Play'n GO game and series pages, NetEnt game pages, Relax Gaming game pages, Play'n GO Social Casino.
- `REGULATOR_SOURCE_RESEARCHED`: UKGC RTS 3/6/14, UKGC content-marketing sweep, ASA/CAP guidance, MGA player protection.
- `PARTNER_PAGE_RESEARCHED`: Light & Wonder systems/portfolio, Apple App Store guidelines, Google Play policy.
- `SECONDARY_SOURCE_RESEARCHED`: internal project files and public conflict-screen hits where primary clearance was not available.

## Cold Audit Requests

1. Audit every artifact for source coverage, acceptance criteria, and blocker-specific sufficiency.
2. Do not close any P1 row unless the artifact content passes cold audit.
3. Keep consensus false unless all AGENTS.md consensus criteria are satisfied.
4. Treat `Vaultline`, `PrizeMarks`, and any future challenger as candidates until the register gates and consensus standard pass.
