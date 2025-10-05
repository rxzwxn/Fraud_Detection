# Fraud Detection (small demo)

A small Python project for surfacing potential fraudulent transactions / unusual records in tabular transaction data. The repo includes a simple analysis script that clusters free-text summaries to surface outliers, a minimal Streamlit viewer, and a tiny smoke test.

Requirements
- Python 3.8+
- See requirements.txt (pandas, scikit-learn, streamlit, transformers, torch)

Quick install
1. Create venv:
   python -m venv .venv
   .venv\Scripts\activate
2. Install:
   pip install -r requirements.txt

How to run
- Analyze data (clusters summaries and writes results):
  python analyze.py
  Input: data/test_df.csv
  Output: data/clustered_output.csv

- Open Streamlit viewer:
  streamlit run app.py
  (expects data/clustered_output.csv in repository root)

- Quick test (prints head of test data):
  python test.py

Files
- analyze.py — TF-IDF + KMeans clustering to group "Summary" text and flag unusual patterns.
- app.py — tiny Streamlit app to display clustered results.
- test.py — simple CSV read check.
- data/test_df.csv — sample tabular data (id, Transcript, Summary, Date, ...).
- data/clustered_output.csv — produced by analyze.py.
- requirements.txt — dependencies.

Notes
- This is a lightweight demo for exploration, not a production fraud classifier.
- Tune vectorizer / clustering parameters and add labeled models for production use.

License
- MIT (add a LICENSE file if needed)