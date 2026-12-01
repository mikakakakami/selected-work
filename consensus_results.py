"""Summarize the reported 20-node consensus stress test from trial counts."""

from math import sqrt


TRIAL_COUNTS = (
    ("Erdős–Rényi baseline", 11, 60),
    ("Standard GSR", 60, 60),
    ("V-GSR", 59, 60),
)
Z_95 = 1.959963984540054


def wilson_interval(successes: int, trials: int) -> tuple[float, float]:
    """Return a two-sided 95% Wilson interval for a binomial proportion."""
    if trials < 1 or not 0 <= successes <= trials:
        raise ValueError("Expected at least one trial and 0 <= successes <= trials")

    rate = successes / trials
    z_squared = Z_95**2
    scale = 1 + z_squared / trials
    center = (rate + z_squared / (2 * trials)) / scale
    variance = rate * (1 - rate) / trials + z_squared / (4 * trials**2)
    margin = Z_95 * sqrt(variance) / scale
    return max(0.0, center - margin), min(1.0, center + margin)


def main() -> None:
    print("20 nodes, 6 faulty nodes, 60 trials per method")
    for method, successes, trials in TRIAL_COUNTS:
        low, high = wilson_interval(successes, trials)
        rate = successes / trials
        print(f"{method:<22} {successes:>2}/{trials}   {rate:6.1%}   [{low:.1%}, {high:.1%}]")


if __name__ == "__main__":
    main()
