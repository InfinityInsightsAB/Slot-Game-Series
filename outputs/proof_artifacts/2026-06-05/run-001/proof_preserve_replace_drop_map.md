# Agent 04 Artifact: Proof Preserve/Replace/Drop Map

Date: 2026-06-05

Owner: Agent 04 - Feature and Mobile UX

Scope: candidate-neutral proof reuse map for the five-game series. Incumbent `Vaultline` is the current working track only. `PrizeMarks` is a `PROPOSED` seed candidate only. No candidate is locked by consensus. All math remains RTP target `96.20%` and `DESIGN_TARGET_NOT_CERTIFIED`.

## Fresh Source Log

| Source URL | Observation Status | Retrieved Date | Preserve/Reset Use |
|---|---|---:|---|
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Rules, likelihood, and current-state proof cannot be preserved if mechanics change. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-6-result-determination-for-play-for-free-games | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Demo/free-play and edited/boosted preview proof resets when rules or probabilities change. |
| https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | UX proof must preserve no speed-up controls, individual cycle commitment, and no false-win celebration. |
| https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Names, characters, thumbnails, screenshots, and public asset adult-code checks reset after naming/theme changes. |
| https://www.gamblingcommission.gov.uk/news/article/ai-powered-content-marketing-sweep-to-protect-children | REGULATOR_SOURCE_RESEARCHED | 2026-06-05 | Social/content-marketing proof resets after public-facing title, thumbnail, or metadata changes. |
| https://support.google.com/googleplay/android-developer/answer/9877032?hl=en | PARTNER_PAGE_RESEARCHED | 2026-06-05 | App distribution, age gating, licensing, social-casino, and ad separation proof. |
| https://developer.apple.com/app-store/review/guidelines/ | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Accurate metadata, screenshots, previews, age rating, and review-readiness proof. |
| https://www.playngo.com/social-casino | OFFICIAL_PAGE_RESEARCHED | 2026-06-05 | Social-casino separation and no-real-money positioning benchmark. |
| https://igaming.lnw.com/portfolio/ | PARTNER_PAGE_RESEARCHED | 2026-06-05 | Operator-facing fields that must be refreshed after math or deployment pivots. |

## Acceptance Criteria

- Every pivot must be classified before any artifact is reused: `name_only`, `theme_reskin`, `shared_object_rename`, `mechanic_pivot`, `layout_math_pivot`, or `finale_stack_change`.
- Every pivot must state `old -> new`, reason, affected artifacts, source URLs/status labels, compliance risk, RTP impact, math proof status, and kill criteria.
- No pivot may preserve the 96.20% RTP rows unless Agent 03 confirms cycles, trigger rates, thresholds, feature values, interaction reserves, max exposure, and caps are unchanged.
- No pivot may preserve adult-code proof if public names, symbols, thumbnails, screenshots, descriptions, app metadata, or social/video frames change.
- No pivot may preserve deployment proof if demo/free-play rules, preview footage, social-casino framing, or app-store metadata changes.
- PrizeMarks may be tested only as a candidate. It cannot be treated as a locked replacement, and its prize-language risk must be reviewed before promotion.

## Pivot Classification

| Pivot Type | Definition | Default Agent 04 Stance |
|---|---|---|
| `name_only` | Title text changes; mechanics, layout, state machine, cycles, reserves, caps, and values do not change. | Preserve HUD geometry and RTP rows after Agent 03 confirmation; replace title-card and adult-code tests. |
| `theme_reskin` | World/art/copy changes while layout and math remain unchanged. | Preserve core control layout; replace HUD fills, title cards, adult-code, deployment previews, and comprehension scripts. |
| `shared_object_rename` | `Signal Key` becomes another shared object but behavior remains identical. | Preserve state geometry only if thresholds and values are unchanged; replace copy, rules, title cards, and adult-code. |
| `mechanic_pivot` | Trigger, meter, respin, free-spin, modifier, or collect behavior changes. | Reset HUD, pacing, RTP dependency map, state machine, rules, comprehension, and deployment proof. |
| `layout_math_pivot` | Reel grid, lines/ways, symbol size, hit rate, max exposure, or RTP split changes. | Reset all Agent 04 and Agent 03 artifacts. |
| `finale_stack_change` | Crown Garden changes modifier count, active state, value source, or cameo timing. | Reset Crown HUD, pacing, state machine, comprehension, RTP dependency, and production scope proof. |

## Preserve/Replace/Drop Matrix

Legend: `PRESERVE` means no content change except date/source refresh; `REPLACE` means rebuild that artifact; `RESET` means proof is invalid until Agent 03/06 dependencies are redone; `DROP` means remove the old artifact row because it no longer maps to the candidate.

