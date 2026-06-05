# Agent 03 Math Cards

Date: 2026-06-05
Owner: Agent 03, Math and Volatility Modeler
Scope: current five-game incumbent working track, plus candidate-neutral note for the PrizeMarks seed.
Global RTP target: 96.20% for every game.
Global status: DESIGN_TARGET_NOT_CERTIFIED.
Demo/free-play note: no playable demo was tested, and no source is labeled DEMO_TESTED.

## Fresh Source Verification

| Source ID | URL | Source Tier | Observation Status | Retrieved Date | Math Use |
|---|---|---:|---|---|---|
| S1 | https://netent.com/games/starburst/ | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public benchmark showing RTP, hit frequency, max payout, reel format, and simple respin feature load together. |
| S2 | https://netent.com/games/wild-bazaar | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public benchmark showing RTP, hit frequency, max payout, 5x4 format, and multiple wild-spin feature variants together. |
| S3 | https://netent.com/games/drive | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public benchmark showing RTP, hit frequency, max payout, multiplier wilds, free spins, and a carry-forward collect meter. |
| S4 | https://netent.com/games/starburst-galaxy | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Tail-risk benchmark showing similar RTP/hit frequency can coexist with much higher max payout and layered features. |
| S5 | https://www.relax-gaming.com/products/casino/moneytrain4 | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Extreme-tail and feature-stack caution: public page advertises 20+ features and 150,000x max win. |
| S6 | https://www.relax-gaming.com/products/casino/chipspin | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Feature-stack caution with two bonus rounds and 25,000x max win. |
| S7 | https://www.relax-gaming.com/products/casino/clustertumble | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Cluster/tumble feature-tail caution with 20,000x potential and highly volatile positioning. |
| S8 | https://igaming.lnw.com/portfolio/ | T2 | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Operator-facing metadata fields include RTP, max exposure, min/max bet, channel, and volatility. |
| S9 | https://igaming.lnw.com/systems/ | T2 | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Operator context for regulated-market support, responsible-gaming configuration, game-launch support, and asset library expectations. |
| S10 | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Requires clear rules, current state for token collections, RTP/likelihood information, and prize/max-win clarity. |
| S11 | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Responsible-product cadence and presentation constraints are treated as math inputs. |
| S12 | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Future demo/free-play simulations must represent rules, likelihood, and prize distribution accurately unless clearly labeled as non-gameplay/boosted demonstration. |

## Acceptance Criteria For These Cards

- Every game totals exactly 96.20% RTP and remains DESIGN_TARGET_NOT_CERTIFIED.
- Feature average value uses the standing formula: average value = RTP contribution as decimal * cycle.
- Volatility cannot be approved from RTP alone. Each card must include hit frequency, meaningful-hit rate, dry-spell target, feature cycle, percentiles, max exposure, and interaction-reserve map, consistent with public pages that publish RTP, hit frequency, and max payout together (S1, S2, S3, S4).
- A game cannot receive AUDIT_PASSED here because no Monte Carlo or certified math test has been run.
- Current incumbent proof status is INTERNALLY_RECONCILED when arithmetic, cycle logic, dependency reserve, and acceptance criteria are coherent. Simulation status remains NOT_RUN.
- A catchier candidate name cannot outrank failed math proof. PrizeMarks remains a PROPOSED seed with math proof status UNPROVEN until a name-only or reset packet is explicitly produced.

## Candidate-Neutral Math Status

| Candidate | Register Status | Math Proof Status | RTP Impact | Agent 03 Gate |
|---|---|---|---|---|
| Vaultline: The Five Signal Cities | WORKING_TRACK incumbent | INTERNALLY_RECONCILED for the five cards below; NOT AUDIT_PASSED | Keep 96.20% per game | Accept as a concept packet pending simulation and cold audit. |
| PrizeMarks seed | PROPOSED only | UNPROVEN | Must keep 96.20% per game if promoted | NAME_ONLY_REMAP is allowed only if titles/shared object change while layouts, symbol rates, thresholds, feature cycles, reserves, caps, and feature values remain identical. Any mechanic, layout, feature, or finale-stack change is RESET_REQUIRED. |

## Game 1: Vaultline: Neon Harbor

