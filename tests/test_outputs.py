import json
from pathlib import Path


def test_report_exists():
    """Criterion 1: create /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """Criterion 2: /app/report.json is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_content():
    """Criterion 3: /app/report.json contains the correct summary."""
    content = json.loads(Path("/app/report.json").read_text())
    assert content.get("total_requests") == 6
    assert content.get("unique_ips") == 3
    assert content.get("top_path") == "/index.html"
