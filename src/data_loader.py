"""Data loader for Iris Flower Classification (UCI Iris)."""
from pathlib import Path
import pandas as pd
from sklearn.datasets import load_iris


def load_data(data_dir: Path | None = None) -> tuple[pd.DataFrame, str]:
    ds = load_iris(as_frame=True)
    df = ds.frame.copy()
    return df, "target"
