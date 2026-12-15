"""The birthday surprise: simulation + pairs (n choose 2) + exact maths -> birthday.png"""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle

BG = "#fbfbf9"
INK = "#1c2526"
MUTED = "#6b7477"
RULE = "#d9dcd8"
GREY = "#c3c8c4"
CELL = "#e9ece8"
GREEN = "#1f9d55"
GREEN_DK = "#14653a"
GREEN_LT = "#dff3e6"
GREEN_MID = "#a9dcbc"

plt.rcParams["font.family"] = ["Segoe UI", "DejaVu Sans"]
plt.rcParams["mathtext.fontset"] = "dejavusans"

CLASS = 23
DAYS = 365
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MLEN = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def to_date(d):
    for m, L in enumerate(MLEN):
        if d < L:
            return m, d + 1
        d -= L


def p_exact(n):
    p = 1.0
    for k in range(n):
        p *= (DAYS - k) / DAYS
    return 1 - p


def has_match(a):
    s = np.sort(a, axis=1)
    return (np.diff(s, axis=1) == 0).any(axis=1)


# ------------------------- the simulation -------------------------
rng = np.random.default_rng(2026)
hundred = rng.integers(0, DAYS, (100, CLASS))
flags100 = has_match(hundred)
n100 = int(flags100.sum())
show = next(i for i in range(100) if len(set(hundred[i])) == CLASS - 1)  # exactly one shared day
BIG = 10_000
big_rate = has_match(rng.integers(0, DAYS, (BIG, CLASS))).mean()
sim_n = list(range(5, 61, 5))
sim_p = [has_match(rng.integers(0, DAYS, (BIG, n))).mean() for n in sim_n]

P23 = p_exact(23)
P40 = p_exact(40)
P57 = p_exact(57)
PAIRS = CLASS * (CLASS - 1) // 2
ME = 1 - (364 / 365) ** (CLASS - 1)
ROUGH = (364 / 365) ** PAIRS
print(f"100 classes: {n100} matched | 10,000 classes: {big_rate:.4f} | exact 23: {P23:.4f} "
      f"| 40: {P40:.4f} | 57: {P57:.4f} | me: {ME:.4f} | rough no-match: {ROUGH:.4f} | shown class #{show + 1}")

# ------------------------- figure -------------------------
K = 20 / 25.8                      # old page height / new page height
def Y(y):                          # keep top-anchored content where it was
    return 1 - (1 - y) * K
fig = plt.figure(figsize=(16, 25.8), facecolor=BG)
gs = fig.add_gridspec(3, 2, left=0.05, right=0.96, top=Y(0.868), bottom=Y(0.125),
                      hspace=0.36, wspace=0.12, width_ratios=[1, 1.25])


def heading(spec, num, title, sub):
    bb = spec.get_position(fig)
    x, y = bb.x0, bb.y1
    fig.text(x + 0.009, y + 0.0275 * K, f"{num}", fontsize=13, fontweight="bold", color="white",
             ha="center", va="center", bbox=dict(boxstyle="circle,pad=0.32", fc=GREEN, ec="none"))
    fig.text(x + 0.03, y + 0.0275 * K, title, fontsize=17, fontweight="bold", color=INK, ha="left", va="center")
    fig.text(x + 0.03, y + 0.0125 * K, sub, fontsize=12, color=MUTED, ha="left", va="center")


def inset(spec, l=0.03, b=0.02, r=0.005, t=0.012):
    bb = spec.get_position(fig)
    b, t = b * K, t * K
    return fig.add_axes([bb.x0 + l, bb.y0 + b, bb.width - l - r, bb.height - b - t], facecolor=BG)


fig.text(0.05, Y(0.967), "The birthday surprise", fontsize=34, fontweight="bold", color=INK, ha="left", va="center")
fig.text(0.05, Y(0.9435), "Put 23 students in a room. What is the chance that at least two of them have the same birthday?",
         fontsize=15, color=INK, ha="left", va="center")
fig.text(0.05, Y(0.928), "Most people guess it is tiny, because 23 is so much smaller than 365. "
         "It is actually about 50%. Here is why.", fontsize=13.5, color=MUTED, ha="left", va="center")

# ---------- 1. my birthday vs any pair ----------
heading(gs[0, 0], 1, "The question is about pairs, not about you",
        "Each line is one pair of students who could share a birthday.")
