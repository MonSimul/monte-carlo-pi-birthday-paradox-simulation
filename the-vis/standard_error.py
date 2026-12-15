"""Standard error of a proportion, using the birthday simulation -> standard-error.png"""
import math
import random
import statistics
from vis_style import *

DAYS, GROUP, TRIALS, EXACT = 365, 23, 500, p_exact(23)
random.seed(2018)                       # same seed and call order as the user's script


def shared():
    b = [random.randint(1, DAYS) for _ in range(GROUP)]
    return len(set(b)) < GROUP


def se_of(p, n):
    return math.sqrt(p * (1 - p) / n)


first = [shared() for _ in range(TRIALS)]
K = sum(first)
P = K / TRIALS
SE = se_of(P, TRIALS)
LO, HI = P - 1.96 * SE, P + 1.96 * SE
ests = [P] + [sum(shared() for _ in range(TRIALS)) / TRIALS for _ in range(999)]
MEAN, SD = statistics.mean(ests), statistics.pstdev(ests)
COVER = sum(abs(e - EXACT) <= 1.96 * se_of(e, TRIALS) for e in ests) / len(ests)
NSHOW = 40
hits = sum(abs(e - EXACT) <= 1.96 * se_of(e, TRIALS) for e in ests[:NSHOW])
print(f"K={K} P={P} SE={SE:.4f} CI={LO:.3f}..{HI:.3f} mean={MEAN:.4f} sd={SD:.4f} cover={COVER:.3f} hits={hits}/{NSHOW}")

fig = new_fig(16, 20.7)
page_title(fig, "Standard error: how much can we trust a simulated answer?",
           "A simulation gives an estimate, not the exact answer. The standard error says how far off it is likely to be, by luck alone.",
           f"Example: 500 simulated classes of 23 students. The exact chance of a shared birthday is {EXACT:.3f}.")
XR = 8.3

# ---------- 1. proportion ----------
heading(fig, LEFT, 2.6, 1, "First, what is a proportion?",
        "A fraction of a total. Each square is one simulated class of 23.")
ax = ax_units(fig, LEFT, 3.3, 6.8, 3.9)
c = 0.2
for i, f in enumerate(first):
    r, col = divmod(i, 25)
    rbox(ax, 0.1 + col * c + 0.02, 4.9 - r * c + 0.02, c - 0.04, c - 0.04, fc=GREEN if f else "#dfe2de",
         ec="none", lw=0, r=0.03)
rbox(ax, 0.12, 0.3, 0.22, 0.22, fc=GREEN, ec="none", lw=0, r=0.03)
ax.text(0.5, 0.41, "shared birthday", fontsize=11, color=MUTED, ha="left", va="center")
rbox(ax, 2.7, 0.3, 0.22, 0.22, fc="#dfe2de", ec="none", lw=0, r=0.03)
ax.text(3.08, 0.41, "all different", fontsize=11, color=MUTED, ha="left", va="center")
ax.text(5.6, 4.45, f"{K} of {TRIALS}", fontsize=25, fontweight="bold", color=INK, ha="left", va="center")
ax.text(5.6, 3.8, "classes had a shared birthday", fontsize=12, color=MUTED, ha="left", va="center")
ax.text(5.6, 2.85, rf"$p=\frac{{{K}}}{{{TRIALS}}}={P:.3f}$", fontsize=20, color=INK, ha="left", va="center")
ax.text(5.6, 2.0, "This fraction is the proportion.", fontsize=12, fontweight="bold", color=INK, ha="left", va="center")
ax.text(5.6, 1.55, "In the code it is `estimate`.", fontsize=12, color=MUTED, ha="left", va="center")

# ---------- 2. it wobbles ----------
heading(fig, XR, 2.6, 2, "Run it again and the answer moves",
        "The same 500-class experiment repeated 1,000 times. Each run gives its own p.")
