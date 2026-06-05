# Adult-Code Signoff

Run date: 2026-06-05  
Owner: Agent 06 - Compliance, Operator Risk, and Production  
Scope: concept-level review of the incumbent five-game series and the seed candidate set  
Status: `BLOCKED_FOR_PUBLIC_USE` until asset-level review is complete  
Math status: all games remain RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`

No playable demo was tested in this pass. No source is marked `DEMO_TESTED`. This artifact does not approve real-money deployment, certification, operator readiness, app-store listing, or public marketing.

## Fresh Source Register

| Source | Observation Status | Retrieved | Use |
|---|---|---:|---|
| https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Under-18 appeal review for names, cartoon/fairy-tale graphics, thumbnails, screenshots, and youth-culture cues. |
| https://www.asa.org.uk/type/non_broadcast/code_section/16.html | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | CAP Code gambling rules for socially responsible marketing, under-18 protection, financial-solution copy, and strong appeal. |
| https://www.gamblingcommission.gov.uk/news/article/ai-powered-content-marketing-sweep-to-protect-children | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | External-use gate for organic social posts, short videos, thumbnails, and app/store metadata. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Rules, likelihood, RTP, payouts, and prize/value wording clarity. |
| https://www.mga.org.mt/licensee-hub/compliance/player-protection/ | `REGULATOR_SOURCE_RESEARCHED` | 2026-06-05 | Responsible-gaming, underage prevention, demo RTP parity, and no gambling-as-income framing. |
| https://www.playngo.com/social-casino | `OFFICIAL_PAGE_RESEARCHED` | 2026-06-05 | Social-casino separation reference: entertainment-only, no real-money stakes or cash-prize framing. |
| outputs/candidate_register.md | `SECONDARY_SOURCE_RESEARCHED` | 2026-06-05 | Candidate slate: Vaultline incumbent and PrizeMarks seed. |
| docs/human/main_series.tex | `SECONDARY_SOURCE_RESEARCHED` | 2026-06-05 | Five-game concept, title list, RTP target, adult-code proof gates, and banned motifs already recorded in the human doc. |

## Acceptance Criteria

- Every public-facing asset has a dated adult-code review row before external use: logo, title card, lobby thumbnail, screenshot set, social still, short-video frame, description, feature names, free-play copy, app-store metadata, and operator metadata.
- Every reviewed asset is marked `PASS`, `PASS_WITH_REVISIONS`, or `FAIL`; no asset may ship with `PENDING`, `UNSEEN`, or `AI_PLACEHOLDER`.
- No asset may use cartoon mascots, toy vehicles, fairy-tale nursery framing, cute sea-creature casts, adolescent racing cues, school/team motifs, child-directed names, youth slang, or people/characters likely to have strong appeal to under-18s.
- All bright or stylized art must be explicitly adult in execution: luxury architecture, nightlife, industrial infrastructure, adult silhouettes, formal gala cues, or abstract signal systems.
- Social/free-play/app-store assets must pass the same adult-code review as regulated operator lobby assets.
- Any edited or boosted demonstration footage must be labeled as non-gameplay or non-final if it does not exactly represent a corresponding build.

## Under-18 Appeal Assessment

| Game or Candidate | Risk Level | Current Assessment | Required Fix Or Test | Source Labels |
|---|---:|---|---|---|
| Vaultline: Neon Harbor | Medium | Adult-coded neon marina and cargo-terminal framing is workable, but harbor imagery can drift into pirates, cartoon docks, cute boats, or colorful toy-like buoys. | Title card, thumbnail, and screenshot set must show adult city nightlife, glass terminals, cargo lifts, rain streets, and restrained Signal Buoy styling. | `REGULATOR_SOURCE_RESEARCHED`: ASA/CAP appeal guidance; `SECONDARY_SOURCE_RESEARCHED`: main_series.tex |
| Vaultline: Ember Station | Medium | Industrial rail and geothermal station cues are adult-coded, but "tickets", trains, and fire visuals can become amusement-park, western rail, or cartoon furnace imagery. | Art sheet must show geothermal signal-terminal infrastructure and reject conductor mascots, jackpot wheels, gold-train language, forge mythology, and arcade-ticket presentation. | `REGULATOR_SOURCE_RESEARCHED`: ASA/CAP appeal guidance; `SECONDARY_SOURCE_RESEARCHED`: main_series.tex |
| Vaultline: Moon Circuit | High | Racing themes can strongly skew young if the assets use toy-car proportions, karting, school/team cues, mascot drivers, exaggerated arcade speed, or youth slang. | Lobby/title proof must show adult rooftop time-trial design, premium motorsport lighting, timing pylons, adult silhouettes, and route-control UI. | `REGULATOR_SOURCE_RESEARCHED`: ASA/CAP appeal guidance and CAP Code 16; `SECONDARY_SOURCE_RESEARCHED`: main_series.tex |
| Vaultline: Tide Exchange | Medium-High | Underwater visuals can drift into mermaids, cute sea creatures, pirates, clams, treasure chests, or storybook reef comedy. The "Exchange" framing also creates finance/income copy risk. | Symbol sheet must center on exchange bell, pressure doors, glass-dome market hall, vault ledger, pearl-index key, and ticker rail, with financial-solution language lint applied. | `REGULATOR_SOURCE_RESEARCHED`: ASA/CAP guidance, CAP Code 16, MGA player protection; `SECONDARY_SOURCE_RESEARCHED`: main_series.tex |
| Vaultline: Crown Garden | High | Garden/finale/crown language can become fairy-tale, princess, nursery, cute flower mascot, or castle fantasy if not tightly art-directed. | Title card and screenshot set must show adult rooftop gala, crown glasshouse, architectural vines, skyline, and formal lighting; no mascot reactions or nursery palette. | `REGULATOR_SOURCE_RESEARCHED`: ASA/CAP appeal guidance; `SECONDARY_SOURCE_RESEARCHED`: main_series.tex |
| PrizeMarks seed candidate | High | "PrizeMarks" and "Grand Mark" can imply prize certainty or jackpot-style value if used without rules clarity; bright mark-board graphics could become youth-coded if treated like stickers, badges, or collectibles. | Cannot advance beyond seed without name-risk review, public-copy lint, adult-code title-card tests, and rules text proving no guaranteed-prize implication. | `REGULATOR_SOURCE_RESEARCHED`: RTS 3, CAP Code 16; `SECONDARY_SOURCE_RESEARCHED`: candidate_register.md |

## Public Asset Signoff Matrix

All current rows are blocked because the actual public asset pack has not been supplied.

| Surface | Neon Harbor | Ember Station | Moon Circuit | Tide Exchange | Crown Garden | PrizeMarks Seed |
|---|---|---|---|---|---|---|
| Game title and logo | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `BLOCKED_NAME_REVIEW` |
| Lobby thumbnail | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `BLOCKED_NAME_REVIEW` |
| Title card | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `BLOCKED_NAME_REVIEW` |
| Screenshot set | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `BLOCKED_NAME_REVIEW` |
| Short-video first frame | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `PENDING_ASSET_REVIEW` | `BLOCKED_NAME_REVIEW` |
| Social/free-play copy | `PENDING_COPY_REVIEW` | `PENDING_COPY_REVIEW` | `PENDING_COPY_REVIEW` | `PENDING_COPY_REVIEW` | `PENDING_COPY_REVIEW` | `BLOCKED_COPY_REVIEW` |
| App-store metadata | `PENDING_COPY_REVIEW` | `PENDING_COPY_REVIEW` | `PENDING_COPY_REVIEW` | `PENDING_COPY_REVIEW` | `PENDING_COPY_REVIEW` | `BLOCKED_COPY_REVIEW` |

## Banned Public Motifs

- Cross-series: child-directed characters, cartoon animals, fairy-tale cues, licensed-looking characters, youth influencers, school/team motifs, toy proportions, sticker/badge rewards, "for everyone" copy, or "kid", "junior", "cute", "cartoon", "arcade kids", "playground", "storybook", "princess", "fairy", "mascot", "toy", "kart", "pirate", or "treasure chest" as public-facing hooks.
- Moon Circuit: toy cars, kart racing, mascot drivers, school teams, street-racing dares, youth slang, pressure-to-race prompts, and exaggerated arcade crash/comedy framing.
- Tide Exchange: mermaids, cute sea creatures, clams, pirates, treasure maps, treasure chests, reef comedy, "profit", "yield", "portfolio", "returns", "trade signal", "market-beating", "cashout", "sure", "due", "guaranteed", "income", "investment", or financial-solution framing.
- Crown Garden: princess/castle fantasy, fairy-tale nursery framing, cute flower faces, pastel nursery palette, mascot reactions, and "royal destiny" or rite-of-passage copy.
- PrizeMarks seed: guaranteed-prize implications, jackpot-style "Grand" framing without a reviewed model, sticker/badge collection styling, school-award framing, and prize certainty language.

## Required Disclaimer Notes

- Public copy must say "Concept math target: 96.20% RTP. DESIGN_TARGET_NOT_CERTIFIED" until certification exists.
- Do not say "certified", "approved", "market-ready", "operator-ready", "regulator-approved", "guaranteed", "must win", "due", "hot", "ready", "profit", "income", or "investment".
- Social/free-play copy must say entertainment-only where applicable and must not imply cash prizes, crypto, sweepstakes, deposits, wagering, redemptions, or real-money calls to action.
