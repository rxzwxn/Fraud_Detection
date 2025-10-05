# Fraud Detection

A small Python project for detecting fraudulent transactions using tabular transaction data. This repository includes data preprocessing, feature engineering, model training, evaluation, and simple inference utilities.

## Contents
- `data/` — place raw and processed datasets here (CSV files).
- `notebooks/` — exploratory analysis and experiments.
- `src/` — preprocessing, training, and inference code.
- `models/` — saved model artifacts.
- `requirements.txt` — Python dependencies.
- `README.md` — this file.

## Quickstart

1. Create a virtual environment and install dependencies:
    ```
    python -m venv .venv
    .venv\Scripts\activate   # Windows
    source .venv/bin/activate  # macOS/Linux
    pip install -r requirements.txt
    ```

2. Prepare data:
    - Place raw CSV(s) in `data/raw/`.
    - Run preprocessing:
      ```
      python src/preprocess.py --input data/raw/transactions.csv --output data/processed/train.csv
      ```

3. Train a model:
    ```
    python src/train.py --data data/processed/train.csv --model-out models/fraud_model.pkl
    ```

4. Run inference on new data:
    ```
    python src/inference.py --model models/fraud_model.pkl --input data/new_transactions.csv --output results/predictions.csv
    ```

## Evaluation
- Scripts compute common metrics: accuracy, precision, recall, F1, and ROC AUC.
- Check `src/evaluate.py` or notebooks for visualizations and detailed reports.

## Configuration
- Tweak hyperparameters and paths in `config.yaml` or command-line flags supported by the scripts.

## Testing
- Unit tests (if present) live under `tests/`.
- Run:
  ```
  pytest
  ```

## Contributing
- Open issues or pull requests with clear descriptions and reproducible steps.
- Follow code style and add tests for new functionality.

## License
MIT License — see `LICENSE` for details.

Maintainers: project team (add names or contact info here)