RTP target: 96.20%.
Status: DESIGN_TARGET_NOT_CERTIFIED.
Intended volatility: Low-Medium.
Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| RTP Bucket | RTP | Cycle | Average Value | Proof Note |
|---|---:|---:|---:|---|
| Line/Ways Wins | 69.30% | every spin | base texture | Base share is high enough to avoid a dead opener if hit-frequency targets pass. |
| Signal Buoy Collects | 5.70% | 1 in 80 | 4.56x | Paid buoy pulse value; one-step meter logic is separated below. |
| Harbor Hold Respins | 8.20% | 1 in 145 | 11.89x | Total entry rate from meter completion plus direct Signal Key hold path. |
| Free Spins | 11.00% | 1 in 220 | 24.20x | Beacon Multiplier climax. |
| Interaction Reserve | 2.00% | N/A | N/A | Beacon multiplier, meter completion, respin prize, and line/ways uplift dependencies. |
| Total | 96.20% | N/A | N/A | Required target total. |

| Feel Target | Value |
|---|---|
| Overall hit-frequency target | 28.0% to 32.0% of spins. |
| Base hit-frequency target | 24.0% to 28.0% of spins. |
| Meaningful-hit target | At least 10.5% of spins return >1.0x or produce visible feature progress; stake-or-less returns are not celebrated. |
| Collect-object appearance frequency | Signal Buoy paid collect: 1 in 80; optional non-paying Beacon Flash texture: 1 in 16 to 1 in 22, no RTP bucket. |
| Expected meter/board completion cycle | Five one-step Signal Buoys complete the Beacon at 1 in 400. To preserve the listed 1 in 145 Harbor Hold cycle, a direct Signal Key hold path targets about 1 in 228; combined rate is about 1/400 + 1/228 = 1/145. |
| Feature-entry band | Any major feature: 1 in 80 to 1 in 95; Harbor Hold: 1 in 135 to 1 in 160; Free Spins: 1 in 200 to 1 in 240. |
| Dry-spell target | 95th percentile no-hit spell <= 11 spins; 99th percentile no-hit spell <= 18 spins. |
| Feature outcome targets | Harbor Hold P95 <= 45x and P99 <= 120x; Free Spins P95 <= 70x and P99 <= 180x. |
| Max-win band | 800x to 1,500x. |
| Max exposure | Hard cap at <= 1,500x stake; no jackpot, progressive, must-win, feature-buy, or persistent cross-session value. |
| Interaction reserve | 2.00% total: 0.60% meter/direct-trigger overlap, 0.50% locked-buoy line/ways uplift, 0.70% Beacon Multiplier/free-spin uplift, 0.20% cap and rounding suppression. |
| Simulation pass/fail headline | Pass only if RTP, hit frequency, meter completion, Harbor Hold entry, free-spin entry, dry-spell, P95/P99, and max cap all stay inside this card. |

## Game 2: Vaultline: Ember Station

RTP target: 96.20%.
Status: DESIGN_TARGET_NOT_CERTIFIED.
Intended volatility: Medium.
Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| RTP Bucket | RTP | Cycle | Average Value | Proof Note |
|---|---:|---:|---:|---|
| Line/Ways Wins | 64.00% | every spin | base texture | Medium base share; must not become dead between rail events. |
| Spark Ticket Charges | 6.50% | 1 in 70 | 4.55x | One-spin charged rail value and Station Gauge progress. |
| Charged Rail Respins | 9.80% | 1 in 155 | 15.19x | Total entry rate from Station Gauge plus low-frequency direct charged-rail path. |
| Free Spins | 12.40% | 1 in 240 | 29.76x | Route Heat ladder value. |
| Interaction Reserve | 3.50% | N/A | N/A | Wild rail, Route Heat, signal reel, and line-win dependencies. |
| Total | 96.20% | N/A | N/A | Required target total. |

| Feel Target | Value |
|---|---|
| Overall hit-frequency target | 25.0% to 29.0% of spins. |
| Base hit-frequency target | 20.0% to 24.0% of spins. |
| Meaningful-hit target | At least 9.0% of spins return >1.0x or produce visible feature progress; stake-or-less returns are not celebrated. |
| Collect-object appearance frequency | Spark Ticket paid charge: 1 in 70; non-paying heat flicker allowed at 1 in 18 to 1 in 24 if it does not imply feature readiness. |
| Expected meter/board completion cycle | Three one-step Spark Tickets complete the Station Gauge at 1 in 210. To preserve 1 in 155 Charged Rail Respins, direct charged-rail entry targets about 1 in 591; combined rate is about 1/210 + 1/591 = 1/155. |
| Feature-entry band | Any major feature: 1 in 88 to 1 in 108; Charged Rail Respins: 1 in 145 to 1 in 170; Free Spins: 1 in 220 to 1 in 265. |
| Dry-spell target | 95th percentile no-hit spell <= 14 spins; 99th percentile no-hit spell <= 22 spins. |
| Feature outcome targets | Charged Rail Respins P95 <= 70x and P99 <= 180x; Free Spins P95 <= 100x and P99 <= 260x. |
| Max-win band | 1,500x to 2,500x. |
| Max exposure | Hard cap at <= 2,500x stake; no jackpot, progressive, must-win, feature-buy, or persistent cross-session value. |
| Interaction reserve | 3.50% total: 1.20% charged-rail wild uplift into line/ways wins, 1.10% Route Heat/free-spin uplift, 0.70% slim signal reel/gauge overlap, 0.50% cap and rounding suppression. |
| Simulation pass/fail headline | Pass only if the signal reel remains a feature input, not a second permanent meter, and all cycle/value/tail limits stay inside this card. |

