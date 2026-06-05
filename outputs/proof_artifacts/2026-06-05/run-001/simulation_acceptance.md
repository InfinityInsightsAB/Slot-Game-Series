# Agent 03 Simulation Acceptance Criteria

Date: 2026-06-05
Owner: Agent 03, Math and Volatility Modeler
Global RTP target: 96.20% per game.
Global status: DESIGN_TARGET_NOT_CERTIFIED.
Simulation status: NOT_RUN.
Demo/free-play note: no playable demo was tested, and no source is labeled DEMO_TESTED.

## Source Basis

| URL | Observation Status | Retrieved Date | Acceptance Use |
|---|---|---|---|
| https://netent.com/games/starburst/ | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public page reports RTP, hit frequency, max payout, and feature summary together, supporting multi-field acceptance. |
| https://netent.com/games/wild-bazaar | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public page reports RTP, hit frequency, max payout, layout, and wild features together. |
| https://netent.com/games/drive | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public page shows multiplier wilds, free spins, collect meter behavior, RTP, hit frequency, and max payout together. |
| https://netent.com/games/starburst-galaxy | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public page shows similar RTP/hit frequency can still have high max payout and layered features, so tail tests are mandatory. |
| https://www.relax-gaming.com/products/casino/moneytrain4 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Extreme feature-stack and 150,000x max-win caution for rejecting high-tail drift. |
| https://igaming.lnw.com/portfolio/ | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Operator-facing fields include RTP, max exposure, channel, and volatility, so these must be simulation outputs. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Requires clear rules, collection-token state, RTP/likelihood, and prize/max-win information. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Future free-play/demo versions must represent game rules, likelihood, and prize distribution accurately unless clearly labeled as boosted/non-gameplay demonstration. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Product cadence and presentation constraints make dry-spell and false-win treatment part of math acceptance. |

## Simulation Levels

| Level | Minimum Run | Purpose | Pass Meaning |
|---|---:|---|---|
| Smoke | 2,000,000 spins per game | Catch broken state machines, impossible caps, missing resets, and obvious RTP drift. | May proceed to design simulation only. |
| Design | 50,000,000 spins per game | Estimate RTP components, hit frequency, feature cycles, dry-spell percentiles, feature percentiles, and reserve usage. | May be reviewed by agents as concept math. |
| Prototype Final | 250,000,000 spins per game or exact enumeration where practical | Stabilize rare feature tails, cap behavior, 99th percentile outcomes, and max exposure. | May be submitted to cold audit, still DESIGN_TARGET_NOT_CERTIFIED. |

No level is certification. Certified math requires an external process outside this concept packet.

## Shared Pass/Fail Criteria

| Area | Pass Criteria | Fail Severity |
|---|---|---|
| RTP total | Simulated total RTP is 96.20% +/- 0.20 percentage points at Design level and +/- 0.05 percentage points at Prototype Final level. | P1 if outside tolerance; P0 if impossible to reconcile without changing target. |
| RTP buckets | Base, feature, free-spin, and reserve buckets reconcile to the card allocation. Feature values exclude ordinary base line/ways wins unless mapped to Interaction Reserve. | P1 if unreconciled or reserve is hidden value. |
| Interaction Reserve | Reserve is non-negative, fully assigned to dependency buckets, and does not exceed the listed reserve. | P1 if negative, unassigned, or hiding tail value. |
| Hit frequency | Overall and base hit frequency fall inside each game card's target band. | P1 if outside target; P1/P0 if base becomes dead. |
| Meaningful hits | Meaningful-hit rate meets or exceeds each game target. Stake-or-less returns are counted for math but not celebrated as wins. | P1 if missed. |
| Collect frequency | Collect-object appearance is within +/- 10% of target at Design level and +/- 5% at Prototype Final level. | P1 if missed or if HUD promise differs from math. |
| Meter completion | Expected meter/board completion is within +/- 12% at Design level and +/- 6% at Prototype Final level. | P1 if missed. |
| Feature entry | Feature-entry cycles fall inside the listed bands. | P1 if too rare for stated volatility or too frequent for RTP value. |
| Dry spells | 95th and 99th percentile no-hit spells do not exceed the game card targets. | P1 if exceeded. |
| Feature percentiles | 95th and 99th percentile feature outcomes do not exceed the game card targets. | P1 if exceeded; P0 if they force High volatility without unanimous approval. |
| Max exposure | No simulated or enumerated outcome exceeds the hard cap. | P0 if breached. |
| State clarity | Every visible state can be described in one help/rules sentence and displayed on HUD. | P1 if unclear; P0 if misleading. |
| Reset/carry-over | Reset and carry-over behavior matches the dependency map. No cross-session persistent value exists. | P1 if wrong; P0 if hidden persistent advantage is introduced. |
| Demo/free-play | Any future public/internal demo that represents gameplay uses matching rules, probabilities, and prize distribution, or is explicitly labeled as boosted/non-gameplay demonstration. | P1/P0 depending on public exposure. |

