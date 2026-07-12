"""
data_loader.py

Utility functions for loading and validating the Brent oil price dataset.
"""

from pathlib import Path
import pandas as pd


def load_data(file_path: str) -> pd.DataFrame:
    """
    Load Brent oil price dataset.

    Parameters
    ----------
    file_path : str
        Path to the CSV file.

    Returns
    -------
    pd.DataFrame
        Loaded dataframe.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    try:
        df = pd.read_csv(path)
    except Exception as e:
        raise RuntimeError(
            f"Unable to load dataset.\n{e}"
        )

    return df


def validate_columns(
    df: pd.DataFrame,
    required_columns=("Date", "Price")
):
    """
    Validate required columns exist.
    """

    missing = [
        col
        for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )


def dataset_summary(df: pd.DataFrame):
    """
    Print a quick dataset summary.
    """

    print("=" * 50)
    print("DATASET SUMMARY")
    print("=" * 50)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumns")
    print(df.columns.tolist())

    print("\nData Types")
    print(df.dtypes)

    print("\nMissing Values")
    print(df.isnull().sum())

    print("\nDuplicate Rows")
    print(df.duplicated().sum())

    print("=" * 50)


def load_and_validate(file_path: str):
    """
    Complete loading pipeline.
    """

    df = load_data(file_path)

    validate_columns(df)

    dataset_summary(df)

    return df