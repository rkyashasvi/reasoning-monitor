#!/usr/bin/env bash
set -euo pipefail
python3 scripts/generate_synthetic.py
python3 scripts/evaluate.py data/demo.jsonl
echo "Demo complete. See outputs/result.jsonl"
