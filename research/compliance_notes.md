# Compliance And Responsible-Gaming Notes

This project is concept-level research, not legal advice and not certification work.

## Standing Restrictions

- No real-money research.
- No account creation, deposits, bonuses, affiliate links, promo codes, VPN/offshore access, crypto casino research, or instructions on where to gamble.
- No feature-buy reliance in the core design.
- Avoid `jackpot`, `guaranteed`, `must-win`, `progressive`, or `networked` wording unless the prize system is defined and reviewable.
- All math is `DESIGN_TARGET_NOT_CERTIFIED`.

## Seed Compliance Sources

| Topic | Source URL | Tier | Observation Status | Retrieved Date | Project Use |
|---|---|---:|---|---|---|
| UK remote technical standards | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/3-remote-gambling-and-software-technical-standards | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-03 | Rules clarity, fairness, and remote game standards lens. |
| UK feature buy-in warning | https://www.gamblingcommission.gov.uk/news/article/games-warning-for-online-operators | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-03 | Feature buy should not be core to the design. |
| Under-18 appeal | https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-03 | Avoid childlike mascots, toy-like framing, youth culture, or nursery cues. |
| Sweden responsible gambling | https://www2.spelinspektionen.se/en/rules-and-regulation/eng-spelansvar-omsorgsplikt/ | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-03 | Responsible-gambling duty of care lens. |
| MGA player protection | https://www.mga.org.mt/licensee-hub/compliance/player-protection/ | T0 | REGULATOR_SOURCE_RESEARCHED | 2026-06-03 | Player protection lens. |

## Per-Game Checklist

- Adult-coded art direction.
- Clear rules and feature descriptions.
- No pressure copy or loss-chasing language.
- No celebration of losses disguised as meaningful wins.
- No reliance on feature buy.
- No ambiguous jackpot language.
- Demo/free-play observations labeled honestly.

## Round 1 Compliance Additions - 2026-06-03

Round 1 found no P0 compliance flaw, but consensus remains blocked by missing product-safety, age-appeal, and rules-audit artifacts.

## Default Regulated-Market Build Envelope

| Rule | Source URL | Tier | Observation Status | Why It Matters |
|---|---|---:|---|---|
| No Feature Buy, Bonus Buy, Win Exchange, ante-buy shortcut, or paid feature shortcut by default. | https://www.gamblingcommission.gov.uk/news/article/games-warning-for-online-operators | T0 | REGULATOR_SOURCE_RESEARCHED | UKGC warned operators about slot-style feature buy-in transparency and safety issues. |
| No autoplay, turbo, quick spin, slam stop, or multi-game play in UK-style regulated builds. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | T0 | REGULATOR_SOURCE_RESEARCHED | Responsible product design constraints affect interaction design and animation timing. |
| No celebratory audiovisual treatment for returns at or below stake in UK-style regulated builds. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | T0 | REGULATOR_SOURCE_RESEARCHED | Prevents losses or stake returns being presented as meaningful wins. |
| Rules must explain collect state, feature qualification, RTP/likelihood information, and current feature state where relevant. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | T0 | REGULATOR_SOURCE_RESEARCHED | All five concepts use collect, meter, respin, free-spin, or modifier states. |
| Play-for-free/demo builds must accurately represent corresponding rules and prize distribution unless clearly labeled as demonstration footage. | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | T0 | REGULATOR_SOURCE_RESEARCHED | Round 1 used research only and made no `DEMO_TESTED` claims; future demos need honest labeling. |
| Gambling should be framed as entertainment, not income. | https://www.mga.org.mt/licensee-hub/compliance/player-protection/ | T0 | REGULATOR_SOURCE_RESEARCHED | Tide Exchange must avoid profit, yield, portfolio, trade-signal, or income language. |

## Adult-Appeal Gate

ASA/CAP guidance reviewed in Round 1 covers gambling names, logos, thumbnails, screenshots, descriptions, cartoon-style graphics, fairy-tale elements, and free-play promotion. Source: https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html. Observation status: `REGULATOR_SOURCE_RESEARCHED`.