## Game 3: Vaultline: Moon Circuit

RTP target: 96.20%.
Status: DESIGN_TARGET_NOT_CERTIFIED.
Intended volatility: Low-Medium.
Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| RTP Bucket | RTP | Cycle | Average Value | Proof Note |
|---|---:|---:|---:|---|
| Line/Ways Wins | 71.40% | every spin | base texture | Highest base share in the incumbent set. |
| Drift Wild Movement | 4.70% | 1 in 60 | 2.82x | Frequent movement value, not a second meter. |
| Lap Multiplier Events | 6.50% | 1 in 130 | 8.45x | Visible lap progression event. |
| Free Spins | 10.80% | 1 in 260 | 28.08x | Controlled lap-multiplier climax. |
| Interaction Reserve | 2.80% | N/A | N/A | Moving wild, lap multiplier, and free-spin uplift dependencies. |
| Total | 96.20% | N/A | N/A | Required target total. |

| Feel Target | Value |
|---|---|
| Overall hit-frequency target | 28.0% to 32.0% of spins. |
| Base hit-frequency target | 24.0% to 28.0% of spins. |
| Meaningful-hit target | At least 10.5% of spins return >1.0x, move a Drift Wild with win relevance, or advance lap state visibly. |
| Collect-object appearance frequency | Lap Marker appearance: 1 in 65; every second marker creates the 1 in 130 Lap Multiplier Event. Drift Wild movement stays at 1 in 60. |
| Expected meter/board completion cycle | Two Lap Markers complete a lap at 1 in 130; lap meter resets after the lap event. |
| Feature-entry band | Any lap/free-spin feature: 1 in 78 to 1 in 96; Lap Multiplier Event: 1 in 120 to 1 in 145; Free Spins: 1 in 240 to 1 in 285. |
| Dry-spell target | 95th percentile no-hit spell <= 11 spins; 99th percentile no-hit spell <= 18 spins. |
| Feature outcome targets | Lap Multiplier Event P95 <= 35x and P99 <= 90x; Free Spins P95 <= 80x and P99 <= 190x. |
| Max-win band | 800x to 1,500x. |
| Max exposure | Hard cap at <= 1,500x stake; no jackpot, progressive, must-win, feature-buy, or persistent cross-session value. |
| Interaction reserve | 2.80% total: 1.00% Drift Wild/ways continuation, 0.80% lap multiplier/free-spin uplift, 0.40% same-spin Drift Wild plus Lap Marker overlap, 0.60% cap and rounding suppression. |
| Simulation pass/fail headline | Pass only if movement frequency creates felt texture without pushing max exposure or percentile tails above Low-Medium limits. |

## Game 4: Vaultline: Tide Exchange

RTP target: 96.20%.
Status: DESIGN_TARGET_NOT_CERTIFIED.
Intended volatility: Medium.
Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| RTP Bucket | RTP | Cycle | Average Value | Proof Note |
|---|---:|---:|---:|---|
| Line/Ways Wins | 65.50% | every spin | base texture | Balanced base share; must avoid hidden economy feel. |
| Pearl-Index Key Collects | 7.10% | 1 in 75 | 5.33x | Key progress and small reveal value. |
| Chamber Respins | 9.10% | 1 in 170 | 15.47x | Total entry rate from chamber locks plus low-frequency direct pressure-door path. |
| Free Spins | 11.00% | 1 in 245 | 26.95x | Chamber map modifier value. |
| Interaction Reserve | 3.50% | N/A | N/A | Key threshold, chamber map, wild, and multiplier dependencies. |
| Total | 96.20% | N/A | N/A | Required target total. |

