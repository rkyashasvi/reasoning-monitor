# reasoning-monitor

Compact demo exploring chain-of-thought (CoT) faithfulness.
Designed to be small, clear, and reproducible:

- data generation: `scripts/generate_synthetic.py`
- evaluation: `scripts/evaluate.py` (black-box or HF/OpenAI)
- simple metrics: causal_dependence & anchor_concentration
- demo runner: `run_demo.sh`

Unix-philosophy: many focused scripts, simple CLIs, minimal deps.
