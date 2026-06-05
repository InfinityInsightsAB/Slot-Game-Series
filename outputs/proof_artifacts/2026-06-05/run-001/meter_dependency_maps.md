# Agent 03 Meter Dependency Maps

Date: 2026-06-05
Owner: Agent 03, Math and Volatility Modeler
Global RTP target: 96.20% per game.
Global status: DESIGN_TARGET_NOT_CERTIFIED.
Demo/free-play note: no playable demo was tested, and no source is labeled DEMO_TESTED.

## Source Basis

| URL | Observation Status | Retrieved Date | Dependency Use |
|---|---|---|---|
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Requires collect-token rules, current state, RTP/likelihood, and max-win/prize clarity. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Requires responsible product pacing and presentation, so meter frequency and dry-spell tests are math inputs. |
| https://netent.com/games/drive | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public example of a carry-forward collect meter in free spins, supporting explicit carry-over/reset rules. |
| https://netent.com/games/starburst-galaxy | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Public example of layered meters/features and high max-payout risk, supporting one-meter and cap discipline. |
| https://igaming.lnw.com/portfolio/ | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Operator-facing portfolio exposes max exposure and volatility fields that must be derivable from the dependency map. |

## Acceptance Criteria

- Every collect or state symbol has a visible state variable, expected frequency, reset/carry-over rule, feature-entry route, and interaction-reserve bucket.
- Any listed feature cycle that is faster than the meter-only completion cycle must identify a separate direct trigger path.
- Interaction Reserve is not a standalone event. It must be mapped to dependent value that cannot be cleanly separated from line/ways wins, feature modifiers, free-spin uplift, cap suppression, or same-spin overlap.
- No game may use more than one permanent meter unless Agent 03 supplies new math and Agent 06 approves rules clarity. These maps keep one permanent meter per game.
- Current state must be displayable in help/rules or HUD text before any regulated-market build is claimed.

## Cross-Series Shared Object

Shared identity grammar: Signal Key lands or collects -> city stamp pulses -> one local state advances.

Math guardrail: the Signal Key pulse is an identity event, not an extra RTP bucket. It must point to one of the mapped buckets below or remain a visual-only event with zero value.

## Game 1: Vaultline: Neon Harbor

Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| Node | Target |
|---|---|
| Permanent state variable | Harbor Beacon steps B = 0..5. |
| Collect object | Signal Buoy paid collect. |
| Collect frequency | 1 in 80 paid collect. |
| Progress per collect | 1 step. |
| Meter-only completion | 5 steps * 80 spins = 1 in 400. |
| Direct feature path | Direct Signal Key hold path targets about 1 in 228. |
| Combined Harbor Hold entry | 1/400 + 1/228 = about 1/145. |
| Reset/carry-over | B resets to 0 after meter-awarded Harbor Hold. Direct Signal Key hold does not change B unless the same spin also lands a buoy. No cross-session carry-over. |
| Free Spins route | Signal Key scatters target 1 in 220. Free Spins have separate Beacon Multiplier state x1 to x5 and reset when feature ends. |
| Display requirement | HUD must show B/5 and must not display direct hold path as ready, due, or nearly won. |

Interaction Reserve map, total 2.00%:

| Reserve Bucket | RTP | Dependency |
|---|---:|---|
| Meter/direct-trigger overlap | 0.60% | Same spin can contain Signal Buoy progress and direct Harbor Hold trigger. |
| Locked-buoy line/ways uplift | 0.50% | Locked buoy prizes can interact with ordinary ways wins during respins. |
| Beacon Multiplier/free-spin uplift | 0.70% | Free Spins multiplier changes ways-win distribution. |
| Cap and rounding suppression | 0.20% | Tail trimming and paytable rounding needed to preserve Low-Medium cap. |

Invariant: if Harbor Hold is required to come only from five one-step Signal Buoys, the cycle must change to about 1 in 400, or the Signal Buoy frequency must change to about 1 in 29, or progress must become variable. Current packet preserves the documented 1 in 80 collect and 1 in 145 Harbor Hold by adding the explicit direct path.

## Game 2: Vaultline: Ember Station

Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| Node | Target |
|---|---|
| Permanent state variable | Station Gauge steps G = 0..3. |
| Collect object | Spark Ticket paid charge. |
| Collect frequency | 1 in 70 paid charge. |
| Progress per collect | 1 step. |
| Meter-only completion | 3 steps * 70 spins = 1 in 210. |
| Direct feature path | Direct charged-rail entry targets about 1 in 591. |
| Combined Charged Rail Respins entry | 1/210 + 1/591 = about 1/155. |
| Reset/carry-over | G resets to 0 after meter-awarded Charged Rail Respins. No cross-session carry-over. Extra same-spin charged-rail value remains in the Spark Ticket bucket. |
| Free Spins route | Route Heat Free Spins target 1 in 240 and reset Route Heat at feature end. |
| Display requirement | Slim signal reel is a transient feature input tied to G, not a second permanent meter. HUD shows G/3 only. |

Interaction Reserve map, total 3.50%:

| Reserve Bucket | RTP | Dependency |
|---|---:|---|
| Charged-rail wild uplift | 1.20% | Charged rails alter ordinary line/ways wins. |
| Route Heat/free-spin uplift | 1.10% | Route Heat changes wild upgrade rates inside Free Spins. |
| Slim signal reel/gauge overlap | 0.70% | Signal reel can deliver charge value and feature-route value on the same spin. |
| Cap and rounding suppression | 0.50% | Tail trimming and paytable rounding needed to preserve Medium cap. |

Invariant: if the slim signal reel gains a persistent counter, Ember becomes a two-meter game and the packet is RESET_REQUIRED.

