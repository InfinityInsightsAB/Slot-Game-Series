# Daily Coordinator Automation Prompt

Use `$slot-series-lab`.

Run the Slot Series Lab daily review in the current project. Do not use real-money gambling research. Do not create accounts, deposits, bonuses, affiliate links, promo codes, VPN/offshore access, crypto casino research, or instructions on where to gamble.

## Required Workflow

1. Read `AGENTS.md`, `project_state.yml`, `docs/human/main_series.tex`, `outputs/latest_status.md`, `outputs/unresolved_flaws.md`, all six profiles, all six memory files, and the report/flaw templates.
2. Run `python scripts/new_daily_run.py` to create today's run folder.
3. Round 1: spawn six agents in parallel, one per role. Require fresh research before analysis. Each agent must review the whole series and produce a report using `agents/templates/agent_report_template.md`.
4. Merge evidence-backed improvements into research notes and owner-facing LaTeX docs. Keep every game at 96.20% RTP target and `DESIGN_TARGET_NOT_CERTIFIED`.
5. Round 2: spawn six agents again for cold adversarial audit of the revised version. Require fresh source checking. Agents must find only legitimate flaws.
6. Update agent memories only from each corresponding agent's proposed memory update.
7. Update `outputs/latest_status.md`, `outputs/unresolved_flaws.md`, `outputs/consensus_status.md`, `docs/human/consensus_report.tex`, and `docs/human/daily_journal.tex`.
8. Run `python scripts/compile_pdfs.py`.
9. Run `python scripts/check_consensus.py`.

## Coordinator Brief: PrizeMarks

Copy this as the new coordinator brief.

### Global Instruction To All Agents

The old series direction is rejected. Do not continue with `Vaultline`, `The Five Signal Cities`, `Neon Harbor`, `Ember Station`, `Moon Circuit`, `Tide Exchange`, or `Crown Garden` except as negative reference material.

The new candidate series is:

# PRIZEMARKS

The five titles are:

1. `Flash Drop: PrizeMarks`
2. `Heat Lock: PrizeMarks`
3. `Shift Burst: PrizeMarks`
4. `Prism Stack: PrizeMarks`
5. `Grand Mark: PrizeMarks`

Shared object: `PrizeMark`.

Shared rule: `PrizeMark lands -> Mark Board pulses -> one state advances -> feature changes`.

Naming architecture: `[Short commercial game title]: PrizeMarks`.

Connection style: clear story arc, no real cross-game gambling dependency.

Tone: broad-market adult, friendly but not childlike.

Commercial priority: lobby readability first, originality second, lore third.

Volatility: hide from brand; keep math design mostly Low to Medium unless all six agents approve otherwise.

Research rule: all factual claims about existing games, providers, mechanics, regulations, markets, or naming conflicts require source URLs.

Safety rule: public research, demo/free-play observation, and official pages only. No real-money play, deposits, account creation, affiliate links, promo-code paths, VPN/offshore access, or gambling instructions.

All agents must attack the idea adversarially before approving it. Consensus is allowed only if no P0/P1 blocker remains.

### Agent 01: Market And Player Demand

Your job is to prove whether `PrizeMarks` is commercially stronger than the old direction.

Research and test:

1. Whether `PrizeMarks` is instantly understandable from a lobby card.
2. Whether the five titles read quickly at small size.
3. Whether `PrizeMark` feels like a collectible object, not abstract lore.
4. Whether the suffix structure works better than a prefix.
5. Whether the series can stand beside commercial franchise naming patterns without copying them.
6. Whether the words `Flash`, `Heat`, `Shift`, `Prism`, and `Grand` create a clear escalation curve.

Required outputs:

- A lobby-readability score for each title.
- A 1-second comprehension test: what does the player think the game is about?
- A competitor-overlap table against major slot naming families.
- A recommendation on whether `PrizeMarks` is stronger than `Vaultline`.
- One kill criterion: what evidence would make you reject the name?

You may not approve unless the title system is visibly stronger in a crowded mobile lobby.

### Agent 02: Originality And Series Identity

Your job is to make `PrizeMarks` ownable as a series identity.

Research and test:

