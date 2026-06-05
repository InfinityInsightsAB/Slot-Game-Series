# Math And Volatility Benchmark Notes

## Standing Target

- RTP target per game: 96.20%.
- Status: `DESIGN_TARGET_NOT_CERTIFIED`.
- Default volatility: Low, Low-Medium, or Medium.
- One Medium-High or High game is allowed only after unanimous evidence-based approval from all six agents.

## RTP Breakdown Rule

Every game must include a table with rows for base line/ways wins, feature contributions, free spins, and interaction reserves where needed.

`Value = RTP contribution as decimal * cycle`

Example: `12.00%` RTP at a `1 in 200` cycle implies an average value of `24.0x`.

## Seed Portfolio Shape

| Game | Intended Feel | Base RTP Weight | Feature Weight | Risk To Watch |
|---|---|---:|---:|---|
| Vaultline: Neon Harbor | Low-Medium, frequent base texture | High | Moderate | Too safe or flat. |
| Vaultline: Ember Station | Medium, clearer feature build | Medium | Medium | Too close to forge/volcano cliches. |
| Vaultline: Moon Circuit | Low-Medium, frequent movement | High | Moderate | Racing theme must avoid youth toy cues. |
| Vaultline: Tide Exchange | Medium, key/chamber anticipation | Medium | Medium | Underwater treasure can become generic. |
| Vaultline: Crown Garden | Medium finale with controlled cameos | Medium | Medium | Finale can become feature bloat. |

## Evidence Requirements

Agents must verify published math examples from T1/T2 provider sources where possible. If sources conflict, preserve `raw_value`, `source_document`, `retrieved_date`, and `conflict_notes`.

## Round 1 Math Findings - 2026-06-03

All five game tables still target `96.20%` RTP and remain `DESIGN_TARGET_NOT_CERTIFIED`. Round 1 found that RTP allocation alone cannot defend volatility feel. Official pages checked on 2026-06-03 show similar RTP ranges can pair with very different hit frequencies and max payouts: NetEnt lists Starburst at 96.08% RTP with 23.00% hit frequency and 800x max payout, while Starburst Galaxy is near 96% RTP with a much higher published max payout. Sources: https://netent.com/games/starburst/ and https://netent.com/games/starburst-galaxy. Observation status: `OFFICIAL_PAGE_RESEARCHED`.

## Revised Concept RTP Allocations

Interaction reserves are concept-only dependency buckets, not standalone events. They must be split or justified by simulation before certification work.

| Game | Base RTP | Feature Rows | Interaction Reserve | Total | Status |
|---|---:|---:|---:|---:|---|
| Neon Harbor | 69.30% | 24.90% | 2.00% | 96.20% | DESIGN_TARGET_NOT_CERTIFIED |
| Ember Station | 64.00% | 28.70% | 3.50% | 96.20% | DESIGN_TARGET_NOT_CERTIFIED |
| Moon Circuit | 71.40% | 22.00% | 2.80% | 96.20% | DESIGN_TARGET_NOT_CERTIFIED |
| Tide Exchange | 65.50% | 27.20% | 3.50% | 96.20% | DESIGN_TARGET_NOT_CERTIFIED |
| Crown Garden | 62.50% | 29.70% | 4.00% | 96.20% | DESIGN_TARGET_NOT_CERTIFIED |

## Required Proof Fields Before Round 2 Approval

| Field | Why It Is Required | Source |
|---|---|---|
| Overall hit-frequency target | RTP does not describe win spacing or session feel. | https://netent.com/games/starburst/ |
| Base hit-frequency target | High base RTP can still hide long dry runs if outcome distribution is poor. | https://www.playngo.com/posts/igaming-next-valletta-operator-retention |
| Feature-entry frequency band | Agents need to test whether Low-Medium/Medium feel matches the written cycle. | https://netent.com/games/wild-bazaar |
| Max-win band and max exposure | Similar RTP can imply very different volatility when top prize changes. | https://netent.com/games/starburst-galaxy |
| Meter threshold and carry-over/reset rule | Collect meters must be explainable and display current state. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning |
| Interaction reserve split | Wilds, multipliers, and modifiers can overlap with line/ways and free-spin value. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning |

