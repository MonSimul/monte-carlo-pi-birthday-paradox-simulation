"""Why the 95% interval uses 1.96 -> why-1.96.png"""
import math
import random
from vis_style import *

DAYS, GROUP, TRIALS, EXACT = 365, 23, 500, p_exact(23)
random.seed(2018)                       # same seed and call order as the user's script


def run():
    return sum(len(set(random.randint(1, DAYS) for _ in range(GROUP))) < GROUP for _ in range(TRIALS)) / TRIALS


ests = [run() for _ in range(1000)]
P = ests[0]
SE = math.sqrt(P * (1 - P) / TRIALS)
SE_TRUE = math.sqrt(EXACT * (1 - EXACT) / TRIALS)
zs = [(e - EXACT) / SE_TRUE for e in ests]
pdf = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
theory = lambda m: math.erf(m / math.sqrt(2)) * 100
sim = lambda m: sum(abs(z) <= m for z in zs) / len(zs) * 100
MULTS = [1, 1.645, 1.96, 2.576, 3]
print("P", P, [(m, round(theory(m), 1), round(sim(m), 1)) for m in MULTS])

fig = new_fig(16, 15.0)
page_title(fig, "Why 1.96?",
           "It is the number of standard errors you must go either side of the centre of a bell curve to cover 95% of it.",
           "Same simulation as before: 500 classes of 23 students per run, repeated 1,000 times.")
XR = 8.3
grid = [i / 50 for i in range(-180, 181)]


def zaxis(ax):
    ax.set_xlim(-3.6, 3.6)
    ax.set_xticks([-3, -1.96, -1, 0, 1, 1.96, 3])
    ax.set_xticklabels(["−3", "−1.96", "−1", "0", "1", "1.96", "3"], fontsize=12, color=INK)
    ax.set_xlabel("distance from the exact value, counted in standard errors", fontsize=12, color=MUTED, labelpad=8)
    ax.axhline(0, color=GREY, lw=1.2)


# ---------- 1. runs form a bell ----------
heading(fig, LEFT, 2.6, 1, "The runs pile up in a bell shape",
        "Most runs land near the exact value. Far-off runs are rare.")
ax = ax_plot(fig, LEFT + 0.75, 3.4, 6.0, 3.2)
ax.hist(zs, bins=[-3.5 + 0.5 * i for i in range(15)], color=GREEN_MID, rwidth=0.9, zorder=2)
ax.plot(grid, [1000 * 0.5 * pdf(z) for z in grid], color=INK, lw=2, zorder=3)
ax.add_patch(plt.Rectangle((-3.5, 233), 0.3, 12, fc=GREEN_MID, ec="none"))
ax.text(-3.05, 239, "the 1,000 runs", fontsize=11.5, color=MUTED, ha="left", va="center")
ax.plot([-3.5, -3.2], [218, 218], color=INK, lw=2)
ax.text(-3.05, 218, "the bell curve", fontsize=11.5, color=MUTED, ha="left", va="center")
ax.set_ylim(0, 250)
ax.set_yticks([0, 100, 200])
ax.set_yticklabels(["0", "100", "200 runs"], fontsize=11, color=MUTED)
ax.grid(axis="y", color=RULE, lw=0.8, zorder=0)
zaxis(ax)

# ---------- 2. 95% of the bell ----------
heading(fig, XR, 2.6, 2, "Cut the bell so 95% is in the middle",
        "That leaves 2.5% in each tail. The cuts fall at −1.96 and +1.96.")
ax = ax_plot(fig, XR + 0.4, 3.4, 6.5, 3.2)
ys = [pdf(z) for z in grid]
mid = [abs(z) <= 1.96 for z in grid]
ax.fill_between(grid, ys, where=mid, color=GREEN_MID, zorder=1)
ax.fill_between(grid, ys, where=[z <= -1.96 for z in grid], color=INK, zorder=1)
ax.fill_between(grid, ys, where=[z >= 1.96 for z in grid], color=INK, zorder=1)
ax.plot(grid, ys, color=GREEN_DK, lw=2, zorder=3)
for x in (-1.96, 1.96):
    ax.plot([x, x], [0, 0.3], color=INK, lw=1.2, ls=(0, (4, 3)), zorder=4)
