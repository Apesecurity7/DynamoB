import json
from collections import Counter
from pathlib import Path


def expected_report():
    counts = Counter()
    ips = set()
    total = 0

    with open("/app/access.log", "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) < 7:
                continue
            total += 1
            ips.add(parts[0])
            counts[parts[6]] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "most_common_path": counts.most_common(1)[0][0],
    }


def test_report_matches_expected():
    """Success criterion: report.json contains the correct traffic summary."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json not found"

    report = json.loads(report_path.read_text())
    assert report == expected_report()
