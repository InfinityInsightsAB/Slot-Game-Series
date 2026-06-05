# Agent 04 Artifact: Portrait HUD Wireframes

Date: 2026-06-05

Owner: Agent 04 - Feature and Mobile UX

Scope: incumbent working track `Vaultline: The Five Signal Cities`. `PrizeMarks` is present only as a `PROPOSED` seed candidate in `outputs/candidate_register.md`; it is not treated as locked or as an active HUD target until promoted to `ACTIVE_TEST`. No playable demo was tested, and no `DEMO_TESTED` claim is made. All math remains RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`.

## Fresh Source Log

| Source URL | Observation Status | Retrieved Date | UX Use |
|---|---|---:|---|
| https://www.hacksawgaming.com/games/slots | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Vertical-screen mobile slot presentation benchmark. |
| https://igaming.lnw.com/systems/ | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Mobile framework, configurable compliance, lobby/distribution readiness. |
| https://igaming.lnw.com/portfolio/ | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Operator metadata fields such as channel, RTP, max exposure, min/max bet, and volatility. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Rules, likelihood, feature-state, and restricted-display clarity lens. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Slot cycle, speed-up control, simultaneous play, and false-win treatment lens. |
| https://www.spelinspektionen.se/globalassets/dokument/engelska/guidelines-for-sifs-2022_3-and-for-chapters-1-and-4-of-lifs-2018_4-maj-2025.pdf | OFFICIAL_PDF_SHEET_RESEARCHED | 2026-06-05 | Game instructions, temporary game-status display, and session/responsible-gaming reserve lens. |
| https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Public asset adult-code review for names, thumbnails, screenshots, and style. |
| https://www.gamblingcommission.gov.uk/news/article/ai-powered-content-marketing-sweep-to-protect-children | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Social, thumbnail, short-video, and app metadata review gate. |

## Acceptance Criteria

- Every active game has a 360x640 and 390x844 portrait proof using the shared slot map below.
- The reel frame is the largest visual area and remains visible without scrolling.
- Only one permanent meter or board is visible per game. Transient overlays are allowed only during feature transitions and must resolve back to the shared meter slot.
- Spin, bet, win, help/rules, responsible-gaming/session, balance, game name, and legal reserve are visible without hiding feature-state text.
- Primary spin and bet controls stay in the lower thumb zone. Help/rules and RG/session links remain reachable but visually secondary.
- Feature-state text names the current state, the count or active modifier, and the next player-facing objective in one line.
- The what-just-happened strip explains the last collect or modifier without implying that the next spin is due, ready, guaranteed, or improved outside the documented state.
- Returns at or below stake use plain result display only; no win-style celebration is allocated to those outcomes under the UK-style responsible-product envelope.
- PrizeMarks, if later promoted, may reuse these layout slots only as a label/object remap. Any extra Mark Board or prize-language UI resets Agent 03 and Agent 06 proof.

## Shared 360x640 Slot Map

```text
0-28     game name left | balance middle | session/RG/legal compact right
28-58    feature-state text, single line with wrap reserve
58-104   one permanent meter/board slot, full width, no side meter
104-414  reel frame and collect-symbol landing area
414-454  what-just-happened strip and latest result text
454-494  win display left | bet stepper right
494-610  lower thumb controls: spin center/right, menu/help/rules left
610-640  legal/RG/session reserve, jurisdiction text, version/RTP target label
```

## Shared 390x844 Slot Map

```text
0-36     game name left | balance middle | session/RG/legal compact right
36-76    feature-state text, one line plus overflow reserve
76-134   one permanent meter/board slot, full width, no side meter
134-614  reel frame and collect-symbol landing area
614-660  what-just-happened strip and latest result text
660-716  win display left | bet stepper right
716-806  lower thumb controls: spin center/right, menu/help/rules left
806-844  legal/RG/session reserve, jurisdiction text, version/RTP target label
```

## Shared Placement Rules

| HUD Element | 360x640 Placement | 390x844 Placement | Acceptance |
|---|---|---|---|
| Game name | Top-left, max two short text rows if needed | Top-left, max two short text rows if needed | Always visible; no logo-only state. |
| Balance/currency | Top center | Top center | Reserve exists; actual jurisdiction formatting is operator-specific. |
| Session/RG/legal | Top-right compact plus footer reserve | Top-right compact plus footer reserve | Must not be displaced by feature messaging. |
| Help/rules | Bottom-left icon+label pair | Bottom-left icon+label pair | One tap from base game; rules include current feature state. |
| Win display | Lower result row, left | Lower result row, left | Plain display for returns at or below stake. |
| Bet controls | Lower result row, right | Lower result row, right | Stepper only; no ante/feature-buy shortcut. |
| Spin | Lower thumb zone, center/right | Lower thumb zone, center/right | No autoplay, turbo, quick-spin, slam-stop, or held-button repeat in UK-style builds. |
| Meter/board | Above reels, full-width thin band | Above reels, full-width thin band | One permanent state object only. |
| What-just-happened | Directly below reels | Directly below reels | Explains the last visible event in under 70 characters. |

## Game Fill Maps

### Vaultline: Neon Harbor

| Slot | 360x640 Text Wireframe | 390x844 Text Wireframe |
|---|---|---|
| Top reserve | `Vaultline: Neon Harbor` | `Vaultline: Neon Harbor` |
| Feature-state | `Beacon 0/5 - collect Signal Buoys to light the harbor.` | `Beacon 0/5 - collect Signal Buoys to light the harbor.` |
| Meter/board | `Harbor Beacon: [ ] [ ] [ ] [ ] [ ]` | `Harbor Beacon: [ ] [ ] [ ] [ ] [ ]` |
| Reel frame | `5x4 ways reels; Signal Buoy and Signal Key readable at 44px+ symbol target.` | `5x4 ways reels; extra vertical breathing room for Signal Key scatter callout.` |
| What-just-happened | `Buoy collected: Beacon 1/5.` / `No collect: Beacon stays 0/5.` | `Buoy collected: Beacon 1/5. Hold status unchanged.` |
| Win/bet | `WIN 0.00 | BET - 1.00 +` | `WIN 0.00 | BET - 1.00 +` |
| Controls | `Help | Rules | Spin` | `Help | Rules | Spin` |
| Footer reserve | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` |

