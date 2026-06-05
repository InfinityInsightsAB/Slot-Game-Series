# Deployment Matrix

Run date: 2026-06-05  
Owner: Agent 06 - Compliance, Operator Risk, and Production  
Scope: incumbent Vaultline series plus PrizeMarks seed candidate  
Status: `DEPLOYMENT_NOT_APPROVED`  
Math status: all games remain RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`

No real-money gambling research, account creation, deposits, bonuses, affiliate links, promo codes, VPN/offshore access, or crypto-casino sources were used. No playable demo was tested.

## Fresh Source Register

| Source | Observation Status | Retrieved | Use |
|---|---|---:|---|
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | UK play-for-free equivalence and no misleading prize-distribution framing. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-8-autoplay-functionality | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | UK online-gaming requirement for individual commitment to each game cycle. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | UK blocked controls: multi-game play, cycle-speed reductions, turbo/quick spin/slam stop, false-win celebration, chase prompts. |
| https://www.spelinspektionen.se/globalassets/dokument/engelska/guidelines-for-sifs-2022_3-and-for-chapters-1-and-4-of-lifs-2018_4-maj-2025.pdf | `OFFICIAL_PDF_SHEET_RESEARCHED` | 2026-06-05 | Sweden UI/session lens: game name, logged-in time, balance, bet, outcome visibility, current temporary status, optional choices, and no queued repeated choices. |
| https://www.mga.org.mt/licensee-hub/compliance/player-protection/ | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | MGA player-protection, self-exclusion, limits, reality checks, underage prevention, and demo RTP parity. |
| https://www.mga.org.mt/faqs/where-should-the-game-rules-for-online-games-be-displayed/ | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | MGA one-click online-game rules access. |
| https://www.agco.ca/sites/default/files/13-018.pdf | `OFFICIAL_PDF_SHEET_RESEARCHED` | 2026-06-05 | Ontario help-screen/rules/odds/returns and non-misleading design lens. |
| https://www.agco.ca/sites/default/files/14-010.pdf | `OFFICIAL_PDF_SHEET_RESEARCHED` | 2026-06-05 | Ontario mobile/browser differences and free-to-play non-misrepresentation lens. |
| https://support.google.com/googleplay/android-developer/answer/9877032?hl=en | `PARTNER_PAGE_RESEARCHED` | 2026-06-05 | Google Play gambling, real-money game, ad, underage, licensing, and geolocation restrictions. |
| https://developer.apple.com/app-store/review/guidelines/ | `PARTNER_PAGE_RESEARCHED` | 2026-06-05 | Apple real-money gaming licensing, permissions, georestriction, and free-app requirement. |
| https://www.playngo.com/social-casino | `OFFICIAL_PAGE_RESEARCHED` | 2026-06-05 | Social-casino entertainment-only separation and no monetary-stakes/cash-prize wording model. |

## Deployment Separation

| Deployment Surface | Allowed At Concept Stage | Blocked | Required Labels And Controls | Release Decision |
|---|---|---|---|---|
| Internal prototype | Non-public math and UX experiments using placeholder credits only. | Real-money play, deposits, bonuses, promo codes, account creation with operators, real casino links, crypto/sweepstakes, and any `DEMO_TESTED` claim unless a playable demo is actually tested. | "Internal concept prototype. RTP target 96.20%. DESIGN_TARGET_NOT_CERTIFIED. Not certified or approved." | `ALLOWED_INTERNAL_ONLY` |
| Internal demo | Controlled internal demo for feature pacing if probabilities match the stated concept build or are visibly labeled as non-final. | Boosted win frequency without a label, marketing capture without final rules, cash-prize framing, jackpot/progressive wording without reviewed rules. | Build ID, math target, non-final label, and "not representative of certified real-money play" if probabilities are not final. | `BLOCKED_PUBLICLY` |
| Public demo/free-play | Only allowed after rules, RTP target, prize distribution, volatility descriptors, and outcome probabilities match the corresponding public concept build or the build is clearly non-gameplay demonstration footage. | Misstated RTP, hidden boosted frequency, "try for cash", "win real prizes", deposits, wagering, redemptions, sweepstakes, crypto, real-money CTAs, and unlicensed operator links. | "Free-play/entertainment-only. No cash prizes. No real-money wagering. Concept math target 96.20%. DESIGN_TARGET_NOT_CERTIFIED." | `PENDING_MATRIX_APPROVAL` |
| Social casino | Entertainment-only virtual-coin play with no cash prizes, no crypto, no sweepstakes, no stakes, no deposits, no wagering, no redemptions, and no real-money CTA. | Any route to real-money play, gambling ads in a simulated casino app where platform policy blocks them, NFTs or tokens used to wager for real-world value, under-18 targeting. | Social-casino copy must be separated from regulated real-money copy and include age-appropriate store ratings and platform policy review. | `PENDING_PLATFORM_REVIEW` |
| Video promo | Feature explainers, title-card reads, and prototype footage if every non-final or boosted segment is labeled. | Edited wins presented as typical play, false-win celebration, must-win/jackpot/progressive copy without rules, under-18 appealing content marketing. | "Prototype footage", "edited sequence", or "non-gameplay concept visualization" as applicable. Adult-code signoff required for first frame and thumbnails. | `PENDING_ADULT_CODE_REVIEW` |
| App-store listing | Only a store listing for a valid deployment type after licensing/georestriction/platform checks. | Unlicensed real-money app framing, unrestricted geography, under-18 targeting, cash-prize social casino language, misleading "free prizes", or operator/casino ads inside social casino apps where blocked. | Platform-specific legal review, age rating, responsible-gaming information where required, and no app-store metadata before adult-code signoff. | `BLOCKED_UNTIL_LEGAL_PLATFORM_REVIEW` |
| Operator lobby | Static lobby card, title, RTP target, volatility descriptor, max exposure, help/rules path, and screenshots only after asset adult-code review and rules clarity review. | Unsupported certification, "market-ready", "operator-approved", jackpot/progressive/must-win without model, feature-buy language, or misleading prize copy. | "Concept only. RTP target 96.20%. DESIGN_TARGET_NOT_CERTIFIED." Lobby thumbnail must pass one-second and five-second adult-code/readability tests. | `PENDING_OPERATOR_PACKAGE` |
| Regulated real-money build | Not approved by this artifact. May be evaluated only after operator, laboratory, legal, jurisdiction, responsible-gaming, math, and certification processes outside this concept pass. | Any claim that this concept has been certified, approved, launched, or verified for real-money gambling. | Jurisdiction-specific legal/certification pack required. No real-money research may be performed by project agents. | `NOT_APPROVED` |

## Jurisdiction-Sensitive Blocked Feature List

| Lens | Must Block In That Build | Required Proof Before Any Exception |
|---|---|---|
| UK-style regulated slot | Feature Buy, Bonus Buy, ante/Win Exchange shortcut, autoplay, turbo, quick spin, slam stop, simultaneous multi-game play, chase/continue prompts, false-win celebration, jackpot/progressive/must-win wording without a complete jackpot model. | UK legal review plus RTS 3/6/8/9/14 mapping; no exception is approved in this concept pass. |
| Sweden-style regulated build | Missing game name, logged-in time, balance, clear bet display, current temporary status, adequate outcome display time, repeated queued choices, or unclear optional choices. | Swedish UI/session reserve proof in 360x640 and 390x844 portrait layouts. |
| Ontario-style build | Misleading stop/reel controls, undisclosed mobile/browser probability differences, free-to-play distribution drift, unachievable symbols, hidden outcome influence, or unclear odds/returns/rules. | Ontario rules/help-screen mapping, probability disclosure, mobile/browser delta disclosure, and free-play parity check. |
| MGA/EU build | Missing one-click game rules, no responsible-gaming tools/reserve, no self-exclusion path, no limits/reality-check accommodation, underage access, demo RTP mismatch, or gambling-as-income framing. | MGA rules access proof, RG tool reserve, demo RTP parity, and underage prevention review. |
| US social/free-play/app-store lens | Cash prizes, crypto, sweepstakes, stakes, deposits, wagering, redemptions, real-money CTAs, unlicensed/geographically unrestricted real-money framing, under-18 targeting, simulated-casino app ads directing to real-money gambling, or pay-to-play social casino rewards with real-world value. | Platform counsel review, store policy mapping, age rating, geofence/licensing proof if real-money, and entertainment-only copy if social casino. |

## Candidate Deployment Notes

- Vaultline incumbent: may remain a working track only for internal proof production. Public use is blocked until adult-code asset review, deployment separation, rules clarity, and release gates pass.
- PrizeMarks seed: may remain a seed candidate only. Public use is blocked because "Prize", "Grand", and "Mark" require misleading-claim, jackpot-impression, adult-code, and rules-clarity review.
- No candidate has regulated launch approval, app-store approval, certification, or operator acceptance from this artifact.

## Acceptance Criteria

- Every deployment package must include this matrix or a derived per-market checklist with the same blocked-feature list.
- Any public-facing demo, video, app-store, social, or operator-lobby artifact must identify whether it is internal prototype, public demo/free-play, social casino, video promo, app-store listing, operator lobby, or regulated real-money material.
- Social/free-play materials must use the hard lint: no cash prizes, crypto, sweepstakes, stakes, deposits, wagering, redemptions, real-money CTAs, or unlicensed/geographically unrestricted real-money app framing.
- If any footage or demo is boosted, edited, simulated, or non-final, it must be labeled before publication.
- If an operator or market asks for a feature buy, autoplay, turbo/quick spin, multi-game play, false-win celebration, jackpot wording, or certification claim, Agent 06 must re-review before implementation.