ax = ax_plot(fig, XR + 0.6, 3.4, 6.3, 3.2)
edges = [0.429 + 0.01 * i for i in range(17)]
ax.axvspan(MEAN - SD, MEAN + SD, color=GREEN_LT, zorder=0)
ax.hist(ests, bins=edges, color=GREEN, rwidth=0.88, zorder=2)
ax.plot([EXACT, EXACT], [0, 226], color=INK, lw=1.4, ls=(0, (4, 3)), zorder=3)
ax.set_ylim(0, 250)
ax.set_xlim(0.428, 0.59)
ax.text(EXACT, 240, f"exact value {EXACT:.3f}", fontsize=11.5, fontweight="bold", color=INK, ha="center", va="center")
ax.text(0.536, 190, f"shaded band: ±{SD:.3f}", fontsize=12, fontweight="bold", color=INK, ha="left", va="center")
ax.text(0.536, 165, "the typical wobble.\nThis is the standard error.", fontsize=11.5, color=MUTED, ha="left", va="center")
ax.annotate(f"our run: {P:.3f}", xy=(P - 0.002, 120), xytext=(0.432, 120), fontsize=12, fontweight="bold",
            color=INK, ha="left", va="center", arrowprops=dict(arrowstyle="-", color=INK, lw=1.1, shrinkB=0))
ax.plot([P - 0.002], [120], marker="o", ms=9, mfc=INK, mec="white", mew=1.8, zorder=6)
ax.set_xticks([0.45, 0.50, 0.55])
ax.set_xticklabels(["0.45", "0.50", "0.55"], fontsize=12, color=INK)
ax.set_yticks([0, 100, 200])
ax.set_yticklabels(["0", "100", "200 runs"], fontsize=11, color=MUTED)
ax.set_xlabel("proportion p found in one run of 500 classes", fontsize=12, color=MUTED, labelpad=8)
ax.grid(axis="y", color=RULE, lw=0.8, zorder=0)
ax.axhline(0, color=GREY, lw=1.2)

# ---------- 3. the formula ----------
heading(fig, LEFT, 8.2, 3, "The formula predicts that wobble from one run",
        "No need to repeat 1,000 times. Three ingredients:")
ax = ax_units(fig, LEFT, 8.95, 6.8, 3.9)
ax.text(0.2, 4.45, r"$\mathrm{SE}\ =\ \sqrt{\frac{p\,(1-p)}{n}}$", fontsize=32, color=INK, ha="left", va="center")
rows = [("$p$", f"the proportion you found: {P:.3f}"),
        ("$1-p$", f"the rest: {1 - P:.3f}"),
        ("$n$", f"the number of trials: {TRIALS}  (not the 23 students)")]
for i, (sym, txt) in enumerate(rows):
    y = 3.05 - i * 0.55
    ax.text(0.3, y, sym, fontsize=15, color=INK, ha="left", va="center")
    ax.text(1.5, y, txt, fontsize=12.5, color=MUTED, ha="left", va="center")
rbox(ax, 0.2, 0.2, 9.0, 1.1, fc=GREEN_LT, ec=GREEN_MID, lw=1.2)
ax.text(0.5, 0.75, rf"$\sqrt{{\frac{{{P:.3f}\times{1 - P:.3f}}}{{{TRIALS}}}}}\ =\ {SE:.4f}$", fontsize=19,
        color=INK, ha="left", va="center")
ax.text(5.1, 0.75, f"1,000 repeats gave {SD:.4f}.\nThe formula is right.", fontsize=12, color=INK,
        ha="left", va="center")

# ---------- 4. p(1-p) ----------
heading(fig, XR, 8.2, 4, "p(1 − p): how unpredictable one trial is",
        "Biggest at p = 0.5, a coin toss. Zero when the result is always the same.")
ax = ax_plot(fig, XR + 0.6, 9.05, 6.3, 2.9)
xs = [i / 200 for i in range(201)]
ys = [x * (1 - x) for x in xs]
ax.fill_between(xs, ys, color=GREEN_LT, zorder=1)
ax.plot(xs, ys, color=GREEN, lw=2.6, zorder=3, solid_capstyle="round", clip_on=False)
ax.plot([0.5], [0.25], marker="o", ms=11, mfc=GREEN_DK, mec=BG, mew=2, zorder=5)
ax.text(0.5, 0.285, "0.5 × 0.5 = 0.25, the biggest it can be", fontsize=12, fontweight="bold", color=INK,
        ha="center", va="center")
ax.text(0.5, 0.1, "birthday simulation\nsits here", fontsize=11.5, color=MUTED, ha="center", va="center")
ax.set_xlim(0, 1)
ax.set_ylim(0, 0.32)
ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
ax.set_xticklabels(["0\nnever happens", "0.25", "0.5\ncoin toss", "0.75", "1\nalways happens"], fontsize=11.5, color=INK)
ax.set_yticks([0, 0.1, 0.2])
ax.set_yticklabels(["0", "0.1", "0.2"], fontsize=11, color=MUTED)
ax.set_xlabel("p", fontsize=12, color=MUTED, labelpad=4)
ax.grid(axis="y", color=RULE, lw=0.8, zorder=0)
ax.axhline(0, color=GREY, lw=1.2)

