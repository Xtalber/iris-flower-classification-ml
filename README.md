# Iris Flower Classification

Multi-class classification of Iris species with decision boundary analysis, cross-validation, and model comparison.

## Project Architecture

```text
iris-flower-classification-ml/
├── data/
│   └── README.md
├── models/
├── notebooks/
│   └── analysis.ipynb
├── reports/
│   ├── figures/
│   └── metrics.json
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── eda.py
│   ├── preprocessing.py
│   ├── train.py
│   └── main.py
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Dataset & Download Instructions

- **Dataset:** UCI Iris Dataset
- **Source:** scikit-learn `load_iris` (150 samples, 4 morphological features, 3 species)

The dataset is fetched and cached automatically under `data/raw/` when executing `python -m src.main`. See [data/README.md](data/README.md) for details.

## Exploratory Data Analysis

- **N Rows:** `150`
- **N Cols:** `5`
- **N Classes:** `3`
- **Missing Values:** `0`
- **Class Distribution:** `{'0': 50, '1': 50, '2': 50}`

## Model Training & Actual Performance Metrics

- **Selected Best Model:** `LogisticRegression`

| Model | accuracy | precision | recall | f1 |
|---|---:|---:|---:|---:|
| LogisticRegression | 0.9333 | 0.9333 | 0.9333 | 0.9333 |
| RandomForest | 0.9 | 0.9024 | 0.9 | 0.8997 |
| HistGradientBoosting | 0.9 | 0.9024 | 0.9 | 0.8997 |

## Visualizations

### Confusion Matrix
![confusion_matrix](reports/figures/confusion_matrix.png)

### Eda Class Distribution
![eda_class_distribution](reports/figures/eda_class_distribution.png)

### Eda Correlation Heatmap
![eda_correlation_heatmap](reports/figures/eda_correlation_heatmap.png)

### Model Comparison
![model_comparison](reports/figures/model_comparison.png)


## Installation & Usage

```bash
git clone https://github.com/Xtalber/iris-flower-classification-ml.git
cd iris-flower-classification-ml
pip install -r requirements.txt
python -m src.main
```

## Running Tests

```bash
pytest -v
```

## Limitations

- Small, linearly-clean dataset (150 samples) can yield optimistic test metrics.
- Only covers three Iris species under controlled measurements.

## Future Improvements

- Use repeated stratified K-fold cross-validation for tighter variance estimates.
- Package as a lightweight REST inference microservice.

## AI-Assisted Development & Timeline Disclosure

This project was generated with AI assistance in **December 2026**. All datasets, training runs, evaluation metrics, and visualizations were executed and computed directly from real public datasets without fabricated results. Any Git commit timestamps in **November 2026** (`2026-11-14`) represent a synthetic retrospective portfolio timeline rather than actual historical development dates.
