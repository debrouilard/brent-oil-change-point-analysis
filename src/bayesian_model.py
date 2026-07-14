"""
bayesian_model.py

Bayesian Change Point Model for Brent Oil Prices.
"""

import pymc as pm
import arviz as az
import matplotlib.pyplot as plt
import numpy as np


def build_model(prices):

    n = len(prices)

    with pm.Model() as model:

        tau = pm.DiscreteUniform(
            "tau",
            lower=0,
            upper=n - 1
        )

        mu_1 = pm.Normal(
            "mu_1",
            mu=np.mean(prices),
            sigma=np.std(prices) * 2
        )

        mu_2 = pm.Normal(
            "mu_2",
            mu=np.mean(prices),
            sigma=np.std(prices) * 2
        )

        sigma = pm.HalfNormal(
            "sigma",
            sigma=np.std(prices)
        )

        mu = pm.math.switch(
            tau >= np.arange(n),
            mu_1,
            mu_2
        )

        pm.Normal(
            "likelihood",
            mu=mu,
            sigma=sigma,
            observed=prices
        )

    return model


def sample_model(model):

    with model:

        trace = pm.sample(
            draws=2000,
            tune=1000,
            chains=2,
            target_accept=0.95,
            return_inferencedata=True,
            random_seed=42
        )

    return trace


def convergence_summary(trace):

    return az.summary(trace)


def plot_trace(trace):

    az.plot_trace(trace)

    plt.tight_layout()

    plt.show()


def plot_posterior(trace):

    az.plot_posterior(
        trace,
        var_names=["tau", "mu_1", "mu_2", "sigma"]
    )

    plt.show()


def estimated_change_point(trace):

    tau = trace.posterior["tau"].values.flatten()

    return int(np.mean(tau))