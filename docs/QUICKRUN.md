Quickrun:
1) Create venv and install deps:
   python3 -m venv venv && . venv/bin/activate
   pip install -r requirements.txt
2) Run demo (mock LM included):
   ./run_demo.sh
3) Open outputs/result.jsonl to see metrics.

To run with a real LM, replace generate_cot_and_answer() in scripts/evaluate.py
with a transformer pipeline or API call, keeping the same input/output contract.
