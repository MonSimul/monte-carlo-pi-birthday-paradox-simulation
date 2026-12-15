import json
import math
import random
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw straight to files; no window needed

import matplotlib.pyplot as plt

ROOT: Path = Path(__file__).parent.parent  # the project folder
FIGURES: Path = ROOT / "figures"

# Colours
INK: str = "#1c2526"
MUTED: str = "#6b7477"
RULE: str = "#e3e6e3"
GREY: str = "#8a9296"
GREEN: str = "#1f9d55"
GREEN_DK: str = "#14653a"
GREEN_MID: str = "#a9dcbc"

plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"],
    "font.size": 9,
    "text.color": INK,
    "axes.edgecolor": GREY,
    "axes.labelcolor": MUTED,
    "axes.titlesize": 10,
    "axes.titleweight": "bold",
    "axes.titlecolor": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "axes.axisbelow": True,
    "grid.color": RULE,
    "grid.linewidth": 0.7,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "xtick.major.size": 0,
    "ytick.major.size": 0,
    "legend.frameon": False,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "savefig.facecolor": "white",
})

with open(ROOT / "archery_results.json", encoding="utf-8") as file:
    archery: dict = json.load(file)

with open(ROOT / "birthday_results.json", encoding="utf-8") as file:
    birthday: dict = json.load(file)

with open(ROOT / "bonus_results.json", encoding="utf-8") as file:
    bonus: dict = json.load(file)


def target_diagram() -> None:
    # Replay the first run derived fro archery.py
    n: int = archery["trial_sizes"][0]
    random.seed(archery["seed"])
    arrows: list[tuple[float, float]] = [
        (random.uniform(-1, 1), random.uniform(-1, 1)) for arrow in range(n)
    ]
    hits: list[tuple[float, float]] = [(x, y) for x, y in arrows if x ** 2 + y ** 2 <= 1]
    misses: list[tuple[float, float]] = [(x, y) for x, y in arrows if x ** 2 + y ** 2 > 1]

    fig, ax = plt.subplots(figsize=(4.2, 4.6))
    ax.scatter(*zip(*hits), s=7, color=GREEN, linewidths=0, label=f"Hit ({len(hits)})")
    ax.scatter(*zip(*misses), s=12, color=GREY, marker="x", linewidths=0.9,
               label=f"Miss ({len(misses)})")

    angles: list[float] = [2 * math.pi * step / 400 for step in range(401)]
    ax.plot([math.cos(a) for a in angles], [math.sin(a) for a in angles], color=INK, linewidth=1.5)
    ax.plot([0.5 * math.cos(a) for a in angles], [0.5 * math.sin(a) for a in angles],
            color=INK, linewidth=1.2, linestyle="--")
    ax.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color=INK, linewidth=1.5)

    box: dict = {"facecolor": "white", "edgecolor": "none", "pad": 1.5}
    ax.text(0, 0.86, "target, r = 1 m", ha="center", fontsize=8, bbox=box)
    ax.text(0, 0.36, "bullseye, r = 0.5 m", ha="center", fontsize=8, bbox=box)

    ax.set_aspect("equal")
    ax.set_xlim(-1.08, 1.08)
    ax.set_ylim(-1.08, 1.08)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1])
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.grid(False)
    ax.set_title(f"Simulated arrows: first run of N = {n:,}", pad=26)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, markerscale=2)
    fig.savefig(FIGURES / "target.png")
    plt.close(fig)


def convergence() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.3), sharey=True)
    panels: list[tuple[str, str]] = [
        ("Full target (r = 1 m)", "full_target"),
        ("Bullseye (r = 0.5 m)", "bullseye"),
    ]

    for ax, (title, key) in zip(axes, panels):
        rows: list[dict] = archery[key]["rows"]
        sizes: list[int] = [row["n"] for row in rows]

        for index, row in enumerate(rows):
            ax.scatter([row["n"]] * len(row["pi_est"]), row["pi_est"], s=18, color=GREEN_MID,
                       edgecolors="white", linewidths=0.4, zorder=2,
                       label="Individual runs" if index == 0 else None)
        ax.axhline(math.pi, color=INK, linewidth=1, linestyle="--", zorder=1, label="Exact π")
        ax.plot(sizes, [row["mean"] for row in rows], color=GREEN, linewidth=2, marker="o",
                markersize=5.5, markeredgecolor="white", zorder=3,
                label=f"Mean of {archery['repeats']} runs")

        ax.set_xscale("log")
        ax.set_xticks(sizes)
        ax.set_xticklabels([f"{n:,}" for n in sizes])
        ax.minorticks_off()
        ax.set_xlabel("Number of arrows, N (logarithmic scale)")
        ax.set_title(title)

    axes[0].set_ylabel("Estimated value of π")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.07))
    fig.tight_layout()
    fig.savefig(FIGURES / "convergence.png")
    plt.close(fig)