1. Exact and near-exact naming conflicts for `PrizeMarks`, `PrizeMark`, and the five full titles.
2. Whether `PrizeMarks` is too generic, too promotional, or still distinctive enough.
3. Whether the Mark object can carry the series without mascots, mythology, treasure, fruit, gems, trains, or dark shock.
4. Whether every game has a distinct Mark silhouette.
5. Whether the final game naturally combines the previous four.

Required outputs:

- A name-risk table: exact match, near match, casino/slot match, non-casino match, trademark/domain concern.
- A visual identity sheet description for the five Marks.
- A "same but different" matrix proving each game belongs to the series but has its own identity.
- A rejection list of forbidden cues: `Vaultline`, `Signal` in title, city network, treasure chest, pirate, cute animal, god, train, fruit, gem, streamer-horror shock.
- One improved version of the title system only if `PrizeMarks` fails a real evidence-backed test.

You may not approve merely because the name sounds good. It must survive conflict and originality checks.

### Agent 03: Math And Volatility Modeler

Your job is to make the `PrizeMark` grammar mathematically clean.

The shared mechanic must be simple:

`PrizeMark lands -> Mark Board pulses -> one state advances -> feature changes`.

Research and test:

1. Whether each game can support one visible Mark meter without creating unresolved dependency math.
2. Whether the Mark collection rate, feature-entry rate, dry-spell profile, and RTP allocation can remain Low to Medium volatility.
3. Whether Game 5 can combine previous Marks without uncontrolled feature stacking.
4. Whether the concept can keep the 96.20% RTP design target as `DESIGN_TARGET_NOT_CERTIFIED`.
5. Whether `PrizeMark` language risks implying guaranteed prize value.

Required outputs for each game:

- RTP concept table totaling 96.20%.
- Overall hit-frequency target.
- Base hit-frequency target.
- Meaningful-hit target.
- PrizeMark appearance frequency.
- Expected Mark Board completion cycle.
- Feature-entry band.
- Dry-spell target.
- 95th and 99th percentile feature outcome targets.
- Max-win band.
- Max exposure.
- Dependency map.
- Simulation acceptance criteria.

Special instruction for `Grand Mark: PrizeMarks`:

Only one prior Mark modifier may be active at a time in normal play. The finale bonus may combine Marks only through a bounded matrix with capped outcomes and clear help-screen text.

You may not approve until every Mark meter has clean math meaning.

### Agent 04: Feature And Mobile UX

Your job is to make `PrizeMarks` playable and readable on mobile.

Research and test:

1. Whether the Mark Board fits portrait layouts at 360x640 and 390x844.
2. Whether each game can show the Mark, current state, spin/bet controls, win display, help/rules, and legal/session reserve without clutter.
3. Whether the shared Mark animation is recognizable but short enough.
4. Whether each title has one dominant feature verb: Drop, Lock, Burst, Stack, Grand.
5. Whether Game 5 is understandable in ten seconds.

Required outputs:

- Portrait HUD wireframe requirements for all five games.
- Lobby-card requirements for all five games.
- Animation budget per Mark event.
- Feature-state text examples.
- Help/rules entry placement.
- "What just happened?" feedback copy after each Mark collection.
- A 10-second comprehension script for `Grand Mark: PrizeMarks`.

UX rule:

No game may have more than one permanent meter unless Agent 03 proves it and Agent 06 approves the rules clarity.

You may not approve if the Mark Board is readable only in a design document but not on a phone.

### Agent 05: Theme, Art, Brand, And Story

Your job is to make `PrizeMarks` memorable without drifting into banned themes.

Build the new art/story bible around five adult-coded Mark environments:

1. `Flash Drop` - electric marquee, light drop wall, chrome signage, night energy.
2. `Heat Lock` - heat chamber, industrial glow, locked reels, pressure gauges, no trains or forge mythology.
3. `Shift Burst` - kinetic control deck, moving frames, pulse panels, no toy racing or youth cues.
4. `Prism Stack` - glass, mirrors, chrome, art-deco reflections, no gems/crystals/treasure.
5. `Grand Mark` - final Mark board, premium stage, all four previous Marks return in a controlled finale.

Required outputs:

- Logo concept for `PrizeMarks`.
- Five Mark silhouettes.
- Five title-card concepts.
- Five palette descriptions.
- Five symbol-set rules.
- Five "next Mark" teaser moments.
- A final-game cameo matrix showing exactly how prior Marks return.
- Adult-code review notes for every title and visual cue.