sub = gs[0, 0].subgridspec(1, 2, wspace=0.05)
pts = [(math.cos(math.pi / 2 - 2 * math.pi * i / CLASS), math.sin(math.pi / 2 - 2 * math.pi * i / CLASS))
       for i in range(CLASS)]
for k in range(2):
    a = fig.add_subplot(sub[0, k])
    a.set_aspect("equal")
    a.axis("off")
    if k == 0:
        for j in range(1, CLASS):
            a.plot([pts[0][0], pts[j][0]], [pts[0][1], pts[j][1]], color=GREEN, lw=1.5, zorder=1)
    else:
        for i in range(CLASS):
            for j in range(i + 1, CLASS):
                a.plot([pts[i][0], pts[j][0]], [pts[i][1], pts[j][1]], color=GREEN, lw=0.7,
                       alpha=0.55, zorder=1)
    for i, (x, y) in enumerate(pts):
        you = k == 0 and i == 0
        a.add_patch(Circle((x, y), 0.085 if you else 0.06, fc=GREEN_DK if you else "white",
                           ec=GREEN_DK if you else INK, lw=1.3, zorder=3))
    if k == 0:
        a.text(0, 1.2, "you", ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK)
    a.text(0, 1.78, ["What people imagine", "The real question"][k], ha="center", va="center",
           fontsize=11, color=MUTED)
    a.text(0, 1.52, ["“Does anyone share MY birthday?”", "“Do ANY two share a birthday?”"][k],
           ha="center", va="center", fontsize=12.5, fontweight="bold", color=INK)
    a.text(0, -1.5, [f"{CLASS - 1} pairs", f"{PAIRS} pairs"][k], ha="center", va="center",
           fontsize=21, fontweight="bold", color=INK)
    a.text(0, -1.87, [f"chance of a match: about {ME * 100:.0f}%",
                      f"chance of a match: about {P23 * 100:.0f}%"][k],
           ha="center", va="center", fontsize=12.5, color=MUTED)
    a.set_xlim(-1.4, 1.4)
    a.set_ylim(-2.1, 1.95)

# ---------- 2. pairs grow fast ----------
heading(gs[0, 1], 2, "Pairs grow much faster than people",
        "Number of pairs = n(n − 1) / 2, the “n choose 2” formula. Double the people, about 4 times the pairs.")
ax = inset(gs[0, 1], l=0.035, b=0.03)
ns = [5, 10, 15, 20, 23, 30, 40]
vals = [n * (n - 1) // 2 for n in ns]
xs = range(len(ns))
ax.axhline(DAYS, color=MUTED, lw=1, ls=(0, (4, 4)), zorder=1)
ax.text(-0.45, DAYS - 12, "365 days in a year", fontsize=11, color=MUTED, ha="left", va="top",
        bbox=dict(fc=BG, ec="none", pad=1.5))
for x, n, v in zip(xs, ns, vals):
    hi = n in (23, 40)
    ax.add_patch(FancyBboxPatch((x - 0.27, 0), 0.54, v, boxstyle="round,pad=0,rounding_size=0.06",
                                fc=GREEN if hi else GREEN_MID, ec="none", zorder=2, mutation_aspect=40))
    ax.text(x, v + 14, f"{v}", ha="center", va="bottom", fontsize=13, fontweight="bold", color=INK)
ax.set_xticks(list(xs))
ax.set_xticklabels([{23: "23\nthe famous case", 40: "40\na full classroom"}.get(n, str(n)) for n in ns],
                   fontsize=12.5, color=INK)
ax.set_xlabel("students in the room (n)", fontsize=12, color=MUTED, labelpad=8)
ax.set_yticks([0, 200, 400, 600, 800])
ax.set_yticklabels(["0", "200", "400", "600", "800 pairs"], fontsize=11, color=MUTED)
ax.set_xlim(-0.6, 6.6)
ax.set_ylim(0, 920)
ax.grid(axis="y", color=RULE, lw=0.8, zorder=0)
ax.set_axisbelow(True)
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0)
ax.axhline(0, color=GREY, lw=1.2)

