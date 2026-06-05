# Release Checklist

Run date: 2026-06-05  
Owner: Agent 06 - Compliance, Operator Risk, and Production  
Scope: whole five-game series and candidate set at concept level  
Status: `NOT_RELEASE_READY`  
Math status: all games remain RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`

This checklist is a stop gate. It does not certify any game, market, operator package, app-store listing, demo, or real-money build.

## Fresh Source Register

| Source | Observation Status | Retrieved | Use |
|---|---|---:|---|
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Rules, likelihood, RTP, payouts, current state, and collection-token clarity. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Play-for-free equivalence. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-8-autoplay-functionality | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Autoplay and individual game-cycle commitment. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-9-progressive-jackpot-systems | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Jackpot rule requirements before any jackpot wording. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Chase prompts, multi-game play, slot cycle speed, speed-up controls, and false-win presentation. |
| https://www.gamblingcommission.gov.uk/news/article/games-warning-for-online-operators | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Feature buy-in transparency and safety warning. |
| https://www.asa.org.uk/type/non_broadcast/code_section/16.html | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Social responsibility, under-18 protection, and no financial-solution/income framing. |
| https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Adult-code asset and name review. |
| https://www.spelinspektionen.se/globalassets/dokument/engelska/guidelines-for-sifs-2022_3-and-for-chapters-1-and-4-of-lifs-2018_4-maj-2025.pdf | `OFFICIAL_PDF_SHEET_RESEARCHED` | 2026-06-05 | Sweden UI/session, bet, balance, game-name, outcome, and current-state display lens. |
| https://www.mga.org.mt/licensee-hub/compliance/player-protection/ | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Player-protection, demo RTP parity, limits, reality checks, self-exclusion, underage prevention. |
| https://www.agco.ca/sites/default/files/13-018.pdf | `OFFICIAL_PDF_SHEET_RESEARCHED` | 2026-06-05 | Ontario rules, odds, returns, and non-misleading design. |
| https://www.agco.ca/sites/default/files/14-010.pdf | `OFFICIAL_PDF_SHEET_RESEARCHED` | 2026-06-05 | Ontario mobile/browser differences and free-to-play non-misrepresentation. |
| https://support.google.com/googleplay/android-developer/answer/9877032?hl=en | `PARTNER_PAGE_RESEARCHED` | 2026-06-05 | App-store gambling, underage, licensing, and geolocation policy. |
| https://developer.apple.com/app-store/review/guidelines/ | `PARTNER_PAGE_RESEARCHED` | 2026-06-05 | App Store real-money gaming licensing/georestriction requirement. |
| AGENTS.md | `SECONDARY_SOURCE_RESEARCHED` | 2026-06-05 | Project rules for no real-money research, no fake demo testing, and `DESIGN_TARGET_NOT_CERTIFIED`. |
| outputs/unresolved_flaws.md | `SECONDARY_SOURCE_RESEARCHED` | 2026-06-05 | Current P1/P2 blocker context. |

## Compliance Risk Register

| ID | Severity | Risk | Affected Scope | Release Block | Concrete Fix Or Test | Sources |
|---|---|---|---|---|---|---|
| C06-001 | P1 | Public under-18 appeal from names, logos, thumbnails, screenshots, social posts, short videos, or app-store metadata. | All games; highest for Moon Circuit, Tide Exchange, Crown Garden, PrizeMarks seed. | External use blocked. | Complete `adult_code_signoff.md` asset matrix with no `PENDING_ASSET_REVIEW` rows. | ASA appeal guidance; CAP Code 16; UKGC content-marketing sweep. |
| C06-002 | P1 | Rules, RTP, likelihood, current state, collect thresholds, reset/carry-over, and feature value are not yet clear enough for player-facing rules. | All games. | Operator package and public demo blocked. | Complete `rules_clarity_checklist.md` and per-game help/rules text. | UKGC RTS 3; MGA rules FAQ; AGCO 13-018. |
| C06-003 | P1 | Demo/free-play/social variants could misrepresent prize distribution or drift into real-money, sweepstakes, crypto, redemption, or cash-prize framing. | Public demo, social casino, app-store, video. | Public demo/free-play blocked. | Complete `deployment_matrix.md`; label edited or boosted footage; prove demo RTP/parity or mark as non-gameplay visualization. | UKGC RTS 6; MGA player protection; AGCO 14-010; Play'n GO social casino; Google Play; Apple. |
| C06-004 | P1 | Unsafe feature-buy or bonus-buy reliance could be reintroduced during production. | All games and candidates. | Release blocked in UK-style/default regulated builds. | Ban Feature Buy, Bonus Buy, ante-buy, Win Exchange, paid feature shortcut, and any buy-in shortcut unless a later market-specific legal review explicitly approves it. | UKGC feature buy-in warning; UKGC RTS 14A. |
| C06-005 | P1 | Autoplay, turbo, quick spin, slam stop, or repeated queued choices can increase product-intensity risk. | All games, especially mobile builds. | UK-style/default regulated build blocked. | Remove autoplay; require individual spin commitment; remove turbo/quick spin/slam stop; enforce cycle and input timing matrix. | UKGC RTS 8; UKGC RTS 14D/14E; Swedish PDF. |
| C06-006 | P1 | Simultaneous multi-game play could be added through split-screen, multi-tab, multi-panel, or launcher behavior. | Operator lobby, web shell, app wrapper. | UK-style build blocked. | One active game per player view/session unless jurisdiction-specific legal review approves otherwise. | UKGC RTS 14C. |
| C06-007 | P1 | False-win celebration could make stake-or-less outcomes look like wins. | All games. | UK-style/default regulated build blocked. | No win-associated audio/visual celebration for returns less than or equal to total stake; show result plainly. | UKGC RTS 14F. |
| C06-008 | P1 | Unsupported jackpot/progressive/must-win wording could mislead without a defined jackpot model. | All games; PrizeMarks seed; Crown Garden finale. | Public copy and rules blocked. | Ban "jackpot", "progressive", "must-win", "grand jackpot", "ready", "due", "hot", and changing jackpot-value displays until rules, funding, seed/ceiling, eligibility, RTP contribution, award method, and reset behavior are documented. | UKGC RTS 9; UKGC RTS 3. |
| C06-009 | P1 | Unsupported certification or operator-readiness claims could overstate the concept. | All artifacts, decks, copy, app-store pages, operator decks. | External use blocked. | Use only "concept", "target", "prototype", "not certified", and `DESIGN_TARGET_NOT_CERTIFIED` until actual certification exists. | Project rules; UKGC RTS 3; AGCO 13-018. |
| C06-010 | P1 | Misleading prize/guarantee/income/investment copy could imply financial security or predictable reward. | Tide Exchange, PrizeMarks seed, public copy for all games. | Public copy blocked. | Apply public-copy lint in `naming_safety_gate.md`; ban guarantee/income/investment terms unless a legal review approves context. | CAP Code 16; MGA player protection; UKGC RTS 3. |
| C06-011 | P1 | Production overreach can make Crown Garden too complex to explain or simulate inside the Medium-volatility claim. | Crown Garden. | Crown release blocked. | Freeze one active modifier at a time; complete cameo matrix, max exposure, 95th/99th outcomes, fail-safe, and 10-second new-player comprehension test. | UKGC RTS 3; outputs/unresolved_flaws.md. |
| C06-012 | P2 | Operator package realism is incomplete. | All games. | Not a stand-alone P1 if all above pass, but blocks "operator-ready" claim. | Deliver localized rules, portrait screenshots, title cards, RG/session UI reserve, asset metadata, RTP/max exposure/volatility labels, jurisdiction toggles, and deployment labels. | Swedish PDF; MGA player protection; AGCO 13-018; AGCO 14-010. |

## Whole-Series Concept Review

| Area | Agent 06 Assessment | Release Implication |
|---|---|---|
| Market appeal | Vaultline remains coherent as an adult-coded connected city series, but market-facing appeal is unproven until lobby/title-card tests exist. PrizeMarks may be punchier but currently carries higher misleading-prize risk. | Do not treat either name as locked. |
| Originality | The Signal Key grammar is plausible but still prose-led until shown in repeated in-reel behavior. Tide Exchange has the strongest differentiation burden. | Require identity sheet and title/symbol proof before public use. |
| Math/RTP | RTP tables total the target in the source doc, but all math remains target-only and not certified. | Every release note must state `DESIGN_TARGET_NOT_CERTIFIED`; no certifiability claims. |
| Volatility | Low to Medium intent is acceptable as a target, but hit frequency, dry-spell, max exposure, and feature outcome bands are missing. Crown Garden has the highest tail and scope risk. | Math invariant packet required before release gate can pass. |
| UX | Portrait HUD and rules-access proofs are missing at 360x640 and 390x844. | No mobile/operator readiness claim. |
| Theme/art/story | Adult-coded directions are workable, with high drift risk in Moon Circuit and Crown Garden and copy risk in Tide Exchange. | Adult-code asset signoff required. |
| Compliance/deployment | Deployment separation is now specified but not yet evidenced by assets or builds. | Public demo, social, app-store, video, and operator lobby remain blocked. |
| Production | Crown Garden cameo matrix, Tide copy lint, Ember signal-reel proof, and cross-series launch assets remain production risks. | Release requires per-game artifact completion below. |

## Hard Release Bans

These are default bans for UK-style and conservative regulated builds. They are also the starting point for all public-facing concept packages:

- No Feature Buy, Bonus Buy, ante-buy, Win Exchange, paid feature shortcut, or paid direct-entry shortcut.
- No autoplay or queued repeated spins.
- No turbo, quick spin, slam stop, or player control that reduces time to result.
- No simultaneous multi-game play through split-screen, multi-screen, multi-tab, launcher, or wrapper behavior.
- No celebratory treatment for returns less than or equal to stake.
- No jackpot, progressive, grand jackpot, must-win, ready, due, hot, or guaranteed wording without a reviewed jackpot/rules model.
- No certified, regulator-approved, market-ready, operator-approved, launch-ready, mathematically verified, or certifiable claims.
- No prize, guaranteed, profit, yield, portfolio, return, trade signal, market-beating, cashout, income, investment, or financial-solution copy unless the exact context passes legal/compliance review.
- No real-money research, account creation, deposits, bonuses, affiliate links, promo codes, VPN/offshore access, or crypto-casino sources.

## Per-Game Release Gates

| Game | Release Gate | Required Acceptance Evidence |
|---|---|---|
| Vaultline: Neon Harbor | Beacon meter and Harbor Hold rules must be resolved before public rules. | Define Signal Buoy hit rate, five-step progress, multi-step/direct trigger behavior, reset/carry-over, average completion cycle, current-state display, feature value, and no near-win presentation. |
| Vaultline: Ember Station | Slim signal reel must not become a second permanent meter or misleading bonus lane. | Portrait HUD proof showing one Station Gauge, one-line rules text, no jackpot wheel, no conductor/arcade ticket cues, and no hidden effect from player timing. |
| Vaultline: Moon Circuit | Racing tone must remain adult-coded and not youth/arcade coded. | Adult-code title card, thumbnail, screenshot, and copy review; no toy cars, karting, mascot drivers, school/team motifs, youth slang, or pressure-to-race prompts. |
| Vaultline: Tide Exchange | Exchange/vault framing and financial-copy lint must pass. | Symbol sheet centered on bell, pressure doors, glass-dome market hall, vault ledger, pearl-index key, and ticker rail; banned financial terms removed or specifically reviewed. |
| Vaultline: Crown Garden | Finale modifier scope must be bounded and understandable to a new player. | Five-row cameo matrix, one active modifier slot, one help sentence per modifier, max exposure, 95th/99th outcomes, fail-safe, and 10-second comprehension test. |
| PrizeMarks seed | Seed candidate cannot advance without misleading-claim and adult-code signoff. | Name-risk review for "PrizeMarks", "Flash Drop", "Heat Lock", "Shift Burst", "Prism Stack", and "Grand Mark"; prove no guaranteed-prize, jackpot, collectible-child, or speed-pressure implication. |

## Final Acceptance Criteria

- All P1 rows in this file, `adult_code_signoff.md`, `deployment_matrix.md`, `rules_clarity_checklist.md`, and `naming_safety_gate.md` are resolved or explicitly downgraded with source-backed rationale.
- Each game has one completed rules packet, one portrait HUD proof at 360x640 and 390x844, one adult-code asset signoff, one deployment row, and one release gate signed by Agent 06.
- Every public artifact uses "RTP target 96.20%" and `DESIGN_TARGET_NOT_CERTIFIED`.
- No release checklist item may be marked complete based on intent alone; it requires source-backed rules text, actual asset review, or a build/prototype reference.