Acceptance note: Neon is approved for HUD shape only if the Beacon state machine reconciles the current 1-in-80 Buoy cadence with the 1-in-145 Hold Respins row or declares separate trigger paths.

### Vaultline: Ember Station

| Slot | 360x640 Text Wireframe | 390x844 Text Wireframe |
|---|---|---|
| Top reserve | `Vaultline: Ember Station` | `Vaultline: Ember Station` |
| Feature-state | `Gauge 0/4 - tickets charge one rail state.` | `Station Gauge 0/4 - tickets charge one rail state.` |
| Meter/board | `Station Gauge: [ ] [ ] [ ] [ ]` | `Station Gauge: [ ] [ ] [ ] [ ]` |
| Reel frame | `5x3 reels plus slim signal-reel overlay only during input moments.` | `5x3 reels; slim signal reel is narrow input strip, not a second meter.` |
| What-just-happened | `Ticket collected: Gauge 1/4.` / `Charged rail used this spin.` | `Ticket collected: Gauge 1/4. One rail may charge next.` |
| Win/bet | `WIN 0.00 | BET - 1.00 +` | `WIN 0.00 | BET - 1.00 +` |
| Controls | `Help | Rules | Spin` | `Help | Rules | Spin` |
| Footer reserve | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` |

Acceptance note: the slim signal reel must disappear or collapse after resolving. If it remains as a second progress object, Ember fails the one-meter gate.

### Vaultline: Moon Circuit

| Slot | 360x640 Text Wireframe | 390x844 Text Wireframe |
|---|---|---|
| Top reserve | `Vaultline: Moon Circuit` | `Vaultline: Moon Circuit` |
| Feature-state | `Lap 0/8 - markers advance the route.` | `Lap 0/8 - markers advance the route; Drift Wild moves after wins.` |
| Meter/board | `Circuit Lap Rail: 0 1 2 3 4 5 6 7 8` | `Circuit Lap Rail: 0 1 2 3 4 5 6 7 8` |
| Reel frame | `5x4 ways reels; Drift Wild path arrow shown only after a real move.` | `5x4 ways reels; rooftop timing pylons frame adult-coded route.` |
| What-just-happened | `Marker collected: Lap 1/8.` / `Drift Wild moved one lane.` | `Marker collected: Lap 1/8. Drift path updated.` |
| Win/bet | `WIN 0.00 | BET - 1.00 +` | `WIN 0.00 | BET - 1.00 +` |
| Controls | `Help | Rules | Spin` | `Help | Rules | Spin` |
| Footer reserve | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` |

