# Operator Metadata

Owner: Agent 01 - Market and Player Demand  
Date: 2026-06-05  
Scope: market/operator-facing metadata proof for incumbent `Vaultline`, seed `PrizeMarks`, and future challengers. No registered challengers were present beyond the incumbent and seed.

Research status: fresh source verification completed on 2026-06-05. No `DEMO_TESTED` claim is made. No real-money gambling research, account creation, deposits, bonuses, affiliate links, promo codes, VPN/offshore access, crypto casino research, or gambling instructions were used.

Math status for all candidates: RTP target `96.20%`; `DESIGN_TARGET_NOT_CERTIFIED`.

## Source Log

| Source URL | Observation Status | Use In This Artifact |
|---|---|---|
| https://igaming.lnw.com/portfolio/ | PARTNER_PAGE_RESEARCHED | Operator-facing portfolio fields: game name, game ID, channel, release date, type, model, studio, RTP, max exposure, min/max bet, volatility. |
| https://igaming.lnw.com/systems/ | PARTNER_PAGE_RESEARCHED | Operator systems proof: configurable lobbies, mobile framework, regulatory readiness, KYC/geolocation/exclusion integrations, launch support, marketing support, and asset library. |
| https://www.playngo.com/games/primal-rampage | OFFICIAL_PAGE_RESEARCHED | Current launch-page proof: release date, game type, desktop/mobile screenshots, symbol assets, feature summary, and free-play entry. |
| https://www.playngo.com/games/track-n%27-gold | OFFICIAL_PAGE_RESEARCHED | Current launch-page proof and Ember overlap source. |
| https://www.hacksawgaming.com/games/slots | OFFICIAL_PAGE_RESEARCHED | Mobile/vertical-screen presentation benchmark; page states slot design is based on vertical screens and works across device classes. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | REGULATOR_SOURCE_RESEARCHED | Rules, current state, RTP/likelihood, maximum win, and collected-token clarity. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | REGULATOR_SOURCE_RESEARCHED | Play-for-free equivalence, promotional footage labeling, and boosted demo labeling gate. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | REGULATOR_SOURCE_RESEARCHED | Responsible-product envelope for no chase prompts, no simultaneous play, and slot-specific design constraints. |
| https://support.google.com/googleplay/android-developer/answer/9877032?hl=en | PARTNER_PAGE_RESEARCHED | Platform gate for licensed/geo-restricted gambling apps, adult rating, underage prevention, responsible-gambling display, and no unlicensed real-money CTAs. |
| https://developer.apple.com/app-store/review/guidelines/ | PARTNER_PAGE_RESEARCHED | App Store gate for real-money gaming licensing, geo-restriction, free listing, and legal review. |
| https://www.playngo.com/social-casino | OFFICIAL_PAGE_RESEARCHED | Social/free-play wording benchmark: entertainment-only, no real money, no cash prizes, no crypto, no sweep, no coins/stakes framing. |

## Acceptance Criteria

| Gate | Acceptance Criterion |
|---|---|
| Metadata completeness | Each candidate title must have operator fields for game name, candidate ID, channel, type, model, studio/provider placeholder, RTP target, math status, max exposure, volatility, min/max bet concept, layout, payout mechanic, feature summary, free-spins summary, interaction reserve, responsible-gaming/session reserve, and asset pack. |
| No certification claim | Use `RTP target 96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`; do not write certified, approved, market-ready, regulator-approved, or operator-approved. |
| Deployment separation | Metadata must separate regulated real-money, internal demo, public demo/free-play, social casino, video promo, app-store listing, and operator lobby. |
| Adult-code review | Names, descriptions, title cards, thumbnails, screenshots, social/free-play copy, short-video frames, and app-store metadata remain blocked until adult-code signoff. |
| Rules clarity | Any collect, meter, respin, free-spin modifier, or finale state must expose current-state language and a one-click/help-rules entry before operator readiness is claimed. |
| Prize/jackpot hygiene | No `prize`, `grand`, `jackpot`, `must-win`, `guaranteed`, `due`, `ready`, `cashout`, `profit`, `income`, `investment`, or financial-solution wording unless Agent 06 and rules model approve it. |

## Required Operator Fields

