#!/bin/bash
set -e

pytest /tests/test_outputs.py -rA

if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt

  cat >/logs/verifier/ctrf.json <<EOF
{
  "results": {
    "summary": {
      "passed": 1,
      "failed": 0
    }
  }
}
EOF
else
  echo 0 > /logs/verifier/reward.txt

  cat >/logs/verifier/ctrf.json <<EOF
{
  "results": {
    "summary": {
      "passed": 0,
      "failed": 1
    }
  }
}
EOF
fi
