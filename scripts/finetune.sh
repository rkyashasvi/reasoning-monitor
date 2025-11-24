#!/usr/bin/env bash
# Template fine-tune command (requires HF and GPU). One focused job only.
MODEL=${1:-gpt2}
TRAIN_FILE=${2:-data/demo.jsonl}
OUTDIR=${3:-models/finetuned}
echo "Template fine-tune: model=$MODEL file=$TRAIN_FILE -> out=$OUTDIR"
echo "Edit this script to suit your environment. It's intentionally minimal."