| Field | Required Value Or Rule |
|---|---|
| Candidate ID | Match `outputs/candidate_register.md`. |
| Game Name | Public title under test; no title is locked by this artifact. |
| Umbrella / Series | Incumbent or seed family name. |
| Channel | Desktop, mobile, or both; mobile portrait proof required before market approval. |
| Release Date | `TBD - concept only`. |
| Type | Video Slot concept unless later changed by all-agent approval. |
| Model | Concept model; no certified model. |
| Studio / Provider | `Infinity Insights AB concept`; not provider-certified. |
| RTP | `96.20% target`. |
| Math Status | `DESIGN_TARGET_NOT_CERTIFIED`; candidate math proof status separately remains `UNPROVEN` unless Agent 03 updates it. |
| Max Exposure | Required but `TBD pending math packet`; cannot be omitted from operator-facing proof. |
| Max Win Cap | Must use concept cap from `docs/human/main_series.tex` or candidate remap; not certified. |
| Volatility | Low, Low-Medium, or Medium only unless unanimous evidence approves a higher exception. |
| Min/Max Bet | Concept placeholder only; real jurisdiction/product config not set. |
| Layout | Concept reel/ways layout from current design or remap. |
| Payout Mechanic | Lines/ways/cluster/scatter concept label. |
| Base-Game RTP Share | Required because each game must break down base wins, features, free spins, and interaction reserve where needed. |
| Feature RTP Share | Required and must exclude base wins unless interaction reserve is needed. |
| Free Spins RTP Share | Required if free spins exist. |
| Interaction Reserve | Required when feature value interacts with line/ways wins or other feature state. |
| Feature Summary | One-line player proposition, no prize certainty or jackpot language. |
| Rules/Help Entry | One-click or visible help/rules entry required before approval. |
| RG/Session Reserve | Space reserved for responsible-gaming/session/legal UI in portrait proof. |
| Public Assets | Lobby card, title card, thumbnail, desktop screenshot, mobile screenshot, symbol set, feature panel, app-store/social copy. |
| Deployment Labels | Internal demo, public demo/free-play, social casino, video promo, app-store listing, operator lobby, regulated real-money. |
| Adult-Code Status | `NOT_CLEARED` until Agent 06 signoff. |

## Incumbent Metadata: Vaultline

| Game | Public Metadata Draft | RTP / Math | Volatility / Cap | Operator Notes | Approval Status |
|---|---|---|---|---|---|
| `Vaultline: Neon Harbor` | Type: Video Slot concept. Channel: desktop/mobile pending portrait proof. Layout: 5x4 ways. Feature summary: `Collect Signal Buoys to light the Harbor Beacon and open low-pressure respins.` | RTP target `96.20%`; `DESIGN_TARGET_NOT_CERTIFIED`. Base wins 69.30%, Signal Buoy Collects 5.70%, Harbor Hold Respins 8.20%, Free Spins 11.00%, Interaction Reserve 2.00%. | Low-Medium; concept max-win band 800x-1,500x. Max exposure TBD. | Needs title card, mobile screenshot/HUD, Beacon meter cycle proof, current-state rules, free-play equivalence label. | `PROOF_BLOCKED_P1` |
| `Vaultline: Ember Station` | Type: Video Slot concept. Channel: desktop/mobile pending portrait proof. Layout: 5x3 plus slim signal reel. Feature summary: `Collect Spark Tickets to charge the station and unlock charged-rail respins.` | RTP target `96.20%`; `DESIGN_TARGET_NOT_CERTIFIED`. Base wins 64.00%, Spark Ticket Charges 6.50%, Charged Rail Respins 9.80%, Free Spins 12.40%, Interaction Reserve 3.50%. | Medium; concept max-win band 1,500x-2,500x. Max exposure TBD. | Rail/gold/train overlap requires geothermal signal-terminal asset bible; slim signal reel must be one feature input, not second permanent meter. | `PROOF_BLOCKED_P1` |
| `Vaultline: Moon Circuit` | Type: Video Slot concept. Channel: desktop/mobile pending portrait proof. Layout: 5x4 ways. Feature summary: `Move Drift Wilds and collect Lap Markers toward a compact circuit meter.` | RTP target `96.20%`; `DESIGN_TARGET_NOT_CERTIFIED`. Base wins 71.40%, Drift Wild Movement 4.70%, Lap Multiplier Events 6.50%, Free Spins 10.80%, Interaction Reserve 2.80%. | Low-Medium; concept max-win band 800x-1,500x. Max exposure TBD. | Adult-coded racing proof required: no toy cars, mascots, school/team motifs, youth slang, or pressure-race copy. | `PROOF_BLOCKED_P1` |
| `Vaultline: Tide Exchange` | Type: Video Slot concept. Channel: desktop/mobile pending portrait proof. Layout: 6x4 ways. Feature summary: `Collect Pearl-Index Keys to open pressure-vault chambers.` | RTP target `96.20%`; `DESIGN_TARGET_NOT_CERTIFIED`. Base wins 65.50%, Pearl-Index Key Collects 7.10%, Chamber Respins 9.10%, Free Spins 11.00%, Interaction Reserve 3.50%. | Medium; concept max-win band 1,500x-2,500x. Max exposure TBD. | Highest copy/originality risk. Metadata must ban treasure, fishing, pirate, profit, yield, portfolio, returns, trade signal, market-beating, cashout, guaranteed, income, investment, and financial-solution framing. | `PROOF_BLOCKED_P1` |
| `Vaultline: Crown Garden` | Type: Video Slot concept. Channel: desktop/mobile pending portrait proof. Layout: 6x4 ways. Feature summary: `Bloom one City Stamp modifier at a time inside the rooftop glasshouse finale.` | RTP target `96.20%`; `DESIGN_TARGET_NOT_CERTIFIED`. Base wins 62.50%, City Cameo Modifiers 7.80%, Signal Respins 9.20%, Free Spins 12.70%, Interaction Reserve 4.00%. | Medium; concept max-win band 2,000x-3,000x. Max exposure TBD. | Requires one-active-modifier matrix, 95th/99th percentile outcomes, max exposure, fail-safe behavior, 10-second comprehension test, and adult-code proof. | `PROOF_BLOCKED_P1` |

