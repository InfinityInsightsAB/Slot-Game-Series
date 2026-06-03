from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUNS_DIR = ROOT / "outputs" / "daily_runs"
UNRESOLVED = ROOT / "outputs" / "unresolved_flaws.md"
APPROVALS = {"APPROVE", "APPROVE_WITH_MINOR_NOTES"}


def latest_run() -> Path | None:
    if not RUNS_DIR.exists():
        return None
    runs = sorted(
        [p for p in RUNS_DIR.glob("*/*") if p.is_dir() and p.name.startswith("run-")],
        key=lambda p: p.as_posix(),
    )
    return runs[-1] if runs else None


def parse_yaml_block(text: str) -> dict[str, str]:
    match = re.search(r"```yaml\n(.*?)\n```", text, re.DOTALL)
    if not match:
        return {}
    data: dict[str, str] = {}
    for raw_line in match.group(1).splitlines():
        if ":" not in raw_line:
            continue
        key, value = raw_line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def unresolved_blockers() -> bool:
    if not UNRESOLVED.exists():
        return True
    text = UNRESOLVED.read_text(encoding="utf-8")
    return "| P0 |" in text or "| P1 |" in text


def main() -> int:
    run = latest_run()
    if run is None:
        print("CONSENSUS: false")
        print("Reason: no daily run found.")
        return 0

    problems: list[str] = []
    final_verdicts: list[str] = []
    report_count = 0

    for round_id in ("1", "2"):
        round_dir = run / f"round_{round_id}"
        for agent_id in ("01", "02", "03", "04", "05", "06"):
            report = round_dir / f"agent_{agent_id}.md"
            if not report.exists():
                problems.append(f"Missing report: {report.relative_to(ROOT)}")
                continue
            report_count += 1
            data = parse_yaml_block(report.read_text(encoding="utf-8"))
            if data.get("fresh_research_completed") != "true":
                problems.append(f"Fresh research not completed: {report.relative_to(ROOT)}")
            if data.get("p0_count", "0") != "0" or data.get("p1_count", "0") != "0":
                problems.append(f"P0/P1 reported: {report.relative_to(ROOT)}")
            if data.get("better_direction", "none") not in {"none", "None", ""}:
                problems.append(f"Better direction found: {report.relative_to(ROOT)}")
            if round_id == "2":
                final_verdicts.append(data.get("verdict", ""))

    if report_count != 12:
        problems.append(f"Expected 12 reports, found {report_count}.")
    if any(verdict not in APPROVALS for verdict in final_verdicts):
        problems.append("Not all Round 2 verdicts approve.")
    if unresolved_blockers():
        problems.append("Unresolved P0/P1 flaws remain.")

    if problems:
        print("CONSENSUS: false")
        for problem in problems:
            print(f"- {problem}")
        return 0

    print("CONSENSUS: true")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
