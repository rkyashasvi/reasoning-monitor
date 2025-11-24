#!/usr/bin/env bash
set -e
python3 scripts/generate_synthetic.py
python3 scripts/evaluate.py data/demo.jsonl
test -f outputs/result.jsonl
echo "tests passed"