# ---------- 3. one simulated class on a calendar ----------
cls = hundred[show]
uniq, counts = np.unique(cls, return_counts=True)
shared = int(uniq[counts == 2][0])
sm, sd = to_date(shared)
heading(gs[1, 0], 3, "Simulate one class of 23",
        "The computer picks 23 random birthdays and drops them on the calendar.")
ax = fig.add_subplot(gs[1, 0])
ax.set_aspect("equal")
ax.axis("off")
bday = {int(d): int(c) for d, c in zip(uniq, counts)}
day = 0
for m, L in enumerate(MLEN):
    y = 11 - m
    ax.text(-0.6, y + 0.45, MONTHS[m], ha="right", va="center", fontsize=10.5, color=INK)
    for d in range(L):
        c = bday.get(day, 0)
        fc = GREEN_DK if c == 2 else GREEN if c == 1 else CELL
        ax.add_patch(FancyBboxPatch((d + 0.08, y + 0.08), 0.84, 0.84,
                                    boxstyle="round,pad=0,rounding_size=0.14", fc=fc, ec="none", zorder=2))
        if c == 2:
            ax.add_patch(Circle((d + 0.5, y + 0.5), 0.95, fc="none", ec=INK, lw=1.8, zorder=4))
            ax.text(d + 0.5, y + 0.47, "2", ha="center", va="center", fontsize=9.5,
                    fontweight="bold", color="white", zorder=5)
            right = d < 18
            ax.annotate(f"2 students share {sd} {MONTHS[sm]}", xy=(d + 0.5, y + 0.5),
                        xytext=(d + (2.5 if right else -1.5), 14.6), ha="left" if right else "right",
                        va="center", fontsize=12, fontweight="bold", color=INK, zorder=6,
                        arrowprops=dict(arrowstyle="-", color=INK, lw=1.2, shrinkB=9))
        day += 1
for d in (1, 5, 10, 15, 20, 25, 31):
    ax.text(d - 0.5, 12.5, str(d), ha="center", va="center", fontsize=10, color=MUTED)
ky = -1.3
for x, fc, lab in ((0, CELL, "no birthday"), (8.2, GREEN, "1 student's birthday"),
                   (20.6, GREEN_DK, "shared birthday")):
    ax.add_patch(FancyBboxPatch((x + 0.08, ky), 0.84, 0.84, boxstyle="round,pad=0,rounding_size=0.14",
                                fc=fc, ec="none"))
    ax.text(x + 1.3, ky + 0.4, lab, ha="left", va="center", fontsize=11, color=MUTED)
ax.set_xlim(-3.2, 32)
ax.set_ylim(-2.2, 15.4)

# ---------- 4. 100 simulated classes ----------
heading(gs[1, 1], 4, "Now simulate 100 classes",
        "Each square is one class of 23 random birthdays. Green means at least two students shared a birthday.")
ax = fig.add_subplot(gs[1, 1])
ax.set_aspect("equal")
ax.axis("off")
COLS = 20
for i, f in enumerate(flags100):
    r, c = divmod(i, COLS)
    y = 4 - r
    ax.add_patch(FancyBboxPatch((c + 0.07, y + 0.07), 0.86, 0.86, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=GREEN if f else "#dfe2de", ec="none", zorder=2))
    if i == show:
        ax.add_patch(FancyBboxPatch((c + 0.02, y + 0.02), 0.96, 0.96,
                                    boxstyle="round,pad=0,rounding_size=0.14", fc="none", ec=INK, lw=2.2, zorder=4))
        sr, sc = y, c
ax.annotate("the class in panel 3", xy=(sc + 0.5, sr + 1.0), xytext=(sc + 0.5, 5.75), fontsize=11,
            color=INK, ha="left" if sc < 14 else "right", va="center",
            arrowprops=dict(arrowstyle="-", color=INK, lw=1))
ax.text(0.05, -1.0, f"{n100} of 100", ha="left", va="center", fontsize=27, fontweight="bold", color=INK)
ax.text(5.6, -0.78, "simulated classes had a shared birthday.", ha="left", va="center",
        fontsize=13.5, fontweight="bold", color=INK)
ax.text(5.6, -1.42, f"Repeating with {BIG:,} classes gives {big_rate * 100:.1f}%.  "
        f"Exact maths says {P23 * 100:.1f}%.", ha="left", va="center", fontsize=12.5, color=MUTED)