| Artifact Area | `name_only` | `theme_reskin` | `shared_object_rename` | `mechanic_pivot` | `layout_math_pivot` | `finale_stack_change` |
|---|---|---|---|---|---|---|
| HUD slots | PRESERVE geometry; replace labels | PRESERVE geometry; replace fills/assets | PRESERVE only if object uses same slot | RESET | RESET | RESET Crown only unless shared UI changes |
| Shared meter/board placement | PRESERVE | PRESERVE if still one meter | PRESERVE if new object replaces old meter | RESET | RESET | RESET Crown meter/cameo slot |
| Pacing rows | PRESERVE values only if cycles unchanged | REPLACE theme-specific teaser rows | REPLACE copy; preserve values only with Agent 03 confirmation | RESET | RESET | RESET Crown rows |
| RTP rows | PRESERVE only with Agent 03 `NAME_ONLY_REMAP` | PRESERVE only if no math inputs change | PRESERVE only if behavior unchanged | RESET | RESET | RESET Crown rows |
| Meter state machines | PRESERVE IDs and counts | REPLACE labels and visual states | REPLACE labels; preserve counts only if unchanged | RESET | RESET | RESET Crown machine |
| Title-card tests | REPLACE | REPLACE | REPLACE | REPLACE | REPLACE | REPLACE Crown plus finale card |
| Adult-code checks | REPLACE | REPLACE | REPLACE | REPLACE | REPLACE | REPLACE |
| Deployment matrices | REPLACE public metadata and preview rows | REPLACE screenshots/video/social/app rows | REPLACE copy, rules, and metadata rows | RESET | RESET | RESET affected game and series preview |
| Comprehension scripts | REPLACE title/object words | REPLACE theme language | REPLACE shared-object wording | RESET | RESET | RESET Crown script |
| Production acceptance | PRESERVE controls/legal reserve; update names | REPLACE art/copy scope | REPLACE copy/rules | RESET | RESET | RESET Crown scope |

## Current Candidate Reuse Decisions

| Candidate | Current Status | Agent 04 Reuse Classification | Preserve | Replace | Reset/Drop |
|---|---|---|---|---|---|
| `incumbent-vaultline-2026-06-05` | WORKING_TRACK | Current proof target | Shared HUD geometry, one-meter rule, RG/session/legal reserve, 96.20% target status. | Missing HUD fills, pacing rows, state text, what-just-happened copy, Crown comprehension script. | Consensus approval remains blocked until P1 proof artifacts pass. |
| `seed-prizemarks-2026-06-05` | PROPOSED | Not active; possible `shared_object_rename` only if behavior unchanged | May preserve geometry and RTP rows only after Agent 03 confirms exact unchanged cycles/values. | Title-card tests, adult-code review, rules copy, what-just-happened copy, deployment metadata, app/social copy. | Reset if `PrizeMark` adds prize board, guaranteed-prize implication, new threshold, new value source, new feature, or extra meter. |

## Artifact-Specific Guardrails After Any Pivot

### HUD Slots

- Preserve spin, bet, win, help/rules, balance, game name, RG/session/legal reserve, and footer placement unless the new layout physically cannot fit at 360x640.
- Replace all feature-state and what-just-happened copy after any name, object, theme, or mechanic change.
- Drop any side meter or secondary board unless Agent 03 proves math need and Agent 06 approves rules clarity.

### Pacing Rows

- Preserve base hit frequency and meaningful-hit targets only if the base math and symbol distribution are unchanged.
- Replace teaser rows after theme changes because teaser symbols and adult-code risk change.
- Reset dry-spell targets after any feature frequency, free-spin frequency, or meter completion change.

### RTP Rows

- Preserve the total target `96.20%` and status `DESIGN_TARGET_NOT_CERTIFIED` in all cases.
- Preserve individual rows only for verified `name_only` remaps.
- Reset interaction reserves if a shared object, modifier, reel layout, free-spin rule, or collect state changes.

### Meter State Machines

- Preserve state counts and reset/carry-over rules only if the object rename is behavior-identical.
- Replace player-facing state names and rules copy after any naming/theme pivot.
- Reset if Crown gains more than one active modifier or if Ember keeps the slim signal reel as a second persistent meter.

### Title-Card Tests

- Replace after every naming, theme, shared-object, or public-asset change.
- Test 1-second and 5-second reads for title, city/world, feature object, series mark, adult-code risk, and no misleading prize/jackpot implication.

### Adult-Code Checks

- Replace after every public-facing name, art, thumbnail, screenshot, symbol, description, social post, short video, or app metadata change.
- Moon Circuit, Tide Exchange, Crown Garden, and PrizeMarks require explicit review before external use.

### Deployment Matrices

- Replace after any mechanic, copy, title, thumbnail, app listing, video, social/free-play, or public demo change.
- Reset if any build uses boosted feature frequency, edited/sped-up footage, social-casino framing, app-store distribution, or operator lobby metadata without labeling and separate signoff.

## Kill Criteria For Agent 04 Approval

- More than one permanent meter appears in any base-game HUD.
- The 360x640 layout hides rules/help, game name, win/bet, spin, current state, or RG/session/legal reserve.
- A candidate relies on a catchier name while preserving unresolved math, pacing, adult-code, or deployment blockers.
- Crown Garden needs prior-game knowledge to understand the active modifier in 10 seconds.
- PrizeMarks introduces guaranteed-prize, due, ready, jackpot, persistent advantage, or prize-board implications.
- A pivot claims `name_only` while changing any cycle, trigger, threshold, value, layout, or feature interaction.

