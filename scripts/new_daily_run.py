from __future__ import annotations

from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUNS_DIR = ROOT / "outputs" / "daily_runs"
AGENTS = [
    ("01", "Market and Player Demand Analyst"),
    ("02", "Originality and Series Identity Critic"),
    ("03", "Math and Volatility Modeler"),
    ("04", "Feature and Mobile UX Designer"),
    ("05", "Theme, Art, Brand, and Story Critic"),
    ("06", "Compliance, Operator, Responsible-Gaming, and Production Risk Reviewer"),
]


REPORT_TEMPLATE = """# Agent {agent_id} Report: {agent_name}

```yaml
run_date: {run_date}
round: {round_id}
agent_id: "{agent_id}"
agent_name: "{agent_name}"
verdict: NEEDS_REVISION
p0_count: 0
p1_count: 0
p2_count: 0
fresh_research_completed: false
better_direction: none
memory_update_proposed: false
```

## Fresh Research Log

| Source URL | Source Tier | Observation Status | Retrieved Date | What Was Checked |
|---|---|---|---|---|

## Whole-Series Assessment

- Market appeal:
- Originality and series identity:
- Math and volatility:
- Feature and mobile UX:
- Theme, art, brand, and story:
- Compliance, operator, responsible-gaming, and production risk:

## Flaws

| Severity | Area | Flaw | Evidence Or Logic | Concrete Fix Or Test |
|---|---|---|---|---|

## Better Direction Check

## Proposed Memory Update
"""


def next_run_dir() -> Path:
    day_dir = RUNS_DIR / date.today().isoformat()
    day_dir.mkdir(parents=True, exist_ok=True)
    index = 1
    while True:
        candidate = day_dir / f"run-{index:03d}"
        if not candidate.exists():
            return candidate
        index += 1


def main() -> int:
    run_dir = next_run_dir()
    for round_id in ("1", "2"):
        round_dir = run_dir / f"round_{round_id}"
        round_dir.mkdir(parents=True, exist_ok=False)
        for agent_id, agent_name in AGENTS:
            report = round_dir / f"agent_{agent_id}.md"
            report.write_text(
                REPORT_TEMPLATE.format(
                    agent_id=agent_id,
                    agent_name=agent_name,
                    run_date=date.today().isoformat(),
                    round_id=round_id,
                ),
                encoding="utf-8",
            )

    (run_dir / "cross_exam_ledger.md").write_text(
        f"""# Cross-Examination Ledger

Run date: {date.today().isoformat()}

| Challenger | Target | Claim Or Flaw | Response | Final Severity | Resolution |
|---|---|---|---|---|---|
""",
        encoding="utf-8",
    )
    (run_dir / "coordinator_summary.md").write_text(
        f"""# Coordinator Summary

Run date: {date.today().isoformat()}

Status: created placeholders only.
""",
        encoding="utf-8",
    )
    print(run_dir.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
