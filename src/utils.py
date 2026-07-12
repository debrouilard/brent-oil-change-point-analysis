"""
utils.py

General utility functions used throughout the project.
"""

import pandas as pd


def print_section(title):
    """
    Print formatted notebook section headers.
    """

    print("\n")
    print("=" * 70)
    print(title.upper())
    print("=" * 70)


def missing_values(df: pd.DataFrame):
    """
    Return missing value summary.
    """

    return pd.DataFrame({
        "Missing Values": df.isnull().sum(),
        "Percentage": (
            df.isnull().mean() * 100
        ).round(2)
    })


def duplicate_rows(df):
    """
    Count duplicate rows.
    """

    return df.duplicated().sum()


def dataset_information(df):
    """
    Return basic dataset information.
    """

    info = {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Start Date": df["Date"].min(),
        "End Date": df["Date"].max(),
        "Minimum Price": df["Price"].min(),
        "Maximum Price": df["Price"].max(),
        "Average Price": round(df["Price"].mean(), 2),
        "Median Price": round(df["Price"].median(), 2),
        "Standard Deviation": round(df["Price"].std(), 2)
    }

    return pd.DataFrame(info.items(), columns=["Metric", "Value"])


def detect_outliers(df):
    """
    Detect outliers using the IQR method.
    """

    q1 = df["Price"].quantile(0.25)
    q3 = df["Price"].quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = df[
        (df["Price"] < lower) |
        (df["Price"] > upper)
    ]

    return outliers


def descriptive_statistics(df):
    """
    Return descriptive statistics.
    """

    return df["Price"].describe()


def correlation_note():
    """
    Reminder used in documentation.
    """

    return (
        "Temporal association between an event and a detected "
        "change point does not establish causality. Additional "
        "economic variables and causal inference methods are "
        "required before making causal conclusions."
    )