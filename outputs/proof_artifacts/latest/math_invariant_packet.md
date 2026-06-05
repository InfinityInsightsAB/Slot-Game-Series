# Agent 03 Math Invariant Packet

Date: 2026-06-05
Owner: Agent 03, Math and Volatility Modeler
Global RTP target: 96.20% per game.
Global status: DESIGN_TARGET_NOT_CERTIFIED.
Simulation status: NOT_RUN.
Demo/free-play note: no playable demo was tested, and no source is labeled DEMO_TESTED.

## Fresh Source Verification

| URL | Source Tier | Observation Status | Retrieved Date | Invariant Use |
|---|---:|---|---|---|
| https://netent.com/games/starburst/ | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public math benchmark showing 96.08% RTP, 23.00% hit frequency, 800x max payout, 5x3 format, and respin feature together. |
| https://netent.com/games/wild-bazaar | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public math benchmark showing 96.15% RTP, 28.00% hit frequency, 800x max payout, 5x4 format, and multiple wild-spin features together. |
| https://netent.com/games/drive | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public math benchmark showing 96.70% RTP, 29.00% hit frequency, 2,100x max payout, multiplier wilds, free spins, and collect-meter behavior. |
| https://netent.com/games/starburst-galaxy | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public tail-risk benchmark showing 96.00% RTP, 24.00% hit frequency, 17,288x max payout, feature buy-in, and layered features/meters. |
| https://www.relax-gaming.com/products/casino/moneytrain4 | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Tail and feature-stack caution: 20+ features and 150,000x max win are not compatible with this series default volatility. |
| https://www.relax-gaming.com/products/casino/chipspin | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Feature-stack caution: two bonus rounds and 25,000x max win. |
| https://www.relax-gaming.com/products/casino/clustertumble | T1 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Feature-stack and volatility caution: 20,000x potential and highly volatile feature language. |
| https://igaming.lnw.com/portfolio/ | T2 | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Operator-facing metadata includes RTP, max exposure, min/max bet, channel, and volatility fields. |
| https://igaming.lnw.com/systems/ | T2 | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Operator support context for regulated configurations, launch services, and asset library expectations. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Rules, current state, token collection, RTP/likelihood, and prize/max-win information requirements. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Product pacing and presentation constraints that affect hit-frequency, dry-spell, and animation assumptions. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Play-for-free equivalence and demo/boosted-footage labeling guardrail for future testing. |

## Candidate And Reset Rules

| Candidate Or Pivot | Status | Math Proof Status | Invariant Rule |
|---|---|---|---|
| Vaultline incumbent | WORKING_TRACK | INTERNALLY_RECONCILED; NOT AUDIT_PASSED | The five game packets below are arithmetically coherent, but require simulation before approval. |
| PrizeMarks seed | PROPOSED | UNPROVEN | No active math packet. It cannot advance on name appeal alone. |
| name_only rename | possible future delta | NAME_ONLY_REMAP | Allowed only if titles/shared object copy change while RTP rows, layouts, symbol rates, thresholds, feature cycles, reserves, caps, and feature values are unchanged. |
| shared_object_rename | possible future delta | NAME_ONLY_REMAP or RESET_REQUIRED | NAME_ONLY_REMAP only if the object is a label swap. RESET_REQUIRED if thresholds, boards, visual state promises, or prize-language rules change. |
| theme_reskin | possible future delta | RESET_REQUIRED if hit frequency, symbol readability, or state display changes | Art-only reskin can reuse math, but UX/compliance may still block. |
| mechanic_pivot | possible future delta | RESET_REQUIRED | Any new meter, feature path, paid shortcut, persistent state, or feature value requires a new packet. |
| layout_math_pivot | possible future delta | RESET_REQUIRED | Any reel/row/ways/payline/paytable/symbol-weight change resets math proof. |
| finale_stack_change | possible future delta | RESET_REQUIRED | Crown Garden may not add stacked modifiers without new tail, reserve, and comprehension proof. |

## RTP Totals And Proof Status

