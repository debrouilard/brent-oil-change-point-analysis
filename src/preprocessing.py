"""
preprocessing.py

Functions for cleaning and preparing the Brent oil price dataset.
"""

import numpy as np
import pandas as pd


def convert_date(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert Date column to datetime.
    """

    df = df.copy()

    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce"
    )

    return df


def sort_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Sort dataframe chronologically.
    """

    return (
        df.sort_values("Date")
        .reset_index(drop=True)
    )


def remove_missing(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove missing observations.
    """

    return df.dropna().reset_index(drop=True)


def create_log_returns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate logarithmic returns.
    """

    df = df.copy()

    df["Log_Return"] = np.log(
        df["Price"]
    ).diff()

    return df


def add_rolling_statistics(
    df: pd.DataFrame,
    window: int = 30
) -> pd.DataFrame:
    """
    Add rolling mean and rolling standard deviation.
    """

    df = df.copy()

    df["Rolling_Mean"] = (
        df["Price"]
        .rolling(window)
        .mean()
    )

    df["Rolling_STD"] = (
        df["Price"]
        .rolling(window)
        .std()
    )

    return df


def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Complete preprocessing pipeline.
    """

    df = convert_date(df)

    df = sort_data(df)

    df = remove_missing(df)

    df = create_log_returns(df)

    df = add_rolling_statistics(df)

    return df


def descriptive_statistics(df: pd.DataFrame):
    """
    Return descriptive statistics.
    """

    return df.describe().T