Story rule:

Every game must end, in its feature outro or attract loop, by teasing the next Mark. The tease must be narrative/visual only and must not imply better odds, guaranteed rewards, or cross-game advantage.

You may not approve if the series needs a paragraph of lore to make sense.

### Agent 06: Compliance And Operator Risk

Your job is to kill or approve `PrizeMarks` from a regulated-market and operator-packaging standpoint.

Research and test:

1. Whether `PrizeMarks` or `PrizeMark` could imply guaranteed prizes.
2. Whether every rules/help page clearly explains Mark collection, state changes, feature triggers, RTP target, and game independence.
3. Whether the story connection could be mistaken for cross-game progression, jackpot pooling, or persistent player advantage.
4. Whether any title/card/art cue risks strong appeal to under-18s.
5. Whether all marketing avoids `due`, `ready`, `guaranteed`, `profit`, `cashout`, `investment`, `hot streak`, and similar claims.
6. Whether regulated, demo/free-play, social casino, video promo, and app-store variants are separated.

Required outputs:

- Compliance risk register.
- Title/name risk assessment.
- Under-18 appeal assessment.
- Rules clarity checklist.
- Demo/free-play separation matrix.
- Operator deployment matrix.
- Jurisdiction-sensitive blocked-feature list.
- Required disclaimer/copy notes for public materials.

Hard rules:

- No feature-buy or bonus-buy shortcut unless a later market-specific legal review approves it.
- No autoplay/turbo/quick-spin/slam-stop in UK-style builds.
- No simultaneous multi-game play.
- No celebration of returns equal to or below stake in UK-style builds.
- No misleading `PrizeMark` copy.
- No cross-title wagering dependency.
- No real-money claims in demo/social/free-play material.

You may not approve until `PrizeMarks` is safe as a public-facing gambling product name, not just as a creative idea.

### Debate Protocol For All Six Agents

Run the agents adversarially in two rounds.

#### Round 1: Independent Attack

Each agent must answer:

1. What is the strongest reason to approve `PrizeMarks`?
2. What is the strongest reason to reject it?
3. What exact evidence would settle the question?
4. What must be changed before approval?
5. Does this beat the old direction?

#### Round 2: Cross-Exam

Each agent must challenge one other agent:

- Market challenges Originality on whether the name is memorable enough.
- Originality challenges Compliance on whether `Prize` is usable.
- Math challenges UX on whether the Mark Board can stay simple.
- UX challenges Math on whether the mechanic is understandable.
- Theme challenges Market on whether the title cards are distinctive.
- Compliance challenges Theme on under-18 appeal and misleading prize language.

### PrizeMarks Consensus Standard

Approve `PrizeMarks` only when:

- All six agents agree it is stronger than the old direction.
- No P0 or P1 flaws remain.
- The name passes light conflict screening or is escalated for formal legal clearance.
- Every game has one clear Mark object, one primary feature verb, one independent identity, and one story tease.
- `Grand Mark: PrizeMarks` clearly combines the previous four without uncontrolled math or confusing UX.

Never mark consensus because the documents are long, because the run is tiring, or because agents want to finish.

My recommendation is to proceed with `PrizeMarks` as the new lead concept.

### Seed Sources From The Brief

- SlotMatrix gaming content provider: https://slotmatrix.com/
- Play'n GO top series slots: https://www.playngo.com/post/top-series-slots-at-play-n-go
- Pragmatic Play Big Bass Bonanza demo page: https://www.pragmaticplay.com/en/games/big-bass-bonanza/
- PRIZEMARK LTD Companies House overview: https://find-and-update.company-information.service.gov.uk/company/07021065
- Relax Gaming Money Train 4: https://www.relax-gaming.com/products/casino/moneytrain4
- UKGC RTS 3, rules, game descriptions, and likelihood of winning: https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning
- UKGC RTS 14, responsible product design: https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-14-responsible-product-design
- ASA/CAP appeal to children guidance: https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html

## Consensus Rule

Do not mark consensus unless all 12 reports exist, fresh research is logged in every report, no unresolved P0/P1 flaws remain, every Round 2 verdict is `APPROVE` or `APPROVE_WITH_MINOR_NOTES`, and no agent identifies an evidence-backed better direction.