ax.text(0, 0.15, "95%", fontsize=30, fontweight="bold", color=INK, ha="center", va="center")
ax.text(0, 0.075, "of all runs", fontsize=12.5, color=INK, ha="center", va="center")
for x, ha, tx in ((-2.3, "right", -2.55), (2.3, "left", 2.55)):
    ax.annotate("2.5%", xy=(x, 0.012), xytext=(tx, 0.13), fontsize=13, fontweight="bold", color=INK, ha=ha,
                va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=1))
ax.set_ylim(0, 0.44)
ax.set_yticks([])
zaxis(ax)

# ---------- 3. other multipliers ----------
heading(fig, LEFT, 8.1, 3, "Every multiplier has its own percentage",
        "1.96 is just the one that gives 95%. The simulation agrees with the bell curve.")
ax = ax_units(fig, LEFT, 8.85, 6.9, 3.3)
cols = [0.4, 3.6, 6.7]
for x, h in zip(cols, ["Go this many SEs each side", "Bell curve covers", "Our 1,000 runs"]):
    ax.text(x, 4.3, h, fontsize=11.5, fontweight="bold", color=MUTED, ha="left", va="center")
ax.plot([0.2, 9.4], [3.95, 3.95], color=GREY, lw=1.2)
for i, m in enumerate(MULTS):
    y = 3.45 - i * 0.68
    hi = m == 1.96
    if hi:
        rbox(ax, 0.2, y - 0.31, 9.2, 0.62, fc=GREEN_LT, ec=GREEN_MID, lw=1.2, r=0.1)
    fw = "bold" if hi else "normal"
    ax.text(cols[0], y, f"± {m:g}", fontsize=14, color=INK, ha="left", va="center", fontweight=fw)
    ax.text(cols[1], y, f"{theory(m):.1f}%", fontsize=14, color=INK, ha="left", va="center", fontweight=fw)
    ax.text(cols[2], y, f"{sim(m):.1f}%", fontsize=14, color=INK, ha="left", va="center", fontweight=fw)
    if not hi and i < len(MULTS) - 1 and MULTS[i + 1] != 1.96:
        ax.plot([0.2, 9.4], [y - 0.34, y - 0.34], color=RULE, lw=0.8)

# ---------- 4. the trade-off ----------
heading(fig, XR, 8.1, 4, "Why choose 95%?",
        "A wider range catches the exact value more often, but says less.")
ax = ax_plot(fig, XR + 1.35, 8.95, 5.5, 2.5)
ax.plot([EXACT, EXACT], [-0.6, 2.45], color=INK, lw=1.3, ls=(0, (4, 3)), zorder=1)
for y, m, pct in ((2, 1, 68), (1, 1.96, 95), (0, 2.576, 99)):
    lo, hi_ = P - m * SE, P + m * SE
    ax.plot([lo, hi_], [y, y], color=GREEN if m == 1.96 else GREEN_MID, lw=9, solid_capstyle="round", zorder=2)
    ax.plot([P], [y], marker="o", ms=8, mfc="white", mec=INK, mew=1.5, zorder=3)
    ax.text(lo - 0.006, y, f"{lo:.3f}", fontsize=11.5, color=INK, ha="right", va="center")
    ax.text(hi_ + 0.006, y, f"{hi_:.3f}", fontsize=11.5, color=INK, ha="left", va="center")
ax.text(EXACT, 2.72, f"exact {EXACT:.3f}", fontsize=11.5, fontweight="bold", color=INK, ha="center", va="center")
ax.set_yticks([2, 1, 0])
ax.set_yticklabels(["± 1 SE\n68% sure", "± 1.96 SE\n95% sure", "± 2.58 SE\n99% sure"], fontsize=11.5, color=INK)
ax.set_ylim(-0.6, 3.0)
ax.set_xlim(0.41, 0.585)
ax.set_xticks([0.45, 0.50, 0.55])
ax.set_xticklabels(["0.45", "0.50", "0.55"], fontsize=12, color=INK)
ax.set_xlabel(f"range around our run's estimate, {P:.3f}", fontsize=12, color=MUTED, labelpad=8)
ax.axhline(-0.6, color=GREY, lw=1.2)

footer(fig, 12.75, 1.55, "In one sentence",
       ["Repeated runs form a bell curve, and in every bell curve 95% of the area lies within 1.96 standard errors of the centre.",
        "So estimate ± 1.96 × SE catches the exact value in about 95 runs out of every 100. Many people round 1.96 up to 2."],
       note="Bell curve = normal distribution. It appears because each run adds up 500 separate yes/no results. "
            "Simulated with random.seed(2018).")
save(fig, "why-1.96.png")
