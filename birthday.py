import json
import math
import random

SEED: int = 2018
DAYS: int = 365
GROUP_SIZE: int = 23
TRIALS: int = 500
CONFIRM_TRIALS: int = 100_000
THRESHOLD: float = 0.5

random.seed(SEED)


def has_shared_birthday(n: int) -> bool:
    birthdays: list[int] = [random.randint(1, DAYS) for person in range(n)]
    return len(set(birthdays)) < n


def count_shared_groups(n: int, trials: int) -> int:
    shared: int = 0

    for trial in range(trials):
        if has_shared_birthday(n):
            shared += 1

    return shared


def ways_all_different(n: int) -> int:
    ways: int = 1

    for k in range(n):
        ways *= DAYS - k

    return ways


def exact_probability(n: int) -> float:
    return 1 - ways_all_different(n) / DAYS ** n


def simulate(n: int, trials: int) -> dict:
    shared: int = count_shared_groups(n, trials)
    estimate: float = shared / trials
    std_error: float = math.sqrt(estimate * (1 - estimate) / trials)

    return {
        "n": n,
        "trials": trials,
        "shared": shared,
        "estimate": estimate,
        "std_error": std_error,
        # We go +- 1.96 standard errors for each side covers 95% of bell curve
        "ci95_low": estimate - 1.96 * std_error,
        "ci95_high": estimate + 1.96 * std_error,
        "exact": exact_probability(n),
    }

different: int = ways_all_different(GROUP_SIZE)
total: int = DAYS ** GROUP_SIZE

smallest: int = 1
while exact_probability(smallest) <= THRESHOLD:
    smallest += 1

neighbours: list[int] = list(range(smallest - 3, smallest + 4))

results: dict = {
    "task": "Task 2 - Birthday Problem",
    "seed": SEED,
    "days": DAYS,
    "group_size": GROUP_SIZE,
    "exact": {
        "ways_all_different": str(different),
        "total_ways": str(total),
        "p_all_different": different / total,
        "p_shared": exact_probability(GROUP_SIZE),
    },
    "simulation": simulate(GROUP_SIZE, TRIALS),
    "threshold": {
        "threshold": THRESHOLD,
        "smallest_group_size": smallest,
        "exact_table": [{"n": n, "exact": exact_probability(n)} for n in range(1, 61)],
        "confirm_small": [simulate(n, TRIALS) for n in neighbours],
        "confirm_large": [simulate(n, CONFIRM_TRIALS) for n in neighbours],
    },
}

exact: dict = results["exact"]
sim: dict = results["simulation"]
thr: dict = results["threshold"]

print("Birthday Problem")
print(f"Assumptions: {DAYS} equally likely birthdays | seed: {SEED}")

print(f"\nPart A - exact probability for a group of {GROUP_SIZE}")
print(f"Ways all {GROUP_SIZE} birthdays differ = {different:.6e}")
print(f"All possible assignments     = {total:.6e}")
print(f"P(all different)       = {exact['p_all_different']:.6f}")
print(f"P(at least one shared) = {exact['p_shared']:.6f}")

print(f"\nPart B - simulation of {TRIALS:,} groups of {GROUP_SIZE}")
print(f"Groups with a shared birthday: {sim['shared']} of {TRIALS:,}")
print(f"Estimated probability = {sim['estimate']:.4f}")
print(f"95% confidence interval = [{sim['ci95_low']:.4f}, {sim['ci95_high']:.4f}]")
print(f"Difference from exact value = {abs(sim['estimate'] - sim['exact']):.4f}")

print(f"\nPart C - smallest group size with probability > {THRESHOLD}")
print(f"Exact answer: n = {smallest}")
print()
print(f"  n     exact  sim ({TRIALS:,})  sim ({CONFIRM_TRIALS:,})  95% CI (large sim)  > 0.5?")

for small, large in zip(thr["confirm_small"], thr["confirm_large"]):
    interval: str = f"[{large['ci95_low']:.4f}, {large['ci95_high']:.4f}]"
    answer: str = "yes" if large["exact"] > THRESHOLD else "no"
    print(f"{small['n']:>3}  {small['exact']:.6f}  {small['estimate']:>9.4f}  "
          f"{large['estimate']:>13.6f}  {interval:>18}  {answer:>6}")

with open("birthday_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2)

print("\nResults saved to birthday_results.json")