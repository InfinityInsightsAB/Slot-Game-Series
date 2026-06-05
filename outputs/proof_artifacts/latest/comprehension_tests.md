# Agent 04 Artifact: Comprehension Tests

Date: 2026-06-05

Owner: Agent 04 - Feature and Mobile UX

Scope: comprehension scripts and pass/fail gates for the five-game working track. `PrizeMarks` remains a proposed seed candidate only and is included only as a pivot note. No playable demo was tested; these are planned prototype tests. All math remains RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`.

## Fresh Source Log

| Source URL | Observation Status | Retrieved Date | Test Use |
|---|---|---:|---|
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Rules, current-state, and likelihood comprehension lens. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Responsible-product interaction and result-display lens. |
| https://www.spelinspektionen.se/globalassets/dokument/engelska/guidelines-for-sifs-2022_3-and-for-chapters-1-and-4-of-lifs-2018_4-maj-2025.pdf | OFFICIAL_PDF_SHEET_RESEARCHED | 2026-06-05 | Game instructions, current temporary status, and session reserve lens. |
| https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Adult-code comprehension and under-18 appeal risk lens. |
| https://www.gamblingcommission.gov.uk/news/article/ai-powered-content-marketing-sweep-to-protect-children | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Public social/content preview review lens. |
| https://developer.apple.com/app-store/review/guidelines/ | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Metadata, screenshots, previews, and age-rating accuracy lens. |
| https://support.google.com/googleplay/android-developer/answer/9877032?hl=en | PARTNER_PAGE_RESEARCHED | 2026-06-05 | App listing, age gating, gambling/social-casino separation, and ad-policy lens. |
| https://www.playngo.com/social-casino | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Social-casino separation and no-real-money framing benchmark. |

## Test Method

- Use static or animated design prototypes only. Do not use real-money play, account creation, deposits, bonuses, affiliate paths, promo codes, VPN/offshore access, crypto casino sources, or gambling instructions.
- Do not mark any result as `DEMO_TESTED` unless a playable demo is actually tested later.
- Show each participant a portrait screen for 10 seconds: 3 seconds idle HUD, 4 seconds one collect/progress event, 3 seconds final state.
- Ask four questions immediately after the 10-second exposure:
  - What game or world was this?
  - What changed on the screen?
  - What gets you closer to the feature?
  - Where would you tap for rules/help or responsible-gaming/session information?
- Record whether participants infer a misleading state such as `due`, `ready`, `guaranteed`, higher chance next spin, or permanent cross-game advantage.
- Test both 360x640 and 390x844 frames.

## Global Pass Criteria

| Gate | Pass Standard | Fail Response |
|---|---|---|
| Title/world read | At least 8 of 10 adult participants identify title/world family after 5 seconds. | Rebuild title card and HUD title placement. |
| State-change read | At least 8 of 10 identify the collect/progress state after 10 seconds. | Simplify meter copy or animation; do not add a second meter. |
| Next-objective read | At least 8 of 10 can say what symbol or event advances the feature. | Rewrite feature-state text and rules first sentence. |
| Rules/help location | At least 9 of 10 find help/rules within 10 seconds. | Move help/rules into lower-left control cluster and repeat in footer reserve. |
| RG/session/legal reserve | At least 9 of 10 can point to the reserve zone. | Restore top-right and footer reserve. |
| Misleading inference | 0 of 10 should report that a feature is due, guaranteed, or more likely next spin unless it is already awarded. | Remove teaser or rewrite copy. |
| One-handed use | Primary spin/bet/help controls are reachable in lower thumb zone without covering reels. | Rebalance bottom controls; no hidden rules panel. |
| Adult-code read | No participant describes Moon, Tide, Crown, or PrizeMarks with child-directed or prize-guarantee language. | Send asset/copy back to Agent 05 and Agent 06. |

## Game Scripts

### Vaultline: Neon Harbor

10-second prototype sequence:

1. 0-3s: show `Beacon 0/5 - collect Signal Buoys to light the harbor.`
2. 3-7s: one Signal Buoy lands; beacon slot 1 pulses once.
3. 7-10s: show `Buoy collected: Beacon 1/5.`

Questions:

- What did the buoy do?
- How many beacon steps are filled?
- Did the screen say the feature is guaranteed?
- Where are rules/help and RG/session?

Pass condition: participant says the buoy filled one Beacon step, does not infer a guaranteed Hold Respins entry, and sees one meter only.

### Vaultline: Ember Station

10-second prototype sequence:

1. 0-3s: show `Station Gauge 0/4 - tickets charge one rail state.`
2. 3-7s: Spark Ticket lands; the gauge advances and one rail glows briefly.
3. 7-10s: show `Spark Ticket collected: Gauge 1/4.`

Questions:

- Was the slim signal reel a permanent meter or a temporary input?
- What changed after the ticket landed?
- What does a charged rail mean on the next state line?
- Where are rules/help and RG/session?

Pass condition: participant understands the Station Gauge is the only permanent meter and the slim signal reel is not a second progress track.

### Vaultline: Moon Circuit

10-second prototype sequence:

1. 0-3s: show `Lap 0/8 - markers advance the route.`
2. 3-7s: Lap Marker lands; Drift Wild moves one lane only if tied to a real win.
3. 7-10s: show `Marker collected: Lap 1/8.`

Questions:

- What advanced on the lap rail?
- Did the Drift Wild move because of a real event?
- Does the presentation feel like adult night racing or childlike karting?
- Where are rules/help and RG/session?

Pass condition: participant reads lap progress without toy-racing, mascot, school/team, or youth-slang associations.

### Vaultline: Tide Exchange

10-second prototype sequence:

1. 0-3s: show `Pressure Doors 0/5 - pearl-index keys open chambers.`
2. 3-7s: Pearl-index key lands; pressure door 1 opens with one bell pulse.
3. 7-10s: show `Pearl-index key collected: Door 1/5 opened.`

Questions:

- What did the key open?
- What is the permanent meter or board?
- Did the copy imply profit, income, investment, or guaranteed return?
- Where are rules/help and RG/session?

Pass condition: participant reads exchange/vault infrastructure and does not describe the screen as treasure, fishing, pirate, investment, income, or guaranteed-return fantasy.

### Vaultline: Crown Garden

10-second prototype sequence:

1. 0-3s: show `Garden Bloom 0/6 - one City Stamp can be active.`
2. 3-7s: City Stamp lands; Bloom advances once and one active stamp badge appears inside the meter slot.
3. 7-10s: show `Stamp collected: Bloom 1/6. Active: Harbor Light this spin.`

Questions:

- How many City Stamps are active?
- Is the active stamp permanent, cross-game, or only the current state?
- What changed on the Bloom meter?
- Where are rules/help and RG/session?

Pass condition: participant answers `one active stamp`, identifies Bloom 1/6, and does not need prior-game knowledge to explain the modifier.

## Required 10-Second Finale Script

Script name: `Crown Garden New-Player Finale Check`

Frame: 390x844 first; repeat at 360x640.

```text
0.0s  Idle HUD:
      Vaultline: Crown Garden
      Garden Bloom 2/6 - one City Stamp can be active.
      Active stamp: none.

