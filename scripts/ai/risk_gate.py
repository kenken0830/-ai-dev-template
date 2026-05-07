#!/usr/bin/env python3
"""Simple risk gate for PR diffs.

Usage:
  python3 scripts/ai/risk_gate.py [--diff-file path] [--allow-high-risk]
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys

HIGH_RISK_PATTERNS = [
    r"auth",
    r"permission",
    r"migration",
    r"drop\\s+table",
    r"secret",
    r"token",
    r"api\\s+version",
]


def get_diff_text(diff_file: str | None) -> str:
    if diff_file:
        with open(diff_file, "r", encoding="utf-8") as f:
            return f.read()
    result = subprocess.run(["git", "diff", "--", "."], check=False, capture_output=True, text=True)
    return result.stdout


def evaluate_risk(diff_text: str) -> tuple[str, list[str]]:
    findings: list[str] = []
    lowered = diff_text.lower()

    for pattern in HIGH_RISK_PATTERNS:
        if re.search(pattern, lowered):
            findings.append(f"Matched pattern: {pattern}")

    changed_lines = sum(1 for line in diff_text.splitlines() if line.startswith("+") or line.startswith("-"))
    if changed_lines > 600:
        findings.append(f"Large change size: {changed_lines} diff lines")

    if findings:
        return "high", findings
    if changed_lines > 200:
        return "medium", [f"Moderate change size: {changed_lines} diff lines"]
    return "low", [f"Small change size: {changed_lines} diff lines"]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--diff-file", default=None)
    parser.add_argument("--allow-high-risk", action="store_true")
    args = parser.parse_args()

    allow_env = os.getenv("ALLOW_HIGH_RISK", "false").lower() == "true"
    allow_high_risk = args.allow_high_risk or allow_env

    diff_text = get_diff_text(args.diff_file)
    level, findings = evaluate_risk(diff_text)

    print(f"risk_level={level}")
    for item in findings:
        print(f"- {item}")

    if level == "high":
        if allow_high_risk:
            print("HIGH RISK DETECTED - human approval required/accepted")
            print("human_approval_required=true")
            return 0
        print("HIGH RISK DETECTED - human approval required")
        print("human_approval_required=true")
        return 2

    print("human_approval_required=false")
    return 0


if __name__ == "__main__":
    sys.exit(main())