## Game 3: Vaultline: Moon Circuit

Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| Node | Target |
|---|---|
| Permanent state variable | Circuit Lap markers L = 0..2. |
| Collect object | Lap Marker. |
| Collect frequency | 1 in 65 marker appearance. |
| Progress per collect | 1 marker. |
| Meter-only completion | 2 markers * 65 spins = 1 in 130. |
| Direct feature path | None required for Lap Multiplier Event. Free Spins are separate. |
| Combined lap/free-spin feature entry | 1/130 + 1/260 = about 1/86.7. |
| Reset/carry-over | L resets to 0 after Lap Multiplier Event. Free Spins start a feature-local lap multiplier and reset at feature end. |
| Drift Wild state | Drift Wild Movement targets 1 in 60 and moves one position after qualifying wins. It is not a collect meter. |
| Display requirement | HUD shows L/2 as a compact progress rail; no racing dashboard, no second meter. |

Interaction Reserve map, total 2.80%:

| Reserve Bucket | RTP | Dependency |
|---|---:|---|
| Drift Wild/ways continuation | 1.00% | Moving wilds alter ways-win continuation value. |
| Lap multiplier/free-spin uplift | 0.80% | Lap state changes feature and free-spin values. |
| Same-spin movement plus lap overlap | 0.40% | Drift Wild and Lap Marker can occur in the same paid spin. |
| Cap and rounding suppression | 0.60% | Tail trimming and paytable rounding needed to preserve Low-Medium cap. |

Invariant: Drift Wild movement must stay a frequent state change with limited value. If movement stores persistent advantage outside the visible spin/feature, the packet is RESET_REQUIRED.

## Game 4: Vaultline: Tide Exchange

Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| Node | Target |
|---|---|
| Permanent state variable | Chamber Lock keys K = 0..3. |
| Collect object | Pearl-Index Key paid collect. |
| Collect frequency | 1 in 75 paid collect. |
| Progress per collect | 1 key. |
| Meter-only completion | 3 keys * 75 spins = 1 in 225. |
| Direct feature path | Direct pressure-door entry targets about 1 in 696. |
| Combined Chamber Respins entry | 1/225 + 1/696 = about 1/170. |
| Reset/carry-over | K resets to 0 after meter-awarded Chamber Respins. No cross-session carry-over. |
| Free Spins route | Chamber-map Free Spins target 1 in 245 and reset chamber-map modifiers at feature end. |
| Display requirement | HUD shows K/3 and chamber state only. It must avoid due, ready, profit, guaranteed, income, investment, or financial-solution framing. |

Interaction Reserve map, total 3.50%:

| Reserve Bucket | RTP | Dependency |
|---|---:|---|
| Chamber-map line uplift | 1.20% | Wild and multiplier positions alter ordinary ways wins. |
| Key-threshold/respin overlap | 0.90% | Pearl-Index Key progress can coincide with Chamber Respins entry. |
| Pearl-index/free-spin map uplift | 0.80% | Key reveals can alter free-spin setup distribution. |
| Cap and rounding suppression | 0.60% | Tail trimming and paytable rounding needed to preserve Medium cap. |

Invariant: Tide must remain a collection and chamber math model. If copy or UI implies market skill, profit, due results, or investment return, Agent 03 treats the state display as misleading and Agent 06 must re-audit.

## Game 5: Vaultline: Crown Garden

Math proof status: INTERNALLY_RECONCILED, simulation NOT_RUN, audit NOT_PASSED.

| Node | Target |
|---|---|
| Permanent state variable | Garden Bloom steps H = 0..4. |
| Collect object | Garden Bloom Sigil. |
| Collect frequency | 1 in 42.5 target, to be represented by exact symbol weights in simulation. |
| Progress per collect | 1 step. |
| Meter-only completion | 4 steps * 42.5 spins = 1 in 170. |
| Direct feature path | None required for Signal Respins. Free Spins are separate. |
| Combined Signal Respin/free-spin feature entry | 1/170 + 1/260 = about 1/102.8. |
| Reset/carry-over | H resets to 0 after Signal Respins. No cross-session carry-over. |
| City Stamp cameo state | One active City Stamp modifier at a time, target 1 in 90. It is a single-spin or feature-local overlay, not a stored board. |
| Fail-safe | If a new City Stamp lands while a modifier is active, it converts to the lowest-value allowed same-bucket award or cosmetic pulse. It never stacks. |
| Display requirement | HUD shows H/4 plus one active modifier slot with one help sentence. No prior-game knowledge is required. |

Interaction Reserve map, total 4.00%:

| Reserve Bucket | RTP | Dependency |
|---|---:|---|
| Cameo/base-feature uplift | 1.20% | Cameo modifiers alter base and feature values. |
| Signal Respin/Five Key Bloom overlap | 1.00% | Respin state can influence Five Key Bloom setup value. |
| One-active-modifier conflict and fail-safe | 0.80% | New cameo triggers during active modifier states must convert without stacking. |
| Cap and tail suppression | 1.00% | Crown has the largest tail risk and needs explicit suppression to keep Medium volatility. |

Invariant: if more than one City Stamp modifier can be active at once, if modifier value is persistent across sessions, or if a modifier needs more than one help sentence, Crown Garden becomes RESET_REQUIRED.

## Candidate Dependency Note: PrizeMarks Seed

PrizeMarks is PROPOSED only and has no active dependency map. A future PrizeMarks math packet may receive NAME_ONLY_REMAP only if these exact variables, frequencies, thresholds, reset rules, interaction reserves, feature cycles, percentile targets, and max exposure limits are preserved. If PrizeMark introduces a Mark Board with different thresholds, persistent marks, different feature values, prize-language mechanics, or a new finale stack, the correct status is RESET_REQUIRED.