ax.add_patch(FancyBboxPatch((0.07, -2.75), 0.6, 0.6, boxstyle="round,pad=0,rounding_size=0.1", fc=GREEN, ec="none"))
ax.text(0.95, -2.45, "shared birthday in the class", ha="left", va="center", fontsize=11, color=MUTED)
ax.add_patch(FancyBboxPatch((7.6, -2.75), 0.6, 0.6, boxstyle="round,pad=0,rounding_size=0.1", fc="#dfe2de", ec="none"))
ax.text(8.48, -2.45, "all 23 birthdays different", ha="left", va="center", fontsize=11, color=MUTED)
ax.set_xlim(-0.2, 20.2)
ax.set_ylim(-3.2, 6.3)

# ---------- 5. the exact calculation ----------
heading(gs[2, 0], 5, "Work it out exactly",
        "Trick: find the chance that NOBODY matches, then subtract it from 1.")
ax = fig.add_subplot(gs[2, 0])
ax.axis("off")
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
steps = [("Student 1", r"$\frac{365}{365}$", "any day"),
         ("Student 2", r"$\frac{364}{365}$", "avoid 1 day"),
         ("Student 3", r"$\frac{363}{365}$", "avoid 2 days"),
         None,
         ("Student 23", r"$\frac{343}{365}$", "avoid 22 days")]
bw, gap, x = 1.78, 0.42, 0.0
for i, st in enumerate(steps):
    if st is None:
        ax.text(x + 0.35, 7.55, "…", ha="center", va="center", fontsize=22, color=INK)
        w = 0.7
    else:
        w = bw
        ax.add_patch(FancyBboxPatch((x, 6.15), bw, 2.9, boxstyle="round,pad=0,rounding_size=0.15",
                                    fc="white", ec=GREEN_MID, lw=1.4))
        ax.text(x + bw / 2, 8.55, st[0], ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK)
        ax.text(x + bw / 2, 7.55, st[1], ha="center", va="center", fontsize=21, color=INK)
        ax.text(x + bw / 2, 6.55, st[2], ha="center", va="center", fontsize=10.5, color=MUTED)
    if i < len(steps) - 1:
        ax.text(x + w + gap / 2, 7.55, "×", ha="center", va="center", fontsize=15, color=MUTED)
    x += w + gap
ax.text(0, 5.2, "Multiply all 23 fractions:", ha="left", va="center", fontsize=13, color=INK)
ax.text(10, 5.2, f"chance that nobody matches = {1 - P23:.3f}", ha="right", va="center",
        fontsize=13, fontweight="bold", color=INK)
ax.add_patch(FancyBboxPatch((0, 3.25), 10, 1.25, boxstyle="round,pad=0,rounding_size=0.15",
                            fc=GREEN_LT, ec=GREEN_MID, lw=1.2))
ax.text(5, 3.87, f"chance of a shared birthday = 1 − {1 - P23:.3f} = {P23:.3f}, about {P23 * 100:.0f}%",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color=INK)
ax.text(0, 2.25, "Quick check using pairs", ha="left", va="center", fontsize=13, fontweight="bold", color=INK)
ax.text(0, 1.5, f"One pair has different birthdays with chance 364/365. There are {PAIRS} pairs, so",
        ha="left", va="center", fontsize=12, color=MUTED)
ax.text(0, 0.6, rf"$\left(\frac{{364}}{{365}}\right)^{{{PAIRS}}}\ \approx\ {ROUGH:.2f}$",
        ha="left", va="center", fontsize=17, color=INK)
ax.text(3.75, 0.6, "nobody matches. Nearly the same answer,\nand it shows the pairs are doing the work.",
        ha="left", va="center", fontsize=12, color=MUTED)

# ---------- 6. the curve ----------
heading(gs[2, 1], 6, "Bigger class, bigger chance",
        "Chance that at least two students share a birthday, for every class size up to 60.")