| Game | Base | Feature 1 | Feature 2 | Free Spins | Interaction Reserve | Total | Math Proof Status |
|---|---:|---:|---:|---:|---:|---:|---|
| Vaultline: Neon Harbor | 69.30% | 5.70% | 8.20% | 11.00% | 2.00% | 96.20% | INTERNALLY_RECONCILED |
| Vaultline: Ember Station | 64.00% | 6.50% | 9.80% | 12.40% | 3.50% | 96.20% | INTERNALLY_RECONCILED |
| Vaultline: Moon Circuit | 71.40% | 4.70% | 6.50% | 10.80% | 2.80% | 96.20% | INTERNALLY_RECONCILED |
| Vaultline: Tide Exchange | 65.50% | 7.10% | 9.10% | 11.00% | 3.50% | 96.20% | INTERNALLY_RECONCILED |
| Vaultline: Crown Garden | 62.50% | 7.80% | 9.20% | 12.70% | 4.00% | 96.20% | INTERNALLY_RECONCILED |

Acceptance: any total other than 96.20% is P1 until fixed. Any status change to certified, approved, market-ready, or regulator-approved is P1/P0 depending on context.

## Average Feature Value Proof

Formula: average value = RTP contribution as decimal * cycle.

| Game | Bucket | RTP | Cycle | Average Value |
|---|---|---:|---:|---:|
| Neon Harbor | Signal Buoy Collects | 5.70% | 80 | 4.56x |
| Neon Harbor | Harbor Hold Respins | 8.20% | 145 | 11.89x |
| Neon Harbor | Free Spins | 11.00% | 220 | 24.20x |
| Ember Station | Spark Ticket Charges | 6.50% | 70 | 4.55x |
| Ember Station | Charged Rail Respins | 9.80% | 155 | 15.19x |
| Ember Station | Free Spins | 12.40% | 240 | 29.76x |
| Moon Circuit | Drift Wild Movement | 4.70% | 60 | 2.82x |
| Moon Circuit | Lap Multiplier Events | 6.50% | 130 | 8.45x |
| Moon Circuit | Free Spins | 10.80% | 260 | 28.08x |
| Tide Exchange | Pearl-Index Key Collects | 7.10% | 75 | 5.33x |
| Tide Exchange | Chamber Respins | 9.10% | 170 | 15.47x |
| Tide Exchange | Free Spins | 11.00% | 245 | 26.95x |
| Crown Garden | City Cameo Modifiers | 7.80% | 90 | 7.02x |
| Crown Garden | Signal Respins | 9.20% | 170 | 15.64x |
| Crown Garden | Free Spins | 12.70% | 260 | 33.02x |

Acceptance: +/- 0.01x rounding tolerance. If feature RTP later includes ordinary line/ways wins, that dependent value must be moved to Interaction Reserve or modeled separately.

## Hit Frequency, Feature Frequency, And Dry-Spell Invariants

| Game | Volatility | Overall Hit-Frequency Target | Base Hit-Frequency Target | Meaningful-Hit Target | Collect Object | Meter/Board Completion | Feature-Entry Band | Dry-Spell Target |
|---|---|---|---|---|---|---|---|---|
| Neon Harbor | Low-Medium | 28.0%-32.0% | 24.0%-28.0% | >=10.5% | Signal Buoy paid collect 1 in 80 | Beacon meter 1 in 400; total Harbor Hold 1 in 145 via direct path | Any major feature 1 in 80-95 | P95 <=11 spins; P99 <=18 spins |
| Ember Station | Medium | 25.0%-29.0% | 20.0%-24.0% | >=9.0% | Spark Ticket 1 in 70 | Station Gauge 1 in 210; total Charged Rail 1 in 155 via direct path | Any major feature 1 in 88-108 | P95 <=14 spins; P99 <=22 spins |
| Moon Circuit | Low-Medium | 28.0%-32.0% | 24.0%-28.0% | >=10.5% | Lap Marker 1 in 65 | Lap event 1 in 130 | Any lap/free-spin feature 1 in 78-96 | P95 <=11 spins; P99 <=18 spins |
| Tide Exchange | Medium | 25.0%-29.0% | 21.0%-25.0% | >=9.0% | Pearl-Index Key 1 in 75 | Chamber lock 1 in 225; total Chamber Respins 1 in 170 via direct path | Any major feature 1 in 92-112 | P95 <=14 spins; P99 <=22 spins |
| Crown Garden | Medium | 24.0%-28.0% | 20.0%-23.0% | >=8.5% | Bloom Sigil 1 in 42.5; City Stamp 1 in 90 | Bloom meter 1 in 170 | Any major feature 1 in 95-120 | P95 <=15 spins; P99 <=24 spins |

