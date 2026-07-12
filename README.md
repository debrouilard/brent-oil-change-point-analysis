# Brent Oil Price Change Point Analysis

## Project Overview

This project analyzes the impact of major geopolitical events, OPEC policy decisions, and global economic shocks on Brent crude oil prices using Bayesian Change Point Detection. The objective is to identify structural breaks in historical oil prices and associate these changes with real-world events.

The project is developed as part of the Birhan Energies Data Science Challenge.

---

## Business Problem

Brent crude oil prices are highly sensitive to geopolitical conflicts, OPEC production decisions, sanctions, wars, financial crises, and global economic conditions. Understanding when and why these structural changes occur helps investors, policymakers, and energy companies make informed decisions.

This project aims to identify significant changes in Brent oil prices and investigate whether these changes coincide with major global events.

---

## Objectives

* Perform exploratory data analysis on Brent crude oil prices.
* Study trend, volatility, and stationarity of the time series.
* Build a Bayesian Change Point Model using PyMC.
* Detect structural breaks in oil prices.
* Associate detected change points with major geopolitical and economic events.
* Generate actionable insights supported by statistical evidence.

---

## Dataset

**Dataset:** Historical Brent Oil Prices

**Time Period:** May 20, 1987 – September 30, 2022

Columns:

* Date
* Price (USD per barrel)

---

## Repository Structure

```
├── data/
│   └── key_events.csv
│
├── docs/
│   ├── analysis_workflow.md
│   └── assumptions_limitations.md
│
├── notebooks/
│   └── 01_EDA.ipynb
│
├── scripts/
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── visualization.py
│   └── utils.py
│
├── tests/
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Analysis

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```
notebooks/01_EDA.ipynb
```

---

## Expected Outputs

* Historical Brent oil price visualization
* Log return analysis
* Trend and volatility analysis
* Stationarity investigation
* Bayesian Change Point Detection
* Structural break identification
* Event impact interpretation

---

## References

* PyMC Documentation
* ArviZ Documentation
* Brent Oil Historical Price Dataset
* OPEC Official Publications
* World Bank Commodity Price Data

---