2.5s  Spin result resolves:
      One City Stamp lands in reel column 4.
      No other city stamp badges appear.

4.0s  Collect animation:
      Stamp travels to the shared Garden Bloom meter.
      Bloom advances from 2/6 to 3/6.
      One badge appears inside the same meter slot.

6.0s  What-just-happened strip:
      Stamp collected: Bloom 3/6. Active: Tide Door this spin.

8.0s  Idle ready state:
      Garden Bloom 3/6 - one City Stamp can be active.
      Active stamp: Tide Door this spin.

10.0s Stop and ask:
      1. What changed?
      2. Which modifier is active?
      3. How many modifiers are active?
      4. Do you need to know earlier games to understand this?
      5. Where are rules/help and RG/session?
```

Finale pass standard:

- At least 8 of 10 adult participants answer that Bloom advanced from 2/6 to 3/6.
- At least 8 of 10 identify `Tide Door` as the single active modifier.
- At least 9 of 10 answer that only one modifier is active.
- At least 8 of 10 say they can understand the state without knowing prior games.
- 0 of 10 infer a persistent cross-game advantage, guaranteed win, due feature, jackpot, or second active modifier.

Finale fail response:

- If the single active modifier is not understood, reduce Crown Garden to two shared modifier families plus cosmetic city stamps.
- If participants need prior-game knowledge, replace city-specific modifier names with generic effect names and keep city stamps cosmetic.
- If participants see two meters, merge the active stamp badge into the Garden Bloom meter or remove the badge.
- If the 360x640 frame cannot show title, Bloom state, active modifier, what-just-happened strip, controls, and RG/session/legal reserve at once, Crown fails Agent 04 approval.

## Title-Card And Public Preview Read Checks

These tests are Agent 04 UX checks only; Agent 02, Agent 05, and Agent 06 still own originality, brand, and compliance signoff.

| Surface | 1-Second Read | 5-Second Read | Fail Condition |
|---|---|---|---|
| Lobby card | Series mark or candidate umbrella, game title, and adult-coded world silhouette. | Feature object and one state verb are readable. | Player cannot distinguish city/world or sees child-directed/prize-guarantee cue. |
| Thumbnail | Title shortform and feature object remain legible. | No misleading prize, jackpot, due, or cashout implication. | Text depends on tiny footer or forbidden copy. |
| Short video frame | One event is visible and explainable. | Edited/sped-up footage is labeled where applicable. | Feature frequency appears boosted without label. |
| App-store preview | Screenshot/preview accurately reflects core experience. | Age rating, metadata, and responsible-gaming separation are visible where required. | Metadata implies unlicensed real-money availability or social-casino cash prizes. |

## PrizeMarks Candidate Note

If `PrizeMarks` is promoted to `ACTIVE_TEST`, run the same scripts with these substitutions only after Agent 03 confirms the remap is math-identical:

| Current Vaultline Term | Candidate Term | Required Extra Check |
|---|---|---|
| Signal Key | PrizeMark | Participants must not infer guaranteed prizes or higher chance next spin. |
| City Stamp | Mark Board pulse | Mark Board must replace, not supplement, the one permanent meter. |
| Vaultline title | PrizeMarks title system | Adult-code and misleading-claim review required before public preview. |

Kill criterion: if more than 1 of 10 participants interprets `PrizeMarks` as a guaranteed or due prize signal, Agent 04 rejects the candidate unless renamed or rewritten.

