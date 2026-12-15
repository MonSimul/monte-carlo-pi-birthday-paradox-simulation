import json
import math
import random
import statistics

SEED: int = 2018
TRIAL_SIZES: list[int] = [1_000, 10_000, 100_000, 1_000_000]
REPEATS: int = 10
MODE_DECIMALS: int = 2
BACKBOARD_HALF_SIDE: float = 1.0
BACKBOARD_AREA: float = (2 * BACKBOARD_HALF_SIDE) ** 2

def hit_probability(radius: float) -> float:
    return math.pi * radius ** 2 / BACKBOARD_AREA


def pi_multiplier(radius: float) -> float:
    return BACKBOARD_AREA / radius ** 2


def count_hits(n: int, r_of_circle: float) -> int:
    hits: int = 0

    for i in range(n):
        x: float = random.uniform(-BACKBOARD_HALF_SIDE, BACKBOARD_HALF_SIDE)
        y: float = random.uniform(-BACKBOARD_HALF_SIDE, BACKBOARD_HALF_SIDE)

        if x ** 2 + y ** 2 <= r_of_circle ** 2:
            hits += 1

    return hits


def estimate_pi(hits: int, n: int, radius: float) -> float:
    return pi_multiplier(radius) * hits / n


def rounded_mode(values: list[float]) -> float | None:
    rounded: list[float] = [round(v, MODE_DECIMALS) for v in values]
    mode: float = statistics.mode(rounded)

    if rounded.count(mode) == 1:
        return None

    return mode


def run_experiment(radius: float) -> dict:
    rows: list[dict] = []

    for n in TRIAL_SIZES:
        hits: list[int] = [count_hits(n, radius) for run in range(REPEATS)]
        p_est: list[float] = [h / n for h in hits]
        pi_est: list[float] = [estimate_pi(h, n, radius) for h in hits]
        mean: float = statistics.mean(pi_est)

        rows.append({
            "n": n,
            "hits": hits,
            "p_est": p_est,
            "pi_est": pi_est,
            "mean": mean,
            "mode": rounded_mode(pi_est),
            "median": statistics.median(pi_est),
            "std": statistics.stdev(pi_est),
            "min": min(pi_est),
            "max": max(pi_est),
            "abs_error_of_mean": abs(mean - math.pi),
            "mean_p_est": statistics.mean(p_est),
        })

    return {
        "radius": radius,
        "exact_probability": hit_probability(radius),
        "pi_multiplier": pi_multiplier(radius),
        "rows": rows,
    }


def print_table(headers: list[str], rows: list[list[str]]) -> None:
    widths: list[int] = [
        max(len(headers[i]), *(len(row[i]) for row in rows)) for i in range(len(headers))
    ]
    print("  ".join(h.rjust(w) for h, w in zip(headers, widths)))
    print("  ".join("-" * w for w in widths))

    for row in rows:
        print("  ".join(cell.rjust(w) for cell, w in zip(row, widths)))


def print_experiment(title: str, experiment: dict) -> None:
    rows: list[dict] = experiment["rows"]

    print()
    print(title)
    print("=" * len(title))
    print(f"Exact P(hit) = pi * r^2 / 4 = {experiment['exact_probability']:.6f}")
    print(f"Estimator:     pi ~= {experiment['pi_multiplier']:g} * hits / N")

    print("\nEstimated pi in each run:")
    print_table(
        ["Run"] + [f"N={row['n']:,}" for row in rows],
        [
            [str(i + 1)] + [f"{row['pi_est'][i]:.6f}" for row in rows]
            for i in range(REPEATS)
        ],
    )

    print("\nSummary:")
    print_table(
        ["N", "mean P(hit)", "mean pi", f"mode ({MODE_DECIMALS} d.p.)", "std dev", "|mean - pi|"],
        [
            [
                f"{row['n']:,}",
                f"{row['mean_p_est']:.6f}",
                f"{row['mean']:.6f}",
                "none" if row["mode"] is None else f"{row['mode']:.{MODE_DECIMALS}f}",
                f"{row['std']:.6f}",
                f"{row['abs_error_of_mean']:.6f}",
            ]
            for row in rows
        ],
    )


random.seed(SEED)

results: dict = {
    "task": "Task 1 - Monte Carlo simulation",
    "seed": SEED,
    "repeats": REPEATS,
    "trial_sizes": TRIAL_SIZES,
    "mode_decimals": MODE_DECIMALS,
    "pi": math.pi,
    "full_target": run_experiment(1.0),
    "bullseye": run_experiment(0.5),
}

print("PUSL2018 Task 1 - Monte Carlo simulation of an archery target")
print(f"Backboard: square of side 2 m | repeats: {REPEATS} | seed: {SEED}")
print(f"Exact value of pi for comparison: {math.pi:.6f}")
print_experiment("Part A - full target (radius 1 m)", results["full_target"])
print_experiment("Part B - bullseye (radius 0.5 m)", results["bullseye"])

with open("archery_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2)

print("\nResults saved to archery_results.json")