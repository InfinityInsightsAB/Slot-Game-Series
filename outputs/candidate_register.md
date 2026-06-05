# Candidate Register

Date initialized: 2026-06-05
Last proof-fixer update: 2026-06-05

This register prevents any automation from treating a name as sacred. Current names are working candidates only. A candidate may become active only through the decision gates in the automation prompts and `AGENTS.md`; consensus still requires the full project consensus standard.

## Status Values

- `PROPOSED`: submitted for evaluation only.
- `ACTIVE_TEST`: has enough support to receive comparison proof work.
- `WORKING_TRACK`: current track for proof production, but not consensus-locked.
- `NAME_FREEZE`: no full rebrand for three daily cycles unless P0 evidence appears or all six agents find a materially better direction.
- `REJECTED`: rejected or cooled down unless new evidence appears.
- `LOCKED_BY_CONSENSUS`: locked only after the full consensus criteria pass.

## Math Proof Status Values

- `UNPROVEN`: no complete math invariant packet.
- `NAME_ONLY_REMAP`: name/title changed while mechanics, layout, cycles, symbol rates, thresholds, reserves, caps, and feature values remain unchanged.
- `RESET_REQUIRED`: pivot invalidated one or more proof artifacts.
- `INTERNALLY_RECONCILED`: coordinator believes proof packet is internally coherent, pending cold audit.
- `AUDIT_PASSED`: cold audit accepted the proof packet.

## Candidate Slate

| Candidate ID | Status | Umbrella Name | Five Titles | Shared Object / Behavior | Blocker Addressed | Source URLs / Status Labels | Conflict Risk | Adult-Code Risk | RTP Impact | Math Proof Status | Affected Artifacts | Kill Criteria |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| incumbent-vaultline-2026-06-05 | WORKING_TRACK | Vaultline: The Five Signal Cities | Vaultline: Neon Harbor; Vaultline: Ember Station; Vaultline: Moon Circuit; Vaultline: Tide Exchange; Vaultline: Crown Garden | Signal Key lands/collects -> city stamp pulses -> one state advances | Current documented incumbent; proof artifacts produced in `outputs/proof_artifacts/2026-06-05/run-001`, pending cold audit | `outputs/proof_artifacts/latest/candidate_decision_ledger.md`, `outputs/proof_artifacts/latest/name_conflict_screen.md`, and `outputs/proof_artifacts/latest/math_invariant_packet.md`; `SECONDARY_SOURCE_RESEARCHED` for internal proof artifacts; public conflict/status sources include https://vaultline.co/ (`OFFICIAL_PAGE_RESEARCHED`), https://www.vaultline.site/ (`OFFICIAL_PAGE_RESEARCHED`), https://www.asa.org.uk/advice-online/betting-and-gaming-appeal-to-children.html (`REGULATOR_SOURCE_RESEARCHED`) | MEDIUM - exact external Vaultline fintech/app/product uses and Tide Exchange finance/crypto uses require legal/TM and title-card review; not cleared | Not signed off by cold audit; Moon, Tide, and Crown remain adult-code priority for names, thumbnails, screenshots, social, short-video, free-play, and app metadata | Keep 96.20% target and DESIGN_TARGET_NOT_CERTIFIED | INTERNALLY_RECONCILED; NOT AUDIT_PASSED | proof_pack_index.md, candidate decision ledger, lobby/title proof, concept source of truth, identity sheet, name screen, math invariant packet, HUD/pacing proof, art bible, adult-code signoff, deployment matrix, release checklist | Kill or demote if legal/TM review blocks Vaultline, if Signal Key remains prefix/lore-only after cold audit, if Tide cannot remove financial-solution framing, if Agent 03 simulation fails, if Agent 06 finds unresolved P0/P1, or if all six agents identify a materially better candidate |
| seed-prizemarks-2026-06-05 | PROPOSED | PrizeMarks | Flash Drop: PrizeMarks; Heat Lock: PrizeMarks; Shift Burst: PrizeMarks; Prism Stack: PrizeMarks; Grand Mark: PrizeMarks | PrizeMark lands -> Mark Board pulses -> one state advances -> feature changes | Seed candidate from coordinator prompt; may address catchiness/lobby readability but carries prize-language and name-conflict risk | `prompts/daily_coordinator_automation_prompt.md` (`SECONDARY_SOURCE_RESEARCHED`), `outputs/proof_artifacts/latest/name_conflict_screen.md` (`SECONDARY_SOURCE_RESEARCHED`), https://find-and-update.company-information.service.gov.uk/company/07021065 (`REGULATOR_SOURCE_RESEARCHED`), https://www.gamblingcommission.gov.uk/standards/remote-gambling-and-software-technical-standards/rts-3-rules-game-descriptions-and-the-likelihood-of-winning (`REGULATOR_SOURCE_RESEARCHED`) | HIGH/BLOCK - Prizemark forms and seed-title conflicts need formal review; `Prism Stack` is blocked for public use unless replaced or cleared | HIGH - Prize/Grand language requires misleading-prize, jackpot-adjacent, and adult-code review before any public use | Must keep 96.20% target and DESIGN_TARGET_NOT_CERTIFIED if ever promoted | UNPROVEN | candidate decision ledger, name/conflict screen, lobby/title proof, math invariant packet, mobile HUD proof, adult-code signoff, deployment matrix | Reject unless `Prism Stack` is replaced, `PrizeMarks` clears legal/TM and Agent 06 misleading-claim review, the shared object beats Signal Key in visible play grammar, and all six agents agree it is stronger than the incumbent without P0/P1 issues |

No agent proposed a new challenger during the 2026-06-05 proof-fixer pass. Future challenger rows may be added only with source URLs, observation/status labels, affected artifacts, RTP impact, math proof status, and kill criteria.

## Proof-Fixer Decision Notes

- Exactly six proof-fixer role agents produced artifact text on 2026-06-05 under `outputs/proof_artifacts/2026-06-05/run-001` and `outputs/proof_artifacts/latest`.
- Agent 01 and Agent 02 both recommended keeping `Vaultline: The Five Signal Cities` as the proof-blocked incumbent working track and keeping `PrizeMarks` proposed only.
- Agent 03 marked the incumbent math packet `INTERNALLY_RECONCILED; NOT AUDIT_PASSED` and left `PrizeMarks` `UNPROVEN`.
- Agent 06 did not clear any candidate for public use or deployment. Adult-code, naming, deployment, and release gates remain pending cold audit.
- No candidate is `LOCKED_BY_CONSENSUS`, `NAME_FREEZE`, or newly promoted to `ACTIVE_TEST`.

## Required Candidate Row Fields

Every future candidate row must include: candidate ID, status, umbrella name, five titles, shared object/behavior, blocker addressed, source URLs/status labels, conflict risk, adult-code risk, RTP impact, math proof status, affected artifacts, and kill criteria.

## Decision Gate Notes

- Any agent may propose at most one rename and one pivot per run.
- `ACTIVE_TEST` requires at least two agent supports, including Agent 02 or Agent 05 for naming/theme changes.
- `WORKING_TRACK` requires at least four agent supports, no Agent 03 math P0/P1, and no Agent 06 compliance P0/P1.
- Minor rename requires Agents 02, 05, and 06 approval, with Agents 01, 03, and 04 recording no P0/P1 impact.
- Major pivot or umbrella replacement requires all six agents to agree it is stronger than the incumbent and that it introduces no unresolved P0/P1 issues.
- After `NAME_FREEZE`, no full rebrand for three daily cycles unless P0 evidence appears or all six agents find a materially better direction.