| Game | Must Avoid | Must Use Instead |
|---|---|---|
| Neon Harbor | Pirate treasure, cartoon docks, cute sea characters, toy buoy behavior. | Premium marina, rain-slick terminals, cargo lifts, adult nightlife. |
| Ember Station | Gods, titans, forge hammers, anvils, western rail, gold train, conductor, jackpot wheel. | Geothermal signal terminal, obsidian concourse, heat-routing UI, ceramic/brass machinery. |
| Moon Circuit | Toy cars, mascot drivers, adolescent street-racing tone, school/team motifs, arcade-kart language. | Rooftop night circuit, adult silhouettes, chrome infrastructure, timing pylons, premium motorsport lighting. |
| Tide Exchange | Mermaids, cute sea creatures, clams, pirate treasure, reef comedy, profit/yield/portfolio language. | Glass-dome exchange hall, pressure vaults, pearl-index keys, exchange bell, vault ledger. |
| Crown Garden | Fairy-tale castle, nursery palette, cute flower mascots, princess-coded copy, mascot reactions. | Rooftop gala, crown glasshouse, architectural vines, formal lighting, skyline. |

## Round 1 Recheck Compliance Additions - 2026-06-04

The 2026-06-04 compliance recheck found no P0 compliance flaw, but it elevated deployment and production acceptance into P1 proof gates whenever the series may be shown outside internal concept documents. No source was recorded as `DEMO_TESTED`.

| Gate | Source URL | Tier | Observation Status | Required Artifact |
|---|---|---:|---|---|
| Public asset age-appeal signoff | https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html; https://www.asa.org.uk/type/non_broadcast/code_section/16.html | T0 | REGULATOR_SOURCE_RESEARCHED | Per-game review for title, logo, lobby card, thumbnail, screenshot set, description, feature names, character age/tone, color/silhouette, and banned motifs. |
| Rules/RTP/current-state auditability | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning; https://www.agco.ca/sites/default/files/13-018.pdf; https://www.mga.org.mt/faqs/where-should-the-game-rules-for-online-games-be-displayed/ | T0 | REGULATOR_SOURCE_RESEARCHED / OFFICIAL_PDF_SHEET_RESEARCHED | Help-screen IA plus math sheet per game with RTP target, status, hit frequency, feature-entry band, max cap, meter thresholds, carry-over/reset, completion cycle, average value, and interaction-reserve dependency map. |
| Demo/free-play/social deployment | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games; https://www.mga.org.mt/licensee-hub/compliance/player-protection/; https://www.agco.ca/sites/default/files/14-010.pdf; https://support.google.com/googleplay/android-developer/answer/9877032?hl=en; https://developer.apple.com/app-store/review/guidelines/; https://www.playngo.com/social-casino | T0/T1/T2 | REGULATOR_SOURCE_RESEARCHED / OFFICIAL_PDF_SHEET_RESEARCHED / PARTNER_PAGE_RESEARCHED / OFFICIAL_PAGE_RESEARCHED | Deployment matrix for regulated real-money, demo/free-play, social casino, video promo, and app-store listing. Social/free-play must not imply cash prizes, crypto, sweeps, stakes, deposits, wagering, redemptions, or real-money CTAs. Edited or boosted demos must be labeled. |
| Production compliance acceptance | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design; https://www.gamblingcommission.gov.uk/news/article/games-warning-for-online-operators; https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-9-progressive-jackpot-systems | T0 | REGULATOR_SOURCE_RESEARCHED | Per-game release gate: no feature buy, bonus buy, ante shortcut, autoplay, turbo, quick spin, slam stop, multi-game play, false-win celebration, jackpot/progressive/must-win wording without reviewed jackpot model, or certification/approval/market-ready claims. |

## Tide Exchange Copy Lint

Tide Exchange has an extra copy-risk gate because "Exchange" can sound investment-like. Ban these terms in public copy, help screens, trailers, and feature names unless reviewed in context: `profit`, `yield`, `portfolio`, `returns`, `signal`, `trade`, `market-beating`, `cashout`, `sure`, `due`, and `guaranteed`.

## Round 1 Run-002 Compliance Additions - 2026-06-04

The run-002 compliance review found no P0 flaw, but it made responsible-gaming/session/legal UI reserve a distinct P1 proof gate for all portrait HUDs. No source was recorded as `DEMO_TESTED`.