# ---------- 5. more trials ----------
heading(fig, LEFT, 13.5, 5, "More trials, smaller error",
        "Dividing by n shrinks it. The square root makes it slow: 4 times the trials only halves it.")
ax = ax_plot(fig, LEFT + 0.75, 14.3, 5.9, 3.0)
ts = [125, 500, 2000, 8000, 100000]
vals = [se_of(EXACT, t) for t in ts]
for i, (t, v) in enumerate(zip(ts, vals)):
    hi = t in (500, 100000)
    ax.bar(i, v, width=0.56, color=GREEN if hi else GREEN_MID, zorder=2)
    ax.text(i, v + 0.0015, f"±{v:.3f}" if v >= 0.005 else f"±{v:.4f}", fontsize=13, fontweight="bold",
            color=INK, ha="center", va="bottom")
ax.set_xticks(range(5))
ax.set_xticklabels(["125", "500\nTRIALS", "2,000", "8,000", "100,000\nCONFIRM_TRIALS"], fontsize=11.5, color=INK)
ax.set_yticks([0, 0.02, 0.04])
ax.set_yticklabels(["0", "0.02", "0.04"], fontsize=11, color=MUTED)
ax.set_ylim(0, 0.054)
ax.set_xlim(-0.55, 4.6)
ax.set_xlabel("number of simulated classes (n)", fontsize=12, color=MUTED, labelpad=6)
ax.grid(axis="y", color=RULE, lw=0.8, zorder=0)
ax.axhline(0, color=GREY, lw=1.2)

# ---------- 6. confidence interval ----------
heading(fig, XR, 13.5, 6, "The 95% interval: estimate ± 1.96 × SE",
        f"{NSHOW} separate runs, one bar each. {hits} of the {NSHOW} bars contain the exact value.")
ax = ax_plot(fig, XR + 0.6, 14.3, 6.3, 3.0)
ax.axhline(EXACT, color=INK, lw=1.3, ls=(0, (4, 3)), zorder=1)
for i, e in enumerate(ests[:NSHOW]):
    h = 1.96 * se_of(e, TRIALS)
    ok = abs(e - EXACT) <= h
    col = GREEN if ok else INK
    ax.plot([i + 1, i + 1], [e - h, e + h], color=col, lw=4.5 if i == 0 else 2.2, solid_capstyle="round", zorder=2)
    ax.plot([i + 1], [e], marker="o", ms=5, mfc="white", mec=col, mew=1.3, zorder=3)
ax.text(1.6, 0.602, f"our run: {LO:.3f} to {HI:.3f}", fontsize=12, fontweight="bold", color=INK, ha="left", va="center")
ax.plot([1, 1.4], [HI + 0.004, 0.596], color=INK, lw=1)
ax.text(NSHOW + 0.6, 0.404, "black bar = missed the exact value", fontsize=11.5, color=MUTED, ha="right", va="center")
ax.set_xlim(0, NSHOW + 1)
ax.set_ylim(0.39, 0.615)
ax.set_xticks([1, 10, 20, 30, 40])
ax.set_xticklabels(["1", "10", "20", "30", "40"], fontsize=12, color=INK)
ax.set_yticks([0.40, 0.45, EXACT, 0.55, 0.60])
ax.set_yticklabels(["0.40", "0.45", f"exact {EXACT:.3f}", "0.55", "0.60"], fontsize=11, color=MUTED)
ax.set_xlabel("run number", fontsize=12, color=MUTED, labelpad=6)
ax.grid(axis="y", color=RULE, lw=0.8, zorder=0)

footer(fig, 18.5, 1.55, "In one sentence",
       ["The standard error is how far a simulated proportion typically lands from the true value, purely by luck.",
        f"Our run: {P:.3f} ± {1.96 * SE:.3f}. The exact answer {EXACT:.3f} is inside that range, so the simulation and the maths agree."],
       note=f"Simulated with random.seed(2018), as in the script. Across all 1,000 runs, {COVER * 100:.1f}% of the 95% intervals contained the exact value.")
save(fig, "standard-error.png")