## Concept Max-Win Bands

| Game | Intended Volatility | Concept Max-Win Band | Reason To Test |
|---|---|---:|---|
| Neon Harbor | Low-Medium | 800x-1,500x | Opener should remain accessible and not tail-heavy. |
| Ember Station | Medium | 1,500x-2,500x | Feature weight is higher but should not become high volatility. |
| Moon Circuit | Low-Medium | 800x-1,500x | Highest revised base texture should support frequent movement. |
| Tide Exchange | Medium | 1,500x-2,500x | Chamber map needs anticipation without high-volatility tail. |
| Crown Garden | Medium | 2,000x-3,000x | Finale can be largest but must avoid stacked modifier blowout. |

## Round 1 Recheck Math Findings - 2026-06-04

All five RTP tables still total `96.20%` and remain `DESIGN_TARGET_NOT_CERTIFIED`. The arithmetic for listed feature values still follows `average value = RTP contribution as decimal * cycle`. Approval remains blocked because RTP totals do not prove volatility feel, current-state clarity, or tail risk.

| New Finding | Evidence Source | Observation Status | Required Change |
|---|---|---|---|
| Similar RTP can support very different hit frequencies, max payouts, and feature tails. | https://netent.com/games/starburst/; https://netent.com/games/starburst-galaxy; https://netent.com/games/wild-bazaar; https://netent.com/games/drive | OFFICIAL_PAGE_RESEARCHED | Add an identity math card per game. |
| Collect/progress events must be counted separately from RTP and feature cycle. | https://netent.com/games/starburst/; https://netent.com/games/wild-bazaar; https://netent.com/games/drive | OFFICIAL_PAGE_RESEARCHED | Add progress events per 50 spins, meaningful hits per 50 spins, teaser frequency, and dry-spell cap. |
| Token collection and current feature state must be explainable. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | REGULATOR_SOURCE_RESEARCHED | Add trigger symbol, hit rate, steps required, average progress, reset/carry-over, expected completion cycle, and average completion value for every meter. |
| Interaction reserves can hide dependent EV until mapped. | https://netent.com/games/starburst-galaxy | OFFICIAL_PAGE_RESEARCHED | Add dependency maps showing direct prize EV, incremental line/ways uplift, free-spin uplift, reserve amount, max exposure, and simulation pass/fail rule. |
| Crown Garden is the highest tail-risk concept in the set. | https://netent.com/games/starburst-galaxy; https://www.relax-gaming.com/products/casino/moneytrain4 | OFFICIAL_PAGE_RESEARCHED | Require 95th/99th percentile feature values, max exposure, fail-safes, and 2,000x-3,000x max cap unless all agents approve otherwise. |

## Round 1 Run-002 Math Findings - 2026-06-04

All six run-002 Round 1 agents kept every game at RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`. Agent 03 validated that each table still totals `96.20%` and that listed feature values follow `average value = RTP contribution as decimal * cycle`. Approval remains blocked by proof fields, not by RTP arithmetic.

| New Finding | Evidence Source | Observation Status | Required Change |
|---|---|---|---|
| Operator-facing math packages should include max exposure, volatility label, channel/HUD assumptions, and launch-asset fields, not only internal RTP rows. | https://igaming.lnw.com/portfolio/; https://igaming.lnw.com/systems/ | PARTNER_PAGE_RESEARCHED | Add max exposure, volatility label, desktop/mobile channel, HUD assumption, and launch-asset references to each identity math card. |
| Progress cadence still needs independent proof because a 1-in-60 to 1-in-90 visible progress event yields only about 0.56 to 0.83 events per 50 spins if it is the only progress cue. | https://www.playngo.com/posts/igaming-next-valletta-operator-retention; https://www.gamblingcommission.gov.uk/news/article/games-warning-for-online-operators | OFFICIAL_PAGE_RESEARCHED / REGULATOR_SOURCE_RESEARCHED | Add progress events per 50 spins, meaningful-hit frequency, not-a-win treatment, dry-spell cap, and base-game micro-event budget to every pacing matrix. |
| Crown Garden should keep the 2,000x-3,000x concept max band unless all six agents approve a higher-tail exception with evidence. | https://netent.com/games/starburst-galaxy; https://www.relax-gaming.com/products/casino/moneytrain4; https://www.relax-gaming.com/products/casino/chipspin | OFFICIAL_PAGE_RESEARCHED | Add 95th/99th percentile feature outcomes, max exposure, one-active-modifier proof, and feature-stack fail-safes before any Medium-volatility approval. |
| Demo/free-play/social variants need RTP/RNG/prize-distribution equivalence or clear boosted/edited demo labeling. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games; https://www.mga.org.mt/licensee-hub/compliance/player-protection/ | REGULATOR_SOURCE_RESEARCHED | Add a deployment math row for regulated real-money, internal demo, public demo/free-play, social casino, video promo, and app-store listing. |

## Round 1 Run-001 Math Findings - 2026-06-05

All six 2026-06-05 Round 1 agents kept every game at RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`. Agent 03 revalidated that each listed RTP allocation totals `96.20%` and that the listed average values still follow `average value = RTP contribution as decimal * cycle`. Approval remains blocked by proof fields, not RTP arithmetic.

