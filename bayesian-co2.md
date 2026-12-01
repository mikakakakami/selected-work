# Bayesian modeling of per-capita CO₂ emissions

**Bayesian statistics team project · April 2026 · MCMC diagnostics**

Our team modeled how 2020 per-capita CO₂ emissions vary across countries and territories. The coursework report analyzed 213 observations from Our World in Data. Positive, right-skewed observations motivated a Gamma likelihood with exponential priors on the shape and rate.

## My contribution

I presented the MCMC diagnostic analysis. I used trace plots to explain mixing and compared chains using R-hat, effective sample size, and divergence counts before interpreting the posterior. The original PyMC run used four NUTS chains with 2,000 warm-up and 4,000 retained draws per chain.

| Archived result | Value |
| --- | ---: |
| Posterior mean of the modeled cross-country mean | 4.50 tonnes per person |
| 95% credible interval | 3.87–5.23 tonnes per person |
| R-hat | About 1.001 |
| Effective sample sizes for shape and rate | About 5,300–5,500 |
| Divergences across four chains | 0 |

This is a cross-sectional model of country-level observations. Each included location contributes one observation, so the estimated mean describes the country-level distribution.

## Run the companion analysis

The [Python example](bayesian_co2.py) recreates the Gamma–Exponential model. It can either marginalize the rate and integrate the shape posterior on a one-dimensional grid or run PyMC's NUTS sampler to produce fresh diagnostics. Both methods report parameter summaries from new draws.

```bash
python -m pip install numpy scipy
python bayesian_co2.py --demo
python bayesian_co2.py --csv path/to/owid-co2-data.csv
```

For a fresh NUTS run with the coursework sampling settings:

```bash
python -m pip install pymc arviz
python bayesian_co2.py --csv path/to/owid-co2-data.csv --method nuts
```

The demo uses seeded synthetic observations. For data analysis, download the [OWID CO₂ dataset](https://github.com/owid/co2-data). The dataset has been revised since the coursework run, so a current CSV can yield different observations and estimates. The archived report statistics above refer to the original run.