Acceptance: base game is dead if actual base hit frequency falls below target or if meaningful-hit rate misses target, even when RTP totals 96.20%.

## Feature Outcome Percentile And Exposure Invariants

| Game | 95th Percentile Feature Outcome Target | 99th Percentile Feature Outcome Target | Max-Win Band | Max Exposure |
|---|---|---|---|---|
| Neon Harbor | Harbor Hold <=45x; Free Spins <=70x | Harbor Hold <=120x; Free Spins <=180x | 800x-1,500x | Hard cap <=1,500x stake |
| Ember Station | Charged Rail <=70x; Free Spins <=100x | Charged Rail <=180x; Free Spins <=260x | 1,500x-2,500x | Hard cap <=2,500x stake |
| Moon Circuit | Lap Event <=35x; Free Spins <=80x | Lap Event <=90x; Free Spins <=190x | 800x-1,500x | Hard cap <=1,500x stake |
| Tide Exchange | Chamber Respins <=80x; Free Spins <=110x | Chamber Respins <=220x; Free Spins <=290x | 1,500x-2,500x | Hard cap <=2,500x stake |
| Crown Garden | Signal Respins <=90x; Free Spins <=150x | Signal Respins <=250x; Free Spins <=420x | 2,000x-3,000x | Hard cap <=3,000x stake |

Acceptance: Crown Garden is the only title allowed to approach a 3,000x cap, and still only as Medium volatility. Anything higher requires unanimous evidence-based approval under the project rules.

## Interaction Reserve Invariants

| Game | Reserve | Must Reconcile To |
|---|---:|---|
| Neon Harbor | 2.00% | Meter/direct-trigger overlap, locked-buoy line uplift, Beacon Multiplier/free-spin uplift, cap rounding. |
| Ember Station | 3.50% | Charged-rail wild uplift, Route Heat/free-spin uplift, slim signal reel overlap, cap rounding. |
| Moon Circuit | 2.80% | Drift Wild/ways continuation, lap multiplier/free-spin uplift, same-spin overlap, cap rounding. |
| Tide Exchange | 3.50% | Chamber-map line uplift, key-threshold/respin overlap, pearl-index/free-spin uplift, cap rounding. |
| Crown Garden | 4.00% | Cameo/base-feature uplift, Signal Respin/Five Key Bloom overlap, one-active-modifier conflict conversion, cap and tail suppression. |

Acceptance: reserve may be reduced if simulation cleanly assigns value to base/features, but it may not become a hidden positive RTP source. Negative reserve, unassigned reserve, or hidden tail value is P1.

## Max-Win Logic

- Max exposure means the highest possible paid result for one stake unit in the concept model, before jurisdictional absolute currency bet limits.
- No game uses jackpot, progressive, must-win, guaranteed, due, ready, feature-buy, bonus-buy, ante-buy, or cross-session persistent value.
- Hard caps are part of volatility design, not only operator metadata. Public examples show that similar RTP and similar hit frequency can coexist with radically different max payouts and feature stacks (S1 and S4), so caps must be verified independently.

## Proof Disposition

The incumbent five-game packet is internally reconciled at concept level. It is not certified, not simulation-passed, not cold-audit-passed, and not consensus-locking. The remaining Agent 03 gate is to run the simulation acceptance criteria in `simulation_acceptance.md` and then submit the results to a cold audit.