def birthday_curve() -> None:
    threshold: dict = birthday["threshold"]
    table: list[dict] = threshold["exact_table"]
    best: int = threshold["smallest_group_size"]
    p_best: float = table[best - 1]["exact"]

    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axhline(threshold["threshold"], color=INK, linewidth=1, linestyle="--",
               label=f"Threshold {threshold['threshold']}")
    ax.plot([entry["n"] for entry in table], [entry["exact"] for entry in table],
            color=GREEN, linewidth=2.2, label="Exact probability")
    ax.scatter([best], [p_best], s=55, color=GREEN_DK, edgecolors="white", linewidths=1.5, zorder=4)
    ax.annotate(f"n = {best}: P = {p_best:.4f}", (best, p_best), xytext=(best + 4, p_best - 0.13),
                fontweight="bold", arrowprops={"arrowstyle": "-", "color": MUTED})

    ax.set_xlim(0, len(table) + 1)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("Group size, n")
    ax.set_ylabel("P(at least one shared birthday)")
    ax.legend(loc="lower right")
    fig.savefig(FIGURES / "birthday_curve.png")
    plt.close(fig)


def threshold_check() -> None:
    threshold: dict = birthday["threshold"]
    small: list[dict] = threshold["confirm_small"]
    large: list[dict] = threshold["confirm_large"]
    sizes: list[int] = [entry["n"] for entry in small]
    shift: float = 0.12  # move the two simulations apart so the markers do not overlap

    fig, ax = plt.subplots(figsize=(6.4, 3.5))
    ax.axhline(threshold["threshold"], color=INK, linewidth=1, linestyle="--",
               label=f"Threshold {threshold['threshold']}")
    ax.plot(sizes, [entry["exact"] for entry in small], color=INK, linewidth=1.5, marker="o",
            markersize=4.5, label="Exact probability", zorder=3)
    ax.errorbar([n - shift for n in sizes], [entry["estimate"] for entry in small],
                yerr=[1.96 * entry["std_error"] for entry in small], fmt="s", color=GREY,
                markersize=5, capsize=3, linewidth=1.2,
                label=f"Simulation, {small[0]['trials']:,} groups (95% CI)")
    ax.errorbar([n + shift for n in sizes], [entry["estimate"] for entry in large],
                yerr=[1.96 * entry["std_error"] for entry in large], fmt="D", color=GREEN,
                markersize=5, capsize=3, linewidth=1.2, zorder=4,
                label=f"Simulation, {large[0]['trials']:,} groups (95% CI)")

    ax.set_xticks(sizes)
    ax.set_xlabel("Group size, n")
    ax.set_ylabel("P(at least one shared birthday)")
    ax.legend(loc="lower right")
    fig.savefig(FIGURES / "threshold.png")
    plt.close(fig)


def interval_coverage() -> None:
    # Bonus part 1: share of the 95% intervals that contained pi
    target: list[dict] = bonus["full_target"]["rows"]
    bullseye: list[dict] = bonus["bullseye"]["rows"]
    repeats: int = target[0]["repeats"]
    positions: list[int] = list(range(len(target)))
    shift: float = 0.08

    # with only `repeats` intervals per point, the share itself wobbles by about this much
    wobble: float = 1.96 * math.sqrt(0.95 * 0.05 / repeats)

    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.axhspan(0.95 - wobble, min(0.95 + wobble, 1), color=RULE, zorder=0,
               label=f"Range expected by chance with {repeats} runs")
    ax.axhline(0.95, color=INK, linewidth=1, linestyle="--", label="95% target")
    ax.plot([x - shift for x in positions], [row["coverage"] for row in target], linestyle="none",
            marker="o", markersize=7, color=GREEN, markeredgecolor="white",
            label="Full target (r = 1 m)")
    ax.plot([x + shift for x in positions], [row["coverage"] for row in bullseye],
            linestyle="none", marker="s", markersize=6.5, color=INK, markeredgecolor="white",
            label="Bullseye (r = 0.5 m)")

    ax.set_xticks(positions)
    ax.set_xticklabels([f"{row['n']:,}" for row in target])
    ax.set_xlim(-0.5, len(positions) - 0.5)
    ax.set_ylim(0.80, 1.005)
    ax.set_yticks([0.80, 0.85, 0.90, 0.95, 1.00])
    ax.set_yticklabels(["80%", "85%", "90%", "95%", "100%"])
    ax.set_xlabel("Number of arrows, N")
    ax.set_ylabel("Intervals that contained π")
    ax.legend(loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.4))
    fig.savefig(FIGURES / "coverage.png")
    plt.close(fig)


def shortcut_curve() -> None:
    # Bonus part 2: exact probability, the shortcut formula and a simulation
    curve: dict = bonus["birthday_curve"]
    rows: list[dict] = curve["rows"]
    sizes: list[int] = [row["n"] for row in rows]

    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.scatter(sizes, [row["simulated"] for row in rows], s=14, color=GREY, zorder=2,
               label=f"Simulation ({curve['trials']:,} groups per n)")
    ax.plot(sizes, [row["exact"] for row in rows], color=GREEN, linewidth=2.2, zorder=3,
            label="Exact probability")
    ax.plot(sizes, [row["shortcut"] for row in rows], color=INK, linewidth=1.3, linestyle="--",
            zorder=4, label="Shortcut 1 − exp(−n(n − 1)/730)")

    ax.set_xlim(0, len(rows) + 1)
    ax.set_ylim(0, 1.02)
    ax.set_xlabel("Group size, n")
    ax.set_ylabel("P(at least one shared birthday)")
    ax.legend(loc="lower right")
    fig.savefig(FIGURES / "shortcut.png")
    plt.close(fig)


FIGURES.mkdir(exist_ok=True)
target_diagram()
convergence()
birthday_curve()
threshold_check()
interval_coverage()
shortcut_curve()
print(f"saved 6 figures to {FIGURES}")
