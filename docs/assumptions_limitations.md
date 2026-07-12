# Assumptions and Limitations

## Introduction

This document outlines the key assumptions and limitations underlying the Brent crude oil price analysis. Understanding these assumptions is essential for correctly interpreting the results of the exploratory analysis and the Bayesian Change Point Model.

---

# Assumptions

## 1. Brent Oil Prices Reflect Global Market Conditions

The analysis assumes that Brent crude oil prices serve as a representative benchmark for the international oil market and respond to significant geopolitical, economic, and policy events.

---

## 2. Event Dates are Approximate

Many geopolitical and economic events unfold over days, weeks, or months rather than occurring at a single point in time. For this project, each event is represented using an approximate start date to facilitate comparison with detected structural breaks.

---

## 3. Structural Breaks Correspond to Market Changes

The Bayesian Change Point Model assumes that sudden shifts in the statistical properties of the oil price series may indicate changes in market behavior resulting from external events.

---

## 4. Historical Data Quality

The historical Brent oil price dataset is assumed to be accurate, complete, and suitable for statistical analysis.

---

## 5. Daily Observations are Sufficient

Daily price observations are assumed to provide enough temporal resolution to identify meaningful structural changes without requiring intraday trading data.

---

# Limitations

## 1. Correlation Does Not Imply Causation

One of the most important limitations of this analysis is that temporal coincidence between an event and a detected change point does **not** prove that the event caused the observed price movement.

Bayesian Change Point Detection identifies statistically significant structural breaks in the time series. However, it cannot independently determine the underlying cause of those changes. Other unobserved factors may have contributed to the detected shifts.

Therefore, the analysis should be interpreted as identifying **statistical associations in time rather than definitive causal relationships**.

---

## 2. Multiple Events May Occur Simultaneously

Several geopolitical and economic events often occur within a short time frame. As a result, attributing a detected change point to a single event may oversimplify the underlying market dynamics.

---

## 3. External Variables Are Not Included

The current analysis relies solely on Brent oil prices. Important explanatory variables such as:

* GDP growth
* Inflation
* Exchange rates
* Global oil demand
* Production volumes
* Interest rates
* Currency fluctuations

are not incorporated into the model.

---

## 4. Model Simplification

The Bayesian Change Point Model used in this project is designed to detect structural changes in the statistical behavior of the price series. It does not capture every aspect of financial markets, including nonlinear interactions, regime switching, or complex macroeconomic dependencies.

---

## 5. Approximate Event Timing

The event dataset uses approximate start dates. Market participants often react before official announcements or continue responding long after an event occurs.

Consequently, detected change points may appear slightly before or after the documented event dates.

---

# Future Improvements

Future work may improve the analysis by:

* Incorporating macroeconomic indicators.
* Including supply and demand variables.
* Applying multiple change point models.
* Comparing Bayesian models with Markov Switching Models and VAR models.
* Quantifying event impacts using causal inference techniques where appropriate.

---

# Conclusion

The findings from this project should be interpreted as statistically supported evidence of structural changes in Brent oil prices that coincide with important geopolitical and economic events. While these associations provide valuable insights, they should not be interpreted as definitive proof of causality without additional economic and causal analysis.
