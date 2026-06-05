# Rules Clarity Checklist

Run date: 2026-06-05  
Owner: Agent 06 - Compliance, Operator Risk, and Production  
Scope: all five incumbent games plus candidate rule-language implications  
Status: `RULES_NOT_APPROVED`  
Math status: all games remain RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`

This checklist is for concept rules clarity. It is not a certified rules sheet and does not approve a real-money build.

## Fresh Source Register

| Source | Observation Status | Retrieved | Use |
|---|---|---:|---|
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Rules availability, understandable artwork/text, RTP/likelihood, payouts, current state, and collection-token disclosure. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Free-play equivalence. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-9-progressive-jackpot-systems | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Jackpot rules, funding, eligibility, RTP, current values, award behavior, and reset behavior if jackpot language is used. |
| https://www.mga.org.mt/faqs/where-should-the-game-rules-for-online-games-be-displayed/ | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | One-click online game-rule access. |
| https://www.spelinspektionen.se/globalassets/dokument/engelska/guidelines-for-sifs-2022_3-and-for-chapters-1-and-4-of-lifs-2018_4-maj-2025.pdf | `OFFICIAL_PDF_SHEET_RESEARCHED` | 2026-06-05 | Game name, logged-in time, balance, bet display, outcome visibility, current temporary status, symbol consistency, and optional player choices. |
| https://www.agco.ca/sites/default/files/13-018.pdf | `OFFICIAL_PDF_SHEET_RESEARCHED` | 2026-06-05 | Meaningful and accurate rules, odds, payout/return information, and non-misleading stop/control explanations. |
| https://www.agco.ca/sites/default/files/14-010.pdf | `OFFICIAL_PDF_SHEET_RESEARCHED` | 2026-06-05 | Mobile/browser probability differences and free-to-play non-misrepresentation. |
| docs/human/main_series.tex | `SECONDARY_SOURCE_RESEARCHED` | 2026-06-05 | Current game concepts, RTP tables, feature cycles, and unresolved proof notes. |

## Rules Packet Acceptance Criteria

Every game must have one player-facing rules packet and one internal math/rules packet before public demo, operator lobby, app-store, or regulated-market review.

Player-facing packet must include:

- Game name and version/build ID.
- Layout, lines/ways, symbol meanings, winning outcome definition, and how prizes/payouts are calculated.
- RTP target shown as "RTP target 96.20%" plus `DESIGN_TARGET_NOT_CERTIFIED` until certification exists.
- Volatility descriptor marked as a target, not a certified classification.
- Minimum and maximum stake display, if a stake model exists.
- Maximum win cap or max exposure target, if a cap exists; otherwise "not yet defined" and no public release.
- Rules for every collect symbol, meter, respin, free spins, multiplier, movement, modifier, and carry-over/reset state.
- Current-state display for every multi-state feature, including tokens collected, feature label, active modifier, temporary status, and reset/carry-over note.
- Feature-entry likelihood targets or clear statement that the likelihood is not yet certified and public release is blocked.
- One-click rules/help entry for online game surfaces where applicable.

Internal math/rules packet must include:

- Base wins, feature wins, free spins, interaction reserve, and total RTP target rows summing to `96.20%`.
- Average value formula and per-feature cycle/value calculation.
- Overall hit-frequency target, base hit-frequency target, meaningful-hit target, progress events per 50 spins, feature-entry band, dry-spell target, 95th/99th feature outcomes, max exposure, dependency map, and simulation pass/fail criteria.
- Free-play/demo equivalence note or non-gameplay demonstration label.

## Per-Game Rules Checklist

| Game | Required Rules Fields | Current Agent 06 Status | Blocking Fix |
|---|---|---|---|
| Vaultline: Neon Harbor | 5x4 ways layout; Signal Buoy collect; Harbor Beacon five steps; Harbor Hold Respins; Free Spins with Beacon Multiplier x1 to x5; line/ways wins 69.30%; collects 5.70%; respins 8.20%; free spins 11.00%; reserve 2.00%; total 96.20%. | `BLOCKED`: Signal Buoy hit rate, five-step completion math, direct-trigger path, reset/carry-over, current-state display, and relationship between 1 in 80 collect and 1 in 145 respin cycle are unresolved. | Define whether Signal Buoys are micro-events, meter steps, multi-step symbols, random direct respin triggers, or a separate trigger path; show exact current state and not-a-near-win treatment. |
| Vaultline: Ember Station | 5x3 plus slim signal reel; Spark Ticket collect; Station Gauge; Charged Rail Respins; Free Spins with Route Heat; base wins 64.00%; Spark Ticket 6.50%; respins 9.80%; free spins 12.40%; reserve 3.50%; total 96.20%. | `BLOCKED`: slim signal reel and Route Heat could read as extra systems without one-line player rules and a state map. | State that the slim signal reel is a feature input overlay tied to one Station Gauge; define ticket hit rate, charge effect, charged-reel duration, reset/carry-over, and free-spin Route Heat status. |
| Vaultline: Moon Circuit | 5x4 ways layout; Drift Wild movement; Lap Marker collect; Circuit Lap meter; Free Spins with lap multiplier; base wins 71.40%; movement 4.70%; lap events 6.50%; free spins 10.80%; reserve 2.80%; total 96.20%. | `BLOCKED`: moving wild, lap meter, and multiplier relationship needs player-facing current-state wording and timing rules. | Define when Drift Wilds move, whether movement is deterministic or random, how Lap Markers collect, whether lap progress resets or carries, and how multiplier changes are displayed without speed-pressure copy. |
| Vaultline: Tide Exchange | 6x4 ways layout; Pearl-index key collection; chamber locks; Chamber Respins; Free Spins with chamber map modifiers; base wins 65.50%; keys 7.10%; respins 9.10%; free spins 11.00%; reserve 3.50%; total 96.20%. | `BLOCKED`: financial/exchange terms and chamber map modifiers can mislead unless rules are concrete and copy-linted. | Define key thresholds, chamber unlock order, chamber-map modifier rules, reset/carry-over, active status, and ban income/investment/guarantee wording in rules and help. |
| Vaultline: Crown Garden | 6x4 ways layout; Garden Bloom meter; one active City Stamp modifier; Signal Respins; Five Key Free Spins; base wins 62.50%; cameo modifiers 7.80%; respins 9.20%; free spins 12.70%; reserve 4.00%; total 96.20%. | `BLOCKED`: five callbacks and largest reserve create rules-comprehension and tail-risk gaps. | Freeze one active modifier slot, one timing point, one value source, one animation class, one fail-safe, one help sentence per city, 95th/99th outcomes, max exposure, and comprehension-test criteria. |
| PrizeMarks seed candidate | Seed shared rule: PrizeMark lands -> Mark Board pulses -> one state advances -> feature changes; seed titles: Flash Drop, Heat Lock, Shift Burst, Prism Stack, Grand Mark. | `BLOCKED`: "Prize" and "Grand" can imply guaranteed or jackpot-style rewards if not paired with exact rules and public-copy lint. | Candidate cannot advance until every seed title has rules language proving no guaranteed prize, no jackpot implication, no persistent advantage, and no cross-game wagering. |

## Current-State Display Requirements

| Feature Type | Required Display | Banned Presentation |
|---|---|---|
| Collect meters | Count collected, count needed, reset/carry-over state, next possible feature, and whether direct triggers also exist. | "Almost", "due", "ready", hidden thresholds, false progress, or near-win animations when no award is closer under the rules. |
| Respins | Trigger symbol, entry route, locked symbols, remaining respins, prize values, multiplier/wild state, and feature end condition. | Jackpot/progressive/must-win copy unless a complete jackpot model is reviewed. |
| Free spins | Trigger route, number awarded, additional triggers if any, multiplier/modifier status, remaining spins, and any cap. | Celebrating stake-or-less results as wins in UK-style builds. |
| Moving symbols | What caused movement, where the symbol can move, whether movement is random or deterministic, and whether player input affects outcome. | Suggesting skill, timing, steering, or "stop" control affects RNG outcome when it does not. |
| Temporary modifiers | Active modifier name, duration, value source, reset behavior, and one-line rule. | Hidden stacked modifiers, multiple active finale callbacks, or unexplained value transfers. |

## Demo And Free-Play Rules

- Public demo/free-play must use the same game rules and accurately represent likelihood of winning and prize distribution for the corresponding public concept build, or it must be labeled as non-gameplay/non-final demonstration footage.
- Demo RTP must match the corresponding real-money build if one exists under the relevant market review; for this concept stage, no real-money build exists and no certified RTP exists.
- A public demo must not use boosted frequencies, scripted wins, or edited sequences unless the exact material is labeled.
- Free-play/social copy must not imply cash prizes, crypto, sweepstakes, stakes, deposits, wagering, redemptions, or real-money calls to action.

## Rules Copy Bans

- No "certified", "approved", "market-ready", "operator-ready", "regulator-approved", "guaranteed", "must-win", "due", "ready", "hot", "profit", "income", "investment", "yield", "portfolio", "market-beating", "cashout", "sure", or "trade signal".
- No "jackpot", "progressive", "grand jackpot", or changing pot-value wording until a jackpot model is documented under RTS 9-style fields: funding, seed/ceiling, eligibility, RTP contribution, award method, simultaneous trigger behavior, current value display, cap overflow, and reset.
- No feature-buy, bonus-buy, ante-buy, Win Exchange, or paid direct-entry rules in the default concept package.

## Final Acceptance Criteria

- Every row in the per-game rules checklist is resolved with rules text, state display, and math packet references.
- Rules/help can be reached in one click from game view or menu on restricted display devices.
- Portrait HUD proof shows game name, rules/help entry, bet, balance/session reserve where required, current state, outcome visibility, and active temporary status at 360x640 and 390x844.
- No public rules sheet may omit `RTP target 96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`.
