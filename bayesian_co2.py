"""Fit the Gamma–Exponential model used in the CO2 coursework."""

import argparse
import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize_scalar
from scipy.special import gammaln


def load_observations(path: Path, year: int) -> np.ndarray:
    """Read one positive observation per three-letter location code."""
    observations = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"year", "iso_code", "co2_per_capita"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("CSV requires year, iso_code, and co2_per_capita")
        for row in reader:
            code = (row["iso_code"] or "").strip()
            value = (row["co2_per_capita"] or "").strip()
            if row["year"] != str(year) or len(code) != 3 or not code.isalpha() or not value:
                continue
            emission = float(value)
            if not math.isfinite(emission) or emission <= 0:
                continue
            if code in observations:
                raise ValueError(f"Duplicate location {code} in {year}")
            observations[code] = emission
    if len(observations) < 2:
        raise ValueError(f"Need at least two positive observations in {year}")
    return np.asarray(list(observations.values()))


def grid_draws(y: np.ndarray, draws: int, seed: int) -> dict:
    """Integrate out the rate, then sample it from its Gamma conditional."""
    n = y.size
    log_sum = np.log(y).sum()
    rate = y.sum() + 0.1

    def log_density(log_shape):
        shape = np.exp(log_shape)
        gamma_shape = n * shape + 1
        return (
            -0.1 * shape + (shape - 1) * log_sum - n * gammaln(shape)
            + gammaln(gamma_shape) - gamma_shape * np.log(rate) + log_shape
        )

    mode = minimize_scalar(lambda point: -log_density(point), bounds=(-18, 18), method="bounded")
    if not mode.success or abs(mode.x) > 17:
        raise ValueError("Could not locate an interior posterior mode")
    cutoff = log_density(mode.x) - 45
    lower, upper = mode.x, mode.x
    while lower > -30 and log_density(lower) > cutoff:
        lower -= 0.25
    while upper < 30 and log_density(upper) > cutoff:
        upper += 0.25
    if log_density(lower) > cutoff or log_density(upper) > cutoff:
        raise ValueError("Could not bracket posterior mass on the integration grid")
    grid = np.linspace(lower, upper, 4097)
    density = np.exp(log_density(grid) - log_density(mode.x))
    cdf = cumulative_trapezoid(density, grid, initial=0)
    cdf /= cdf[-1]
    rng = np.random.default_rng(seed)
    shape = np.exp(np.interp(rng.random(draws), cdf, grid))
    return {"shape": shape, "rate": rng.gamma(n * shape + 1, 1 / rate)}


def nuts_draws(y: np.ndarray, draws: int, tune: int, seed: int) -> tuple[dict, dict]:
    """Run the coursework's NUTS specification with four chains."""
    import arviz as az
    import pymc as pm

    with pm.Model():
        shape = pm.Exponential("shape", lam=0.1)
        rate = pm.Exponential("rate", lam=0.1)
        pm.Gamma("emissions", alpha=shape, beta=rate, observed=y)
        trace = pm.sample(draws=draws, tune=tune, chains=4, random_seed=seed, progressbar=False)
    diagnostics = az.summary(trace, var_names=["shape", "rate"], kind="diagnostics")
    parameters = {key: trace.posterior[key].to_numpy().ravel() for key in ("shape", "rate")}
    return parameters, {
        "chains": 4,
        "divergences": int(trace.sample_stats["diverging"].sum().item()),
        "r_hat": {key: float(diagnostics.loc[key, "r_hat"]) for key in parameters},
        "ess_bulk": {key: float(diagnostics.loc[key, "ess_bulk"]) for key in parameters},
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    data = parser.add_mutually_exclusive_group(required=True)
    data.add_argument("--csv", type=Path)
    data.add_argument("--demo", action="store_true")
    parser.add_argument("--year", type=int, default=2020)
    parser.add_argument("--method", choices=["grid", "nuts"], default="grid")
    parser.add_argument("--draws", type=int, default=4000)
    parser.add_argument("--tune", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.draws < 1 or args.tune < 0:
        parser.error("draws must be positive and tune must be nonnegative")
    y = (
        np.random.default_rng(args.seed + 1).gamma(0.82, 1 / 0.18, size=213)
        if args.demo else load_observations(args.csv, args.year)
    )
    if args.method == "nuts":
        draws, diagnostics = nuts_draws(y, args.draws, args.tune, args.seed)
    else:
        draws = grid_draws(y, args.draws, args.seed)
        diagnostics = {}
    draws["modeled_mean"] = draws["shape"] / draws["rate"]
    summaries = {
        key: {"posterior_mean": float(samples.mean()),
              "equal_tail_95": np.quantile(samples, [0.025, 0.975]).tolist()}
        for key, samples in draws.items()
    }
    print(json.dumps({
        "data": "synthetic demo" if args.demo else f"input CSV, year {args.year}",
        "method": args.method,
        "observations": int(y.size),
        "sample_mean": float(y.mean()),
        "posteriors": summaries,
        "diagnostics": diagnostics,
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
