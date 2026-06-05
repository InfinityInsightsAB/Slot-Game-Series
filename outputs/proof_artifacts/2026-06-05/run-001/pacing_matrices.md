# Agent 04 Artifact: Pacing Matrices

Date: 2026-06-05

Owner: Agent 04 - Feature and Mobile UX

Scope: incumbent working track `Vaultline: The Five Signal Cities`; `PrizeMarks` remains a `PROPOSED` seed candidate only. No playable demo was tested. All pacing figures below are design and simulation acceptance targets, not certified game math. Every game remains RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`.

## Fresh Source Log

| Source URL | Observation Status | Retrieved Date | Pacing Use |
|---|---|---:|---|
| https://netent.com/games/starburst/ | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Low-complexity benchmark showing public RTP, hit frequency, max payout, and one readable wild/respin behavior. |
| https://netent.com/games/starburst-galaxy | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Sequel/feature-load benchmark showing similar RTP can pair with much larger max payout and more feature options. |
| https://netent.com/games/drive | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Official hit-frequency and max-payout benchmark for an adult racing-themed slot. |
| https://www.relax-gaming.com/products/casino/moneytrain4 | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Feature-density caution benchmark for finale scope and feature bloat. |
| https://www.relax-gaming.com/products/casino/chipspin | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Multi-feature caution benchmark. |
| https://www.relax-gaming.com/products/casino/clustertumble | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Sequel and high-tail feature caution benchmark. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Slot cycle, speed-up control, and false-win treatment constraints. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Rules, likelihood, and collect/current-state display constraints. |
| https://www.playngo.com/games/track-n%27-gold | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Rail/vault/feature-density overlap check for Ember Station. |
| https://www.playngo.com/games/manta-mayhem | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Underwater animal/fishing/clam overlap check for Tide Exchange. |
| https://www.relax-gaming.com/products/casino/sailsoffortune | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Pirate/map/treasure overlap check for Tide Exchange. |

## Definitions

- `Base hit frequency target`: concept target for any paid base result, pending Agent 03 simulation.
- `Meaningful hit`: result above 1x stake, feature entry, or paid collect that changes the player-facing state. Stake returns and sub-stake returns do not count.
- `Hard progress event`: permanent meter or board state advances.
- `Teaser`: truthful anticipation animation or symbol framing that does not imply the next result is due, guaranteed, ready, or improved.
- `Dry-spell target`: maximum concept test band without a meaningful hit, hard progress, or explicit neutral state reminder. It is not a player-facing promise.
- `Animation budget`: maximum non-feature collect sequence from symbol stop to idle-readiness. Feature intros may use a separate transition budget but must not introduce speed-up controls.

## Whole-Series Candidate-Neutral Review

| Dimension | Vaultline Working Track | PrizeMarks Seed Candidate | Agent 04 Action |
|---|---|---|---|
| Market appeal | Five city worlds can be readable if title cards and HUDs show the city verb plus one state change within one glance. | Potentially shorter lobby names, but `Prize` wording can overpromise and does not solve mobile proof by itself. | Do not promote a name for catchiness unless HUD, title-card, and adult-code tests improve. |
| Originality | `Signal Key -> city stamp -> one state advances` is viable only if repeated on reels, not only in lore. | `PrizeMark -> Mark Board` is generic until visual behavior is proven and cleared. | Preserve one shared behavior; reject extra boards or lore-only identity. |
| Math/RTP | Current rows total 96.20% in the human document but hit frequency, dry-spell, percentile, max exposure, and dependency proof remain missing. | Must keep 96.20% and cannot reuse math proof if the shared object changes behavior. | Require Agent 03 simulation before approving Low-Medium or Medium feel. |
| Volatility | Neon and Moon fit Low-Medium shape if base texture is high; Ember, Tide, and Crown need tighter dry-spell proof. | Unknown until remapped to exact cycles and values. | Block hidden Medium-High feel caused by sparse progress or rare feature-only texture. |
| UX | One permanent meter is feasible for all five if Crown limits active cameos and Ember keeps signal reel transient. | No separate Mark Board unless it replaces the city meter. | Keep shared meter slot; no side meters. |
| Theme/art/story | Current city worlds are distinct, but Moon/Tide/Crown need adult-coded public assets. | Prize-centric copy may pull the series toward generic reward language. | UX copy must explain state without childlike or prize-guarantee language. |
| Compliance | Requires visible rules/help/current state, no speed-up controls, no false-win celebration, and public asset review. | Prize wording adds misleading-claim and adult-code review load. | Preserve compliance reserves in every portrait HUD. |
| Deployment | Needs separate regulated, demo/free-play, social, video, app-store, and lobby treatments. | Same matrix required before any public use. | Treat previews and metadata as UX surfaces. |
| Production risk | Crown and Ember are the highest UI risk because they can become multi-system games. | Seed candidate resets copy, title, adult-code, and deployment checks. | Do not add features to rescue a name. |

## Pacing Matrix

| Game | Intended Volatility | RTP Rows In Current Design | Base Hit Frequency Target | Hard Progress From Current Cycle | UX Progress/Teaser Target Per 50 Spins | Meaningful Hits Per 50 Spins | Teaser Frequency Per 50 Spins | Dry-Spell Target | Animation Budget Per Collect Event |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Vaultline: Neon Harbor | Low-Medium | Base 69.30%, Buoy 5.70%, Hold Respins 8.20%, Free Spins 11.00%, Reserve 2.00% | 25%-28% | Buoy 1/80 = 0.63 hard progress per 50 | 0.6+ hard progress plus 5-7 truthful beacon/prism teasers | 7-9 | 5-7 | <=18 spins | <=900 ms |
| Vaultline: Ember Station | Medium | Base 64.00%, Ticket 6.50%, Rail Respins 9.80%, Free Spins 12.40%, Reserve 3.50% | 23%-26% | Ticket 1/70 = 0.71 hard progress per 50 | 0.7+ hard progress plus 4-6 rail-charge teasers | 5-7 | 4-6 | <=22 spins | <=1000 ms |
| Vaultline: Moon Circuit | Low-Medium | Base 71.40%, Drift 4.70%, Lap 6.50%, Free Spins 10.80%, Reserve 2.80% | 27%-30% | Drift 1/60 = 0.83 visible movement per 50; Lap 1/130 = 0.38 meter progress per 50 | 0.8+ movement/progress plus 6-8 route teasers | 8-10 | 6-8 | <=16 spins | <=800 ms |
| Vaultline: Tide Exchange | Medium | Base 65.50%, Key 7.10%, Chamber Respins 9.10%, Free Spins 11.00%, Reserve 3.50% | 23%-26% | Key 1/75 = 0.67 hard progress per 50 | 0.7+ hard progress plus 4-6 pressure-door teasers | 5-7 | 4-6 | <=22 spins | <=1050 ms |
| Vaultline: Crown Garden | Medium | Base 62.50%, Cameo 7.80%, Respins 9.20%, Free Spins 12.70%, Reserve 4.00% | 22%-25% | Cameo 1/90 = 0.56 modifier events per 50 | 0.6+ hard progress plus 4-5 bloom/stamp teasers | 5-6 | 4-5 | <=24 spins | <=1200 ms |

## Feature Entry And Anticipation Bands

| Game | Feature Entry Band To Prove | Anticipation Must Show | Anticipation Must Not Show |
|---|---|---|---|
| Neon Harbor | Hold Respins 1/145 and Free Spins 1/260 require reconciliation with Beacon completion. | Beacon step, current count, and whether Hold was direct-triggered or meter-triggered. | `Ready`, `due`, `almost guaranteed`, or fake near-win buoy hold. |
| Ember Station | Charged Rail Respins 1/155 and Free Spins 1/240. | Ticket collected, Station Gauge count, and one rail state change. | A second persistent route meter or pressure copy to keep charging. |
| Moon Circuit | Lap Multiplier 1/130 and Free Spins 1/260. | Drift Wild movement, lap marker count, and current lane. | Toy-racing prompts, youth slang, or race pressure messaging. |
| Tide Exchange | Chamber Respins 1/170 and Free Spins 1/245. | Pearl-index key collected, pressure door opened, and chamber state. | Profit/yield/investment language or treasure-map/pirate framing. |
| Crown Garden | Signal Respins 1/170, Free Spins 1/260, Cameo Modifiers 1/90. | One active City Stamp, Bloom count, and one modifier sentence. | Two active modifiers, hidden carry-over, or prior-game knowledge requirement. |

## What-Just-Happened Copy Matrix

| Game | Collect Copy | No-Collect Copy | Stake-Or-Less Result Copy | Feature Entry Copy |
|---|---|---|---|---|
| Neon Harbor | `Buoy collected: Beacon +1.` | `No buoy: Beacon unchanged.` | `Stake returned.` | `Beacon complete: Hold Respins start.` |
| Ember Station | `Spark Ticket collected: Gauge +1.` | `No ticket: Gauge unchanged.` | `Stake returned.` | `Rails charged: Respins start.` |
| Moon Circuit | `Marker collected: Lap +1.` | `No marker: Lap unchanged.` | `Stake returned.` | `Lap complete: Free Spins route opens.` |
| Tide Exchange | `Pearl-index key: Door +1.` | `No key: Doors unchanged.` | `Stake returned.` | `Chamber open: Respins start.` |
| Crown Garden | `Stamp collected: Bloom +1.` | `No stamp: Bloom unchanged.` | `Stake returned.` | `Bloom complete: Signal Respins start.` |

## Pass/Fail Conditions

- PASS if simulation can hit the base hit frequency, meaningful-hit, progress, teaser, and dry-spell bands without adding a second permanent meter, speed-up controls, feature buy, false-win celebration, or hidden state.
- PASS if the player-facing text never needs more than one state line plus one what-just-happened line at 360x640.
- FAIL if any game uses sparse collect cadence as the only base-game texture and has no truthful teaser or meaningful-hit support.
- FAIL if Crown requires more than one active modifier, more than one modifier sentence, or a second board.
- FAIL if Tide uses investment/income language or if Moon uses childlike racing presentation.
- FAIL if PrizeMarks changes state behavior while claiming `NAME_ONLY_REMAP`.