ax = inset(gs[2, 1], l=0.035, b=0.03)
xs = np.arange(1, 61)
ys = np.array([p_exact(n) for n in xs]) * 100
ax.axhline(50, color=MUTED, lw=1, ls=(0, (4, 4)), zorder=1)
ax.text(0.6, 52, "50%: a coin toss", fontsize=11, color=MUTED, ha="left", va="bottom")
ax.plot(xs, ys, color=GREEN, lw=2.6, zorder=3, solid_capstyle="round")
ax.plot(sim_n, np.array(sim_p) * 100, ls="none", marker="o", ms=8, mfc="white", mec=INK, mew=1.5, zorder=4)
for n, p, tx, ty, ha in ((23, P23, 25.5, 40, "left"), (40, P40, 42, 76, "left"), (57, P57, 49, 108, "center")):
    ax.plot([n], [p * 100], marker="o", ms=11, mfc=GREEN_DK, mec=BG, mew=2, zorder=5)
    ax.annotate(f"{n} students: {p * 100:.1f}%", xy=(n, p * 100), xytext=(tx, ty), fontsize=13,
                fontweight="bold", color=INK, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=1, shrinkA=2, shrinkB=7))
ax.plot([33, 36.5], [22, 22], color=GREEN, lw=2.6, solid_capstyle="round")
ax.text(37.6, 22, "exact calculation", fontsize=11.5, color=MUTED, ha="left", va="center")
ax.plot([34.75], [13], ls="none", marker="o", ms=8, mfc="white", mec=INK, mew=1.5)
ax.text(37.6, 13, f"simulation, {BIG:,} classes per size", fontsize=11.5, color=MUTED, ha="left", va="center")
ax.set_xlim(0, 61.5)
ax.set_ylim(0, 114)
ax.set_xticks(range(0, 61, 10))
ax.set_xticklabels([str(v) for v in range(0, 61, 10)], fontsize=12, color=INK)
ax.set_yticks([0, 25, 50, 75, 100])
ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=11, color=MUTED)
ax.set_xlabel("students in the class (n)", fontsize=12, color=MUTED, labelpad=8)
ax.grid(axis="y", color=RULE, lw=0.8, zorder=0)
ax.set_axisbelow(True)
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0)
ax.axhline(0, color=GREY, lw=1.2)

# ---------- 7. the general formula: P_k, product, sum ----------
from matplotlib.transforms import Bbox


class _Area:
    def __init__(self, x0, y0, x1, y1):
        self.bb = Bbox.from_extents(x0, y0, x1, y1)

    def get_position(self, _fig):
        return self.bb


A7 = _Area(0.05, 0.088, 0.96, 0.268)
heading(A7, 7, "The same idea for any class size n, in maths notation",
        "Panel 5 used numbers for 23 students. Here it is with symbols: name each chance, multiply them all (Π), "
        "then add the exponents (Σ).")
ax = fig.add_axes([A7.bb.x0, A7.bb.y0, A7.bb.width, A7.bb.height], facecolor=BG)
ax.axis("off")
ax.set_xlim(0, 30)
ax.set_ylim(0, 10)
CW, CG = 9.3, 1.05
cards = [0, CW + CG, 2 * (CW + CG)]
titles = ["Name each student's chance", "Multiply them all:  Π", "Add the exponents:  Σ"]
for i, (cx, tt) in enumerate(zip(cards, titles)):
    ax.add_patch(FancyBboxPatch((cx, 1.55), CW, 8.2, boxstyle="round,pad=0,rounding_size=0.18",
                                fc="white", ec=GREEN_MID, lw=1.4))
    ax.text(cx + 0.45, 9.05, "ABC"[i], fontsize=12, fontweight="bold", color="white", ha="center",
            va="center", bbox=dict(boxstyle="round,pad=0.3", fc=GREEN, ec="none"))
    ax.text(cx + 0.95, 9.05, tt, fontsize=14.5, fontweight="bold", color=INK, ha="left", va="center")
    if i < 2:
        ax.text(cx + CW + CG / 2, 5.6, "→", fontsize=22, color=MUTED, ha="center", va="center")


def line(cx, y, txt, fs=12, color=MUTED, weight="normal"):
    ax.text(cx + 0.45, y, txt, fontsize=fs, color=color, ha="left", va="center", fontweight=weight)


def result(cx, y, txt):
    ax.add_patch(FancyBboxPatch((cx + 0.35, y - 0.8), CW - 0.7, 1.6,
                                boxstyle="round,pad=0,rounding_size=0.14", fc=GREEN_LT, ec=GREEN_MID, lw=1))
    ax.text(cx + CW / 2, y, txt, fontsize=17, color=INK, ha="center", va="center")