## Seed Metadata: PrizeMarks

Seed status remains `PROPOSED`. The metadata below is a name/system remap sketch only. It does not change math, layout, cycle, symbol rates, thresholds, reserves, caps, or feature values.

| Seed Title | Public Metadata Draft | RTP / Math | Market Note | Compliance / Operator Note | Approval Status |
|---|---|---|---|---|---|
| `Flash Drop: PrizeMarks` | Type: Video Slot concept. Feature summary: `PrizeMark lands, Mark Board pulses, one state advances.` | Must preserve `96.20%` RTP target and `DESIGN_TARGET_NOT_CERTIFIED`; math proof status `UNPROVEN`. | Fast to read, but weaker world memory than Neon Harbor. | `PrizeMark` needs misleading-claim review before external metadata. | `DO_NOT_PROMOTE` |
| `Heat Lock: PrizeMarks` | Type: Video Slot concept. Feature summary: `Lock Marks to charge the board state.` | Must preserve `96.20%` RTP target and `DESIGN_TARGET_NOT_CERTIFIED`; math proof status `UNPROVEN`. | Punchy but generic; loses Ember's premium station theme. | Heat/lock can be safe, but `PrizeMarks` umbrella remains blocked. | `DO_NOT_PROMOTE` |
| `Shift Burst: PrizeMarks` | Type: Video Slot concept. Feature summary: `Shift Marks to move one board state.` | Must preserve `96.20%` RTP target and `DESIGN_TARGET_NOT_CERTIFIED`; math proof status `UNPROVEN`. | Reads quickly but has weak adult world signal. | Requires proof that `Mark` state is rules-clear and not misleading. | `DO_NOT_PROMOTE` |
| `Prism Stack: PrizeMarks` | Type: Video Slot concept. Feature summary: `Stack Marks to pulse one board state.` | Must preserve `96.20%` RTP target and `DESIGN_TARGET_NOT_CERTIFIED`; math proof status `UNPROVEN`. | Abstract; less ownable than Tide's exchange-vault distinction. | Avoid chamber/prize wording unless Agent 06 approves. | `DO_NOT_PROMOTE` |
| `Grand Mark: PrizeMarks` | Type: Video Slot concept. Feature summary: `Final Mark state changes one board feature.` | Must preserve `96.20%` RTP target and `DESIGN_TARGET_NOT_CERTIFIED`; math proof status `UNPROVEN`. | Short and memorable but not stronger than Crown's finale. | `Grand` plus `Prize` is a public-claim risk without jackpot/prize model. | `RENAME_BEFORE_TEST` |

## Deployment Metadata Matrix

| Deployment Surface | Required Metadata / Label | Vaultline Status | PrizeMarks Status |
|---|---|---|---|
| Regulated real-money build | License/jurisdiction handled by operator; no concept file may claim approval. RTP target, max exposure, volatility, rules, and RG/session UI required. | Proof-blocked. | Not viable until misleading-claim review. |
| Internal demo | Must label as internal concept/prototype if math is not certified. No boosted-feature claims unless clearly labeled. | Allowed for internal design only. | Allowed for internal naming comparison only. |
| Public demo/free-play | Must accurately represent corresponding rules/prize distribution or label as non-gameplay/boosted demonstration footage. | Blocked until rules/math packet. | Blocked. |
| Social casino | Entertainment-only positioning; no real money, cash prizes, crypto, sweepstakes, stakes, deposits, wagering, redemptions, or real-money CTA. | Possible after social copy lint. | High risk because `PrizeMarks` itself implies prize language. |
| Video promo | Edited or sped-up footage must be labeled; title-card and adult-code signoff required. | Blocked until visual assets. | Blocked. |
| App-store listing | Licensing/geography/age/RG controls required for real-money; accurate screenshots/previews required. | Blocked until platform metadata exists. | Blocked; `Prize`/`Grand` need review. |
| Operator lobby | Game name, channel, RTP, max exposure, volatility, min/max bet, screenshots, title card, and feature summary required. | Proof-blocked but viable. | Do not list externally. |

## Market Recommendation

Agent 01 recommendation: keep building the incumbent operator pack around `Vaultline`, not `PrizeMarks`. `Vaultline` has a clearer premium-world proposition and can satisfy operator fields if proof artifacts are produced. `PrizeMarks` is shorter, but the name creates avoidable metadata, platform, and compliance friction before it proves a stronger player proposition.
