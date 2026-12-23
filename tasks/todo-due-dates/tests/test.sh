#!/usr/bin/env bash
# Harbor uploads this folder after the agent finishes. The reward is the fraction of hidden tests that pass.
# The paths can be overridden so the script can also be checked outside the container.
APP_DIR="${APP_DIR:-/app}"
TESTS_DIR="${TESTS_DIR:-/tests}"
LOGS_DIR="${LOGS_DIR:-/logs/verifier}"
PYTHON="${PYTHON:-python}"
export PYTHONDONTWRITEBYTECODE=1

mkdir -p "$LOGS_DIR"
cd "$APP_DIR" || { echo 0 > "$LOGS_DIR/reward.txt"; exit 0; }
"$PYTHON" -m pytest "$TESTS_DIR" -q -p no:cacheprovider --junitxml="$LOGS_DIR/junit.xml"

"$PYTHON" -c '
import sys
import xml.etree.ElementTree as ET

junit, reward = sys.argv[1], sys.argv[2]
try:
    root = ET.parse(junit).getroot()
    suites = [root] if root.tag == "testsuite" else list(root.iter("testsuite"))
    total = sum(int(s.get("tests", 0)) for s in suites)
    bad = sum(int(s.get(k, 0)) for s in suites for k in ("failures", "errors", "skipped"))
    fraction = (total - bad) / total if total else 0.0
except (OSError, ET.ParseError):
    fraction = 0.0
with open(reward, "w") as f:
    f.write(f"{fraction:g}\n")
' "$LOGS_DIR/junit.xml" "$LOGS_DIR/reward.txt"
