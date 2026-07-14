import pandas as pd

from pathlib import Path


DATA_DIR = Path("../../data")


def load_prices():

    file = DATA_DIR / "BrentOilPrices.csv"

    df = pd.read_csv(file)

    df["Date"] = pd.to_datetime(df["Date"])

    return df.to_dict(
        orient="records"
    )


def load_events():

    file = DATA_DIR / "key_events.csv"

    df = pd.read_csv(file)

    df["Date"] = pd.to_datetime(df["Date"])

    return df.to_dict(
        orient="records"
    )


def load_change_point():

    """
    Temporary endpoint.

    Later this can load the actual Bayesian result
    from Task 2.
    """

    return {

        "estimated_change_point": "2008-09-15",

        "before_mean": 41.6,

        "after_mean": 76.2,

        "description":
        "Estimated structural break from Bayesian model."
    }