"""
visualization.py

Visualization functions for Brent Oil Price Analysis.
"""

import matplotlib.pyplot as plt


def plot_price(df):
    """
    Plot Brent oil prices over time.
    """

    plt.figure(figsize=(15, 6))

    plt.plot(
        df["Date"],
        df["Price"],
        linewidth=1.2
    )

    plt.title("Brent Oil Prices Over Time")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.grid(True)

    plt.tight_layout()
    plt.show()


def plot_log_returns(df):
    """
    Plot log returns.
    """

    plt.figure(figsize=(15, 5))

    plt.plot(
        df["Date"],
        df["Log_Return"],
        linewidth=0.8
    )

    plt.title("Log Returns")
    plt.xlabel("Date")
    plt.ylabel("Log Return")
    plt.grid(True)

    plt.tight_layout()
    plt.show()


def plot_distribution(df):
    """
    Plot price distribution.
    """

    plt.figure(figsize=(8, 5))

    plt.hist(
        df["Price"],
        bins=40
    )

    plt.title("Distribution of Brent Oil Prices")
    plt.xlabel("Price")
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()


def plot_rolling_statistics(df):
    """
    Plot rolling mean and rolling standard deviation.
    """

    plt.figure(figsize=(15, 6))

    plt.plot(
        df["Date"],
        df["Price"],
        label="Price"
    )

    plt.plot(
        df["Date"],
        df["Rolling_Mean"],
        label="30-Day Rolling Mean"
    )

    plt.title("Rolling Mean")
    plt.legend()

    plt.grid(True)

    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(15, 5))

    plt.plot(
        df["Date"],
        df["Rolling_STD"]
    )

    plt.title("30-Day Rolling Standard Deviation")

    plt.grid(True)

    plt.tight_layout()
    plt.show()


def plot_boxplot(df):
    """
    Boxplot of prices.
    """

    plt.figure(figsize=(6, 5))

    plt.boxplot(df["Price"])

    plt.title("Brent Oil Price Boxplot")

    plt.ylabel("Price")

    plt.tight_layout()

    plt.show()


def plot_monthly_average(df):
    """
    Plot monthly average prices.
    """

    monthly = (
        df.set_index("Date")
        .resample("M")["Price"]
        .mean()
    )

    plt.figure(figsize=(15, 6))

    plt.plot(monthly.index, monthly.values)

    plt.title("Monthly Average Brent Oil Price")

    plt.xlabel("Date")

    plt.ylabel("Average Price")

    plt.grid(True)

    plt.tight_layout()

    plt.show()


def plot_yearly_average(df):
    """
    Plot yearly average prices.
    """

    yearly = (
        df.set_index("Date")
        .resample("Y")["Price"]
        .mean()
    )

    plt.figure(figsize=(15, 6))

    plt.plot(yearly.index, yearly.values)

    plt.title("Yearly Average Brent Oil Price")

    plt.xlabel("Year")

    plt.ylabel("Average Price")

    plt.grid(True)

    plt.tight_layout()

    plt.show()