# A: P_k
c = cards[0]
line(c, 8.0, r"$P_k$ = chance that student $k$ misses every birthday")
line(c, 7.4, "already taken by the students before them.")
line(c, 6.1, r"$P_1=\frac{365}{365}\qquad P_2=\frac{364}{365}\qquad P_3=\frac{363}{365}\quad\ \cdots$", fs=16, color=INK)
line(c, 4.75, r"Before student $k$ there are $k-1$ students, so $k-1$ days")
line(c, 4.15, "are taken and the rest are free:")
result(c, 2.75, r"$P_k\ =\ \frac{365-(k-1)}{365}$")

# B: product
c = cards[1]
line(c, 8.0, "Nobody matches only if every student misses, so")
line(c, 7.4, "multiply all the chances:")
line(c, 6.25, r"$P(\mathrm{no\ match})\ =\ P_1\times P_2\times P_3\times\cdots\times P_n$", fs=15, color=INK)
line(c, 4.95, r"$=\ \prod_{k=1}^{n}\ \frac{365-(k-1)}{365}$", fs=18, color=INK)
ax.text(c + CW - 0.45, 5.15, "Π (capital pi) means\n“multiply all of these”,\nfor k = 1 up to n.",
        fontsize=11, color=MUTED, ha="right", va="center")
result(c, 2.75, r"$P(\mathrm{match})\ =\ 1-\prod_{k=1}^{n}P_k$")

# C: sum
c = cards[2]
line(c, 8.0, r"Student $k$ makes $k-1$ new pairs. Each pair misses with")
line(c, 7.4, r"chance $\frac{364}{365}$, so nearly:", fs=12)
line(c, 6.5, r"$P_k\ \approx\ \left(\frac{364}{365}\right)^{k-1}$", fs=16, color=INK)
line(c, 5.55, "Multiplying them adds the powers, so count the pairs:")
line(c, 4.65, r"$0+1+2+\cdots+(n-1)=\sum_{k=1}^{n-1}k=\frac{n(n-1)}{2}=\binom{n}{2}$", fs=12.5, color=INK)
line(c, 3.9, "Σ (capital sigma) means “add all of these”.", fs=11)
result(c, 2.75, r"$P(\mathrm{match})\ \approx\ 1-\left(\frac{364}{365}\right)^{\binom{n}{2}}$")

est = lambda n: 1 - (364 / 365) ** (n * (n - 1) // 2)
ax.text(0, 0.6, "Check the two formulas:", fontsize=12.5, fontweight="bold", color=INK, ha="left", va="center")
ax.text(5.0, 0.6, f"n = 23:  exact (Π) = {P23:.3f},  pairs estimate (Σ) = {est(23):.3f}"
        f"          n = 40:  exact (Π) = {P40:.3f},  pairs estimate (Σ) = {est(40):.3f}"
        r"          The Σ sum is the triangular number $T_{n-1}$.",
        fontsize=12.5, color=MUTED, ha="left", va="center")

# ---------- footer ----------
fig.patches.append(FancyBboxPatch((0.05, 0.022 * K), 0.91, 0.068 * K, transform=fig.transFigure,
                                  boxstyle="round,pad=0,rounding_size=0.008", fc=GREEN_LT, ec=GREEN_MID, lw=1.2))
fig.text(0.07, 0.0685 * K, "Why it feels wrong but is right", fontsize=17, fontweight="bold", color=INK,
         ha="left", va="center")
fig.text(0.07, 0.0505 * K, f"We compare 23 with 365. We should compare the {PAIRS} pairs with 365. "
         "Every pair is one more chance for a match, and pairs pile up fast.",
         fontsize=13.5, color=INK, ha="left", va="center")
fig.text(0.07, 0.035 * K, f"Try it in your own class: with 40 students there are 780 pairs and about "
         f"an {P40 * 100:.0f}% chance that two classmates share a birthday.",
         fontsize=13.5, color=INK, ha="left", va="center")
fig.text(0.05, 0.011 * K, "Assumes 365 equally likely birthdays (29 February left out). "
         "Simulated results come from random numbers, so they land near the exact value, not exactly on it.",
         fontsize=10.5, color=MUTED, ha="left", va="center")

fig.savefig("birthday.png", dpi=150, facecolor=BG)
print("saved birthday.png")
