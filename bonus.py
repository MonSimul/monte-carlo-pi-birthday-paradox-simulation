import json
import math
import random

SEED: int = 2018
DAYS: int = 365
BACKBOARD_HALF_SIDE: float = 1.0
BACKBOARD_AREA: float = (2 * BACKBOARD_HALF_SIDE) ** 2

# Part 1: do the 95% confidence intervals really contain pi 95% of the time?
INTERVAL_SIZES: list[int] = [100, 1_000, 10_000, 100_000]
INTERVAL_REPEATS: int = 100

# Part 2: a shortcut formula for the birthday problem
CURVE_MAX_N: int = 60
CURVE_TRIALS: int = 10_000


def count_hits(n: int, r_of_circle: float) -> int:
    hits: int = 0

    for i in range(n):
        x: float = random.uniform(-BACKBOARD_HALF_SIDE, BACKBOARD_HALF_SIDE)
        y: float = random.uniform(-BACKBOARD_HALF_SIDE, BACKBOARD_HALF_SIDE)

        if x ** 2 + y ** 2 <= r_of_circle ** 2:
            hits += 1

    return hits


def interval_coverage(radius: float) -> dict:
    multiplier: float = BACKBOARD_AREA / radius ** 2
    rows: list[dict] = []

    for n in INTERVAL_SIZES:
        covered: int = 0
        widths: list[float] = []

        for run in range(INTERVAL_REPEATS):
            p_est: float = count_hits(n, radius) / n
            pi_est: float = multiplier * p_est

            # standard error of pi_est = multiplier * standard error of p_est
            std_error: float = multiplier * math.sqrt(p_est * (1 - p_est) / n)
            half_width: float = 1.96 * std_error
            widths.append(half_width)

            # the interval is pi_est - half_width to pi_est + half_width
            if abs(pi_est - math.pi) <= half_width:
                covered += 1

        rows.append({
            "n": n,
            "covered": covered,
            "repeats": INTERVAL_REPEATS,
            "coverage": covered / INTERVAL_REPEATS,
            "mean_half_width": sum(widths) / INTERVAL_REPEATS,
        })

    total_covered: int = sum(row["covered"] for row in rows)
    total_intervals: int = INTERVAL_REPEATS * len(rows)

    return {
        "radius": radius,
        "rows": rows,
        "total_covered": total_covered,
        "total_intervals": total_intervals,
        "overall_coverage": total_covered / total_intervals,
    }


def exact_probability(n: int) -> float:
    ways: int = 1

    for k in range(n):
        ways *= DAYS - k

    return 1 - ways / DAYS ** n


def shortcut_probability(n: int) -> float:
    # n * (n - 1) / 2 is the number of pairs of people
    pairs: float = n * (n - 1) / 2
    return 1 - math.exp(-pairs / DAYS)


def simulated_probability(n: int, trials: int) -> float:
    shared: int = 0

    for trial in range(trials):
        birthdays: list[int] = [random.randint(1, DAYS) for person in range(n)]

        if len(set(birthdays)) < n:
            shared += 1

    return shared / trials


def birthday_curve() -> dict:
    rows: list[dict] = []

    for n in range(1, CURVE_MAX_N + 1):
        rows.append({
            "n": n,
            "pairs": n * (n - 1) // 2,
            "exact": exact_probability(n),
            "shortcut": shortcut_probability(n),
            "simulated": simulated_probability(n, CURVE_TRIALS),
        })

    smallest: int = 1
    while shortcut_probability(smallest) <= 0.5:
        smallest += 1

    return {
        "trials": CURVE_TRIALS,
        "rows": rows,
        "max_shortcut_error": max(abs(row["shortcut"] - row["exact"]) for row in rows),
        "max_simulation_error": max(abs(row["simulated"] - row["exact"]) for row in rows),
        "shortcut_smallest_n": smallest,
        # shortcut = 0.5 exactly when n * (n - 1) = 2 * 365 * ln(2)
        "n_times_n_minus_1": 2 * DAYS * math.log(2),
    }


random.seed(SEED)

results: dict = {
    "task": "Optional bonus",
    "seed": SEED,
    "full_target": interval_coverage(1.0),
    "bullseye": interval_coverage(0.5),
    "birthday_curve": birthday_curve(),
}

print("PUSL2018 optional bonus")
print(f"seed: {SEED}")

print(f"\nPart 1 - how often does the 95% confidence interval contain pi? ({INTERVAL_REPEATS} runs per N)")
print()
print("        N  full target  bullseye  mean +/- (target)  mean +/- (bullseye)")

for target, bullseye in zip(results["full_target"]["rows"], results["bullseye"]["rows"]):
    print(f"{target['n']:>9,}  {target['coverage']:>11.0%}  {bullseye['coverage']:>8.0%}  "
          f"{target['mean_half_width']:>17.4f}  {bullseye['mean_half_width']:>19.4f}")

for title, key in [("Full target", "full_target"), ("Bullseye", "bullseye")]:
    experiment: dict = results[key]
    print(f"{title}: {experiment['total_covered']} of {experiment['total_intervals']} intervals "
          f"contained pi ({experiment['overall_coverage']:.1%})")

curve: dict = results["birthday_curve"]

print("\nPart 2 - shortcut formula: P(shared) ~= 1 - exp(-n(n-1) / 730)")
print()
print("  n  pairs     exact  shortcut  simulated")

for row in curve["rows"]:
    if row["n"] % 10 == 0 or row["n"] in (22, 23):
        print(f"{row['n']:>3}  {row['pairs']:>5}  {row['exact']:.6f}  {row['shortcut']:.6f}  "
              f"{row['simulated']:>9.4f}")

print(f"Largest shortcut error for n = 1 to {CURVE_MAX_N}: {curve['max_shortcut_error']:.4f}")
print(f"Shortcut reaches 0.5 when n(n-1) = 730 * ln(2) = {curve['n_times_n_minus_1']:.2f}")
print(f"Smallest n with shortcut > 0.5: {curve['shortcut_smallest_n']}")

with open("bonus_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2)

print("\nResults saved to bonus_results.json")
