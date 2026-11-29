"""Load and clean the laptop dataset."""
import re
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).parent / "data"
KAGGLE_FILE = DATA_DIR / "laptop_price.csv"
SAMPLE_FILE = DATA_DIR / "sample_laptop.csv"
REQUIRED_COLUMNS = ["Company", "TypeName", "Inches", "Ram", "Memory", "Price_euros"]


def total_storage_gb(memory):
    """Convert text such as '128GB SSD +  1TB HDD' into total gigabytes."""
    parts = re.findall(r"(\d+(?:\.\d+)?)\s*(GB|TB)", str(memory))
    return int(sum(float(size) * (1000 if unit == "TB" else 1) for size, unit in parts))


def load_data():
    """Return (dataframe, is_sample). The Kaggle file is used when it exists."""
    is_sample = not KAGGLE_FILE.exists()
    path = SAMPLE_FILE if is_sample else KAGGLE_FILE

    try:
        df = pd.read_csv(path, encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(path, encoding="latin-1")

    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"{path.name} is missing these columns: {', '.join(missing)}")

    df = df[REQUIRED_COLUMNS].dropna().copy()
    df["RAM_GB"] = df["Ram"].astype(str).str.replace("GB", "", regex=False).astype(int)
    df["Storage_GB"] = df["Memory"].apply(total_storage_gb)
    return df, is_sample