| Feel Target | Value |
|---|---|
| Overall hit-frequency target | 25.0% to 29.0% of spins. |
| Base hit-frequency target | 21.0% to 25.0% of spins. |
| Meaningful-hit target | At least 9.0% of spins return >1.0x or produce visible key/chamber progress; stake-or-less returns are not celebrated. |
| Collect-object appearance frequency | Pearl-Index Key paid collect: 1 in 75; non-paying exchange-bell pulse allowed at 1 in 18 to 1 in 26 if it does not imply profit, readiness, or due status. |
| Expected meter/board completion cycle | Three Pearl-Index Keys complete a chamber lock at 1 in 225. To preserve 1 in 170 Chamber Respins, direct pressure-door entry targets about 1 in 696; combined rate is about 1/225 + 1/696 = 1/170. |
| Feature-entry band | Any major feature: 1 in 92 to 1 in 112; Chamber Respins: 1 in 155 to 1 in 185; Free Spins: 1 in 225 to 1 in 270. |
| Dry-spell target | 95th percentile no-hit spell <= 14 spins; 99th percentile no-hit spell <= 22 spins. |
| Feature outcome targets | Chamber Respins P95 <= 80x and P99 <= 220x; Free Spins P95 <= 110x and P99 <= 290x. |
| Max-win band | 1,500x to 2,500x. |
| Max exposure | Hard cap at <= 2,500x stake; no jackpot, progressive, must-win, feature-buy, investment, income, profit, or guaranteed-return framing. |
| Interaction reserve | 3.50% total: 1.20% chamber-map wild/multiplier line uplift, 0.90% key-threshold/respin overlap, 0.80% pearl-index/free-spin map uplift, 0.60% cap and rounding suppression. |
| Simulation pass/fail headline | Pass only if the key/chamber system is explainable as collection math and does not create financial-solution or due-state implication. |

## Game 5: Vaultline: Crown Garden

RTP target: 96.20%.
Status: DESIGN_TARGET_NOT_CERTIFIED.
Intended volatility: Medium.
Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| RTP Bucket | RTP | Cycle | Average Value | Proof Note |
|---|---:|---:|---:|---|
| Line/Ways Wins | 62.50% | every spin | base texture | Lowest base share in the set; hit-frequency and dry-spell tests are mandatory. |
| City Cameo Modifiers | 7.80% | 1 in 90 | 7.02x | One active modifier at a time; not a stack. |
| Signal Respins | 9.20% | 1 in 170 | 15.64x | Main Garden Bloom respin event. |
| Free Spins | 12.70% | 1 in 260 | 33.02x | Five Key Bloom climax. |
| Interaction Reserve | 4.00% | N/A | N/A | Cameo, respin, and Five Key Bloom dependencies. |
| Total | 96.20% | N/A | N/A | Required target total. |

| Feel Target | Value |
|---|---|
| Overall hit-frequency target | 24.0% to 28.0% of spins. |
| Base hit-frequency target | 20.0% to 23.0% of spins. |
| Meaningful-hit target | At least 8.5% of spins return >1.0x or produce visible Bloom/Cameo progress; stake-or-less returns are not celebrated. |
| Collect-object appearance frequency | Garden Bloom Sigil: 1 in 42.5 target; four sigils complete the Bloom meter at 1 in 170. City Stamp cameo trigger remains 1 in 90. |
| Expected meter/board completion cycle | Four Bloom Sigils complete Signal Respins at 1 in 170. City Cameo Modifiers are single-state overlays and do not accumulate as a second board. |
| Feature-entry band | Any major feature: 1 in 95 to 1 in 120; Signal Respins: 1 in 155 to 1 in 185; Free Spins: 1 in 240 to 1 in 285. |
| Dry-spell target | 95th percentile no-hit spell <= 15 spins; 99th percentile no-hit spell <= 24 spins. |
| Feature outcome targets | Signal Respins P95 <= 90x and P99 <= 250x; Free Spins P95 <= 150x and P99 <= 420x. |
| Max-win band | 2,000x to 3,000x. |
| Max exposure | Hard cap at <= 3,000x stake; no jackpot, progressive, must-win, feature-buy, persistent cross-game value, or more than one active modifier. |
| Interaction reserve | 4.00% total: 1.20% cameo/base-feature uplift, 1.00% Signal Respin/Five Key Bloom overlap, 0.80% one-active-modifier conflict and fail-safe conversion, 1.00% cap and tail suppression. |
| Simulation pass/fail headline | Pass only if one-active-modifier math holds, new players can understand the state, and the 99th percentile does not force High volatility. |