Acceptance note: racing prompts must stay adult-coded and informational. No mascot reactions, toy-car copy, school/team cues, or pressure-to-race prompts.

### Vaultline: Tide Exchange

| Slot | 360x640 Text Wireframe | 390x844 Text Wireframe |
|---|---|---|
| Top reserve | `Vaultline: Tide Exchange` | `Vaultline: Tide Exchange` |
| Feature-state | `Doors 0/5 - pearl-index keys open chambers.` | `Pressure Doors 0/5 - pearl-index keys open chambers.` |
| Meter/board | `Pressure Door Board: [ ] [ ] [ ] [ ] [ ]` | `Pressure Door Board: [ ] [ ] [ ] [ ] [ ]` |
| Reel frame | `6x4 ways reels; exchange bell, pressure door, ledger, ticker rail symbols.` | `6x4 ways reels; glass-dome market hall stays visible behind reels.` |
| What-just-happened | `Pearl-index key: Door 1/5 opened.` | `Pearl-index key collected: Door 1/5 opened.` |
| Win/bet | `WIN 0.00 | BET - 1.00 +` | `WIN 0.00 | BET - 1.00 +` |
| Controls | `Help | Rules | Spin` | `Help | Rules | Spin` |
| Footer reserve | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` |

Acceptance note: the HUD must read as exchange/vault infrastructure, not treasure, fishing, or cute sea-life. Banned copy includes profit, yield, portfolio, returns, trade signal, market-beating, cashout, due, guaranteed, income, investment, and financial-solution framing unless reviewed in context.

### Vaultline: Crown Garden

| Slot | 360x640 Text Wireframe | 390x844 Text Wireframe |
|---|---|---|
| Top reserve | `Vaultline: Crown Garden` | `Vaultline: Crown Garden` |
| Feature-state | `Bloom 0/6 - one City Stamp can be active.` | `Garden Bloom 0/6 - one City Stamp can be active.` |
| Meter/board | `Garden Bloom: [ ] [ ] [ ] [ ] [ ] [ ]` | `Garden Bloom: [ ] [ ] [ ] [ ] [ ] [ ]` |
| Reel frame | `6x4 ways reels; active stamp badge appears inside meter slot only.` | `6x4 ways reels; active stamp badge never creates a second side meter.` |
| What-just-happened | `Stamp collected: Bloom 1/6. Active: none.` | `Stamp collected: Bloom 1/6. Active stamp shown above reels.` |
| Win/bet | `WIN 0.00 | BET - 1.00 +` | `WIN 0.00 | BET - 1.00 +` |
| Controls | `Help | Rules | Spin` | `Help | Rules | Spin` |
| Footer reserve | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` | `RTP target 96.20% - DESIGN_TARGET_NOT_CERTIFIED - RG/session` |

Acceptance note: Crown fails if two city modifiers are simultaneously active, if any modifier needs more than one help sentence, or if the cameo badge leaves the shared meter slot.

## Candidate-Neutral HUD Rule

If `PrizeMarks` is promoted to `ACTIVE_TEST`, HUD reuse is allowed only as follows:

| Candidate Change | HUD Reuse Rule | Reset Trigger |
|---|---|---|
| `Vaultline` title remapped to `PrizeMarks` title only | Preserve geometry, reel area, control slots, RG/session/legal reserve, and one permanent meter slot. | Any new prize board, persistent Mark Board, side meter, jackpot/prize meter, or extra CTA. |
| `Signal Key` renamed to `PrizeMark` with unchanged state machine | Replace labels, what-just-happened copy, title-card tests, and adult-code checks. Preserve RTP rows only if Agent 03 confirms no cycle/value change. | Any implication of guaranteed prizes, persistent advantage, due status, or higher chance from the label. |
| Shared object changes behavior | Reset HUD, pacing, RTP dependency map, meter state machine, title cards, adult-code, and deployment matrix. | Any new trigger, threshold, carry-over, or prize-language interaction. |