## Per-Game Acceptance Matrix

| Game | Collect Target | Meter/Board Target | Major Feature Entry | Free Spins Entry | Dry-Spell Target | P95/P99 Feature Target | Max Exposure |
|---|---|---|---|---|---|---|---|
| Neon Harbor | Signal Buoy paid collect 1 in 80; optional zero-value Beacon Flash 1 in 16-22 | Beacon meter 1 in 400; total Harbor Hold 1 in 145 using direct path | Harbor Hold 1 in 135-160 | 1 in 200-240 | P95 <=11; P99 <=18 no-hit spins | Hold P95 <=45x, P99 <=120x; FS P95 <=70x, P99 <=180x | <=1,500x |
| Ember Station | Spark Ticket 1 in 70 | Station Gauge 1 in 210; total Charged Rail 1 in 155 using direct path | Charged Rail 1 in 145-170 | 1 in 220-265 | P95 <=14; P99 <=22 no-hit spins | Rail P95 <=70x, P99 <=180x; FS P95 <=100x, P99 <=260x | <=2,500x |
| Moon Circuit | Lap Marker 1 in 65; Drift Wild movement 1 in 60 | Lap event 1 in 130 | Lap/free-spin combined 1 in 78-96 | 1 in 240-285 | P95 <=11; P99 <=18 no-hit spins | Lap P95 <=35x, P99 <=90x; FS P95 <=80x, P99 <=190x | <=1,500x |
| Tide Exchange | Pearl-Index Key 1 in 75 | Chamber lock 1 in 225; total Chamber Respins 1 in 170 using direct path | Chamber Respins 1 in 155-185 | 1 in 225-270 | P95 <=14; P99 <=22 no-hit spins | Chamber P95 <=80x, P99 <=220x; FS P95 <=110x, P99 <=290x | <=2,500x |
| Crown Garden | Bloom Sigil 1 in 42.5; City Stamp 1 in 90 | Bloom meter 1 in 170; City Stamp is one active overlay, not a board | Signal Respins 1 in 155-185 | 1 in 240-285 | P95 <=15; P99 <=24 no-hit spins | Respin P95 <=90x, P99 <=250x; FS P95 <=150x, P99 <=420x | <=3,000x |

## Game-Specific Fail Conditions

### Neon Harbor

- FAIL if Harbor Hold appears to be meter-only while still occurring near 1 in 145; the direct Signal Key hold path must be shown in rules or the cycle must be changed.
- FAIL if Beacon Flash becomes a second paid feature bucket instead of zero-value texture.
- FAIL if overall hit frequency falls below 28.0% or base hit frequency falls below 24.0%.

### Ember Station

- FAIL if the slim signal reel stores a second persistent meter or a separate progress track.
- FAIL if charged-rail wilds push Interaction Reserve above 3.50%.
- FAIL if dry-spell P99 exceeds 22 no-hit spins.

### Moon Circuit

- FAIL if Drift Wild movement creates persistent advantage outside the visible spin or feature.
- FAIL if lap progress becomes a full racing dashboard or a second meter.
- FAIL if max exposure exceeds 1,500x or Free Spins P99 exceeds 190x.

### Tide Exchange

- FAIL if Pearl-Index Keys imply skill, profit, due results, income, investment, guaranteed return, or financial-solution framing.
- FAIL if chamber-map multipliers push Interaction Reserve above 3.50%.
- FAIL if Chamber Respins P99 exceeds 220x or max exposure exceeds 2,500x.

### Crown Garden

- FAIL if more than one City Stamp modifier can be active at the same time.
- FAIL if any modifier persists cross-session or needs more than one help-screen sentence.
- FAIL if Free Spins P99 exceeds 420x, if the hard cap exceeds 3,000x, or if the outcome distribution reads Medium-High/High without unanimous approval.

## Required Simulation Outputs

Every simulation report must include:

- seed/version/hash and model commit or file reference;
- total spins and feature-event counts;
- total RTP and bucket RTP with confidence interval;
- hit frequency, base hit frequency, and meaningful-hit rate;
- collect-object frequency and meter completion frequency;
- direct-trigger frequency where used;
- feature-entry frequency and average feature value;
- no-hit dry-spell P50, P75, P90, P95, and P99;
- feature outcome P50, P75, P90, P95, P99, max observed, and theoretical cap;
- max exposure and cap-breach count;
- reserve allocation by dependency bucket;
- reset/carry-over audit counts;
- stake-or-less return count and presentation flag;
- list of any rule text or HUD state that cannot be generated from the state variables.

## Approval Rule

Agent 03 may move an incumbent game from INTERNALLY_RECONCILED to AUDIT_PASSED only after simulation outputs satisfy this file and a cold audit accepts the packet. Until then, every game remains DESIGN_TARGET_NOT_CERTIFIED and not consensus-locked.