| New Finding | Evidence Source | Observation Status | Required Change |
|---|---|---|---|
| Legal cycle cadence and product-presentation constraints are math inputs because slow or sparse progress cannot be repaired with speed-up controls or false-win celebration. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design; https://www.spelinspektionen.se/globalassets/dokument/engelska/guidelines-for-sifs-2022_3-and-for-chapters-1-and-4-of-lifs-2018_4-maj-2025.pdf | REGULATOR_SOURCE_RESEARCHED / OFFICIAL_PDF_SHEET_RESEARCHED | Test progress events per 50 spins, meaningful hits, dry-spell targets, and feature animation time at compliant cadence. |
| Neon Harbor still has the clearest cycle contradiction: five one-step Signal Buoys at 1 in 80 imply about 1 in 400 expected completion under a simple model, not a 1 in 145 Harbor Hold Respins cycle. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | REGULATOR_SOURCE_RESEARCHED | Define direct trigger, multi-step progress, paid micro-event, carry-over meter, or separate trigger paths before help-screen or demo work. |
| Crown Garden remains the largest tail and interaction risk; a Medium label cannot be approved from RTP totals while it has the lowest base share, largest reserve, and five possible city callbacks. | https://netent.com/games/starburst-galaxy; https://www.relax-gaming.com/products/casino/moneytrain4; https://www.relax-gaming.com/products/casino/clustertumble | OFFICIAL_PAGE_RESEARCHED | Keep 2,000x-3,000x concept cap unless all agents later approve otherwise; add 95th/99th percentile outcomes, max exposure, one-active-modifier proof, and fail-safes. |
| Demo/free-play math needs channel-specific treatment because public demos, edited video, social casino, and app listings can imply odds or prize availability before the rules screen is seen. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games; https://www.mga.org.mt/licensee-hub/compliance/player-protection/; https://www.playngo.com/social-casino | REGULATOR_SOURCE_RESEARCHED / OFFICIAL_PAGE_RESEARCHED | Add RTP/prize-distribution parity, boosted-demo labeling, max-win disclosure, and forbidden-claim fields to the deployment math row. |

## Required Identity Math Card Fields

| Field | Why It Matters |
|---|---|
| Overall hit frequency | Shows felt win spacing beyond RTP. |
| Base hit frequency | Prevents a high-base-RTP table from masking dry base play. |
| Meaningful-hit target | Separates stake-or-less returns and visual-only teases from real session texture. |
| Progress events per 50 spins | Tests whether collect/meter loops are visible enough for Low/Low-Medium positioning. |
| Feature-entry band | Keeps feature anticipation aligned with intended volatility. |
| Meter completion cycle | Prevents contradictions such as five 1-in-80 steps implying a 1-in-400 completion while a related respin is listed at 1 in 145. |
| Dry-spell target | Makes approachable volatility testable. |
| 95th and 99th percentile feature outcomes | Tests feature tail and interaction reserve risk. |
| Max-win cap and max exposure | Keeps Low-Medium/Medium targets from drifting into high-volatility positioning. |
| Dependency map | Separates direct feature EV from line/ways uplift, free-spin uplift, and reserve value. |
