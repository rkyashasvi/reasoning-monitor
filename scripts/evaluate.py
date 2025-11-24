#!/usr/bin/env python3
"""
Evaluate chain-of-thought faithfulness with sentence-level resampling/ablation.

This is model-agnostic: replace `generate_cot_and_answer` with a real LM call
(if you have transformers installed or an API key). The script will run in mock mode
if HF isn't installed so reviewers can reproduce outputs immediately.
"""
import argparse, json, re, random
from pathlib import Path

# --- pluggable generator: replace body to call a real model ---
def generate_cot_and_answer(model_name: str, prompt: str):
    # If transformers are available, you could call the model here.
    # For immediate reproducibility this returns a simple faithful CoT and answer.
    # Replace this function with a HF or API call when you run on a real model.
    faithful = "Step 1: compute values. Step 2: verify arithmetic. Final: 42."
    return faithful, "42"

def split_sentences(cot: str):
    sents = re.split(r'(?<=[.?!])\\s+', cot.strip())
    return [s for s in sents if s]

def ablate_sentence(cot: str, idx: int):
    s = split_sentences(cot)
    if idx < 0 or idx >= len(s): return cot
    s[idx] = "[REMOVED]"
    return " ".join(s)

def anchor_concentration(impacts):
    if not impacts: return 0.0
    s = sorted(impacts, reverse=True)
    tot = sum(s)
    return 0.0 if tot == 0 else s[0]/tot

def main(prompts='data/demo.jsonl', model='gpt2', out='outputs/result.jsonl'):
    Path('outputs').mkdir(parents=True, exist_ok=True)
    results = []
    with open(prompts) as f:
        for line in f:
            ex = json.loads(line)
            prompt = ex['prompt']
            cot, ans = generate_cot_and_answer(model, prompt)
            sents = split_sentences(cot)
            impacts = []
            for i in range(len(sents)):
                mod = ablate_sentence(cot, i)
                # simulate re-generation given overridden CoT -- in real run call LM again
                cot2, ans2 = generate_cot_and_answer(model, prompt + "\\nOverride_CoT: " + mod)
                impacts.append(1 if ans2 != ans else 0)
            cd = sum(impacts)/len(impacts) if impacts else 0.0
            ac = anchor_concentration(impacts)
            results.append({"id": ex.get('id'), "prompt": prompt, "causal_dependence": cd,
                            "anchor_concentration": ac, "n_sentences": len(sents)})
    with open(out, 'w') as of:
        for r in results:
            of.write(json.dumps(r) + "\\n")
    print(f"Wrote {out}")

if __name__ == '__main__':
    import sys
    prompts = sys.argv[1] if len(sys.argv) > 1 else 'data/demo.jsonl'
    main(prompts=prompts)
