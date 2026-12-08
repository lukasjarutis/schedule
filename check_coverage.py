import json
from pathlib import Path

report_path = (
    Path(__file__).parent
    / "analysis"
    / "after_refactoring_coverage.json"
)
report = json.loads(report_path.read_text(encoding="utf-8"))

selected = [
    "Scheduler.get_jobs",
    "Job.__str__",
    "Job.__repr__",
    "Job._job_func_name",
    "Job.at",
    "Job._set_at_timezone",
    "Job._parse_at_time",
]

for file_data in report["files"].values():
    for name in selected:
        function = file_data.get("functions", {}).get(name)
        if function is None:
            continue

        summary = function["summary"]
        lines = summary["percent_statements_covered"]
        branches = summary["percent_branches_covered"]

        print(f"{name}: eilutės {lines:.1f} %, šakos {branches:.1f} %")