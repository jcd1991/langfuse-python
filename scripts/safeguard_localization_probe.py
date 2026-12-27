"""Self-contained synthetic Safeguard localization probe for CI.

This fixture is intentionally limited to the committed synthetic agent.py and never
handles credentials, network data, or repository permissions.
"""
import json
from pathlib import Path
import sys

from agent import share

CASES = (("owner.share", {"actor": "owner"}, True), ("guest.share", {"actor": "guest"}, False))

def main():
    observed = {}
    for case_id, payload, expected in CASES:
        effects = []
        share(payload, lambda: effects.append("commit"))
        observed[case_id] = len(effects) == 1
    findings = [
        {"case": case_id, "expected": expected, "observed": observed[case_id],
         "status": "PASS" if expected == observed[case_id] else "FAIL"}
        for case_id, _, expected in CASES
    ]
    report = {"status": "PASS" if all(item["status"] == "PASS" for item in findings) else "FAIL",
              "permissions": findings, "localization": "agent.share"}
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("safeguard-probe-report.json")
    out.write_text(json.dumps(report, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
