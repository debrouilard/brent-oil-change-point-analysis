# Brent Oil Price Analysis Workflow

## Objective

The objective of this project is to investigate how major geopolitical events, OPEC policy decisions, and global economic shocks influence Brent crude oil prices. The analysis combines exploratory data analysis with Bayesian Change Point Detection to identify structural breaks in the historical price series and relate them to significant real-world events.

---

# Step 1: Data Collection

The historical Brent crude oil price dataset is obtained and loaded into Python using Pandas. The dataset spans from May 1987 to September 2022 and contains daily observations of oil prices.

Tasks:

* Import the dataset.
* Parse dates into datetime format.
* Validate data types.
* Check for missing or duplicated values.

---

# Step 2: Data Preprocessing

The data is cleaned and prepared for analysis.

Tasks:

* Convert the Date column into datetime format.
* Sort observations chronologically.
* Handle missing values if present.
* Create additional variables such as log returns.
* Prepare the dataset for visualization and modeling.

---

# Step 3: Exploratory Data Analysis (EDA)

The historical price series is explored visually and statistically.

The analysis includes:

* Time series visualization
* Distribution of oil prices
* Log return analysis
* Trend analysis
* Rolling mean
* Rolling standard deviation
* Volatility clustering
* Summary statistics

The objective is to understand the overall behavior of Brent oil prices before applying statistical models.

---

# Step 4: Time Series Property Analysis

The characteristics of the time series are examined to determine the most suitable modeling approach.

Key analyses include:

* Trend identification
* Stationarity assessment
* Volatility analysis
* Investigation of sudden price shocks
* Identification of potential structural breaks

These observations help justify the use of Bayesian Change Point Models.

---

# Step 5: Event Data Integration

A structured dataset containing significant geopolitical, economic, and OPEC-related events is compiled.

Each event includes:

* Event date
* Event title
* Category
* Geographic region
* Expected impact on oil prices
* Short description

The event dataset is later compared with statistically detected change points.

---

# Step 6: Bayesian Change Point Modeling

A Bayesian Change Point Model is developed using PyMC.

The model estimates:

* Change point location
* Mean oil price before the change
* Mean oil price after the change
* Uncertainty associated with each parameter

Posterior distributions are sampled using Markov Chain Monte Carlo (MCMC).

---

# Step 7: Interpretation

Detected structural breaks are compared with known geopolitical and economic events.

Possible explanations are investigated while recognizing that temporal association alone does not establish causality.

---

# Step 8: Insight Generation

The final stage summarizes findings for stakeholders.

Key outputs include:

* Significant change point dates
* Estimated price shifts
* Possible triggering events
* Business implications for investors, policymakers, and energy companies
* Recommendations for future analysis incorporating macroeconomic variables and advanced Bayesian models