| Gate | Source URL | Tier | Observation Status | Required Artifact |
|---|---|---:|---|---|
| Social/video/public asset enforcement | https://www.asa.org.uk/resource/enforcement-notice-gambling-ads-with-strong-appeal-to-under-18s.html; https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html; https://www.asa.org.uk/type/non_broadcast/code_section/16.html | T0 | REGULATOR_SOURCE_RESEARCHED | Adult-code signoff for title cards, thumbnails, screenshots, social posts, short videos, free-play promos, descriptions, and app-store metadata before external use. |
| Responsible-gaming/session/legal UI reserve | https://www.spelinspektionen.se/en/rules-and-regulation/eng-spelansvar-omsorgsplikt/; https://www.spelinspektionen.se/globalassets/dokument/engelska/guidelines-for-sifs-2022_3-and-for-chapters-1-and-4-of-lifs-2018_4-maj-2025.pdf; https://www.mga.org.mt/licensee-hub/compliance/player-protection/ | T0 | REGULATOR_SOURCE_RESEARCHED / OFFICIAL_PDF_SHEET_RESEARCHED | Portrait HUD reserve for game name, help/rules, responsible-gaming message/link, session/reality-check entry, balance/net-position/currency where required, limits, self-exclusion, and jurisdiction toggles. |
| One-click rules and operator help pack | https://www.mga.org.mt/faqs/where-should-the-game-rules-for-online-games-be-displayed/; https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning; https://www.agco.ca/sites/default/files/14-010.pdf | T0 | REGULATOR_SOURCE_RESEARCHED / OFFICIAL_PDF_SHEET_RESEARCHED | Help/rules pack for each game with RTP target/status, max-win cap, hit-frequency targets, feature-entry bands, meter trigger/steps/current state, prize table, and interaction-reserve dependency map. |
| Player-risk monitoring context | https://agco.ca/en/lottery-and-gaming/guidance-igaming-operators-identifying-and-supporting-players-risk-harm | T0 | REGULATOR_SOURCE_RESEARCHED | Operator deployment notes should reserve room for responsible-gambling monitoring/support requirements and avoid claims that the concept is market-ready or certified. |

## Run-002 Deployment Matrix Fields

| Deployment Surface | Required Notes |
|---|---|
| Regulated real-money | Licensing/geography assumptions, RTP/status disclosure, help/rules access, RG/session UI reserve, no feature buy by default, no unsupported certification claims. |
| Internal demo | Label as concept or simulation, disclose boosted feature frequency if used, avoid external marketing reuse without review. |
| Public demo/free-play | Rules and prize distribution must match the corresponding game unless clearly labeled as demonstration footage. |
| Social casino | No cash prizes, crypto, sweeps, stakes, deposits, wagering, redemptions, or real-money calls to action. |
| Video promo | Label edited, sped-up, or boosted demonstrations; do not imply normal feature frequency when footage is manipulated. |
| App-store listing | Licensing/geo/age controls where real-money applies; no misleading simulated-casino cross-promotion into unlicensed real-money gambling. |

## Round 1 Run-001 Compliance Additions - 2026-06-05

The 2026-06-05 Round 1 compliance review found no P0 flaw, but it kept public assets, social/content marketing, deployment separation, and production release gates as P1 blockers. No source was recorded as `DEMO_TESTED`.

| Gate | Source URL | Tier | Observation Status | Required Artifact |
|---|---|---:|---|---|
| Content marketing and external social gate | https://www.gamblingcommission.gov.uk/news/article/ai-powered-content-marketing-sweep-to-protect-children; https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html; https://www.asa.org.uk/type/non_broadcast/code_section/16.html | T0 | REGULATOR_SOURCE_RESEARCHED | Adult-code signoff for organic social posts, short videos, thumbnails, title cards, screenshots, app/store metadata, descriptions, and free-play copy before any external use. |
| Hard social/free-play lint | https://www.playngo.com/social-casino; https://support.google.com/googleplay/android-developer/answer/9877032?hl=en; https://developer.apple.com/app-store/review/guidelines/; https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | T0/T1/T2 | REGULATOR_SOURCE_RESEARCHED / OFFICIAL_PAGE_RESEARCHED / PARTNER_PAGE_RESEARCHED | Social/free-play materials must contain no cash prizes, crypto, sweepstakes, stakes, deposits, wagering, redemptions, real-money calls to action, or unlicensed/geographically unrestricted real-money app framing. |
| Release-gate enforcement | https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design; https://www.gamblingcommission.gov.uk/news/article/games-warning-for-online-operators; https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-9-progressive-jackpot-systems | T0 | REGULATOR_SOURCE_RESEARCHED | Per-game checklist must block feature buy/bonus buy/ante shortcut, autoplay, turbo, quick spin, slam stop, multi-game play, false-win celebration, unreviewed jackpot/progressive/must-win wording, and certification/market-ready claims. |
| Tide financial framing lint | https://www.mga.org.mt/licensee-hub/compliance/player-protection/; https://www.asa.org.uk/type/non_broadcast/code_section/16.html | T0 | REGULATOR_SOURCE_RESEARCHED | Tide Exchange copy lint must cover public copy, help screens, feature names, videos, social/free-play copy, and app-store metadata. |
