"""Visual explanation of C(n,2) and its link to triangular numbers -> nc2.png"""
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

BG = "#fbfbf9"
INK = "#1c2526"
MUTED = "#6b7477"
RULE = "#d9dcd8"
GREY = "#c3c8c4"
GREEN = "#1f9d55"
GREEN_DK = "#14653a"
GREEN_LT = "#dff3e6"
GREEN_MID = "#a9dcbc"

plt.rcParams["font.family"] = ["Segoe UI", "DejaVu Sans"]
plt.rcParams["mathtext.fontset"] = "dejavusans"

NAMES = "ABCDE"
N = 5


def ring(n, r=1.0):
    return [(r * math.cos(math.pi / 2 - 2 * math.pi * i / n),
             r * math.sin(math.pi / 2 - 2 * math.pi * i / n)) for i in range(n)]


def blank(ax):
    ax.set_aspect("equal")
    ax.axis("off")


def heading(spec, num, title, sub):
    bb = spec.get_position(fig)
    x, y = bb.x0, bb.y1
    fig.text(x + 0.009, y + 0.047, f"{num}", fontsize=13, fontweight="bold",
             color="white", ha="center", va="center",
             bbox=dict(boxstyle="circle,pad=0.32", fc=GREEN, ec="none"))
    fig.text(x + 0.03, y + 0.047, title, fontsize=16.5, fontweight="bold",
             color=INK, ha="left", va="center")
    fig.text(x + 0.03, y + 0.02, sub, fontsize=11.5, color=MUTED, ha="left", va="center")


def node(ax, x, y, label, fc="white", ec=INK, tc=INK, r=0.17, fs=12):
    ax.add_patch(Circle((x, y), r, fc=fc, ec=ec, lw=1.6, zorder=5))
    ax.text(x, y - 0.01, label, ha="center", va="center", fontsize=fs,
            fontweight="bold", color=tc, zorder=6)


fig = plt.figure(figsize=(16, 12), facecolor=BG)
gs = fig.add_gridspec(2, 2, left=0.045, right=0.965, top=0.815, bottom=0.185,
                      hspace=0.36, wspace=0.10, width_ratios=[1, 1.4])

fig.text(0.045, 0.955, "n choose 2: counting pairs", fontsize=30, fontweight="bold",
         color=INK, ha="left", va="center")
fig.text(0.045, 0.915, "How many ways can you pick 2 things out of n when order doesn't matter?  "
         "Example throughout: 5 people, A to E.", fontsize=13.5, color=MUTED, ha="left", va="center")

# ---------- 1. every pair is a line ----------
ax = fig.add_subplot(gs[0, 0])
blank(ax)
heading(gs[0, 0], 1, "Every pair is one line", "Join every two people once. Count the lines: 10.")
P = ring(N)
for i in range(N):
    for j in range(i + 1, N):
        hi = (i, j) == (0, 2)
        ax.plot([P[i][0], P[j][0]], [P[i][1], P[j][1]], color=GREEN_DK if hi else GREEN,
                lw=5 if hi else 2, solid_capstyle="round", zorder=3 if hi else 2,
                alpha=1 if hi else 0.75)
for (x, y), nm in zip(P, NAMES):
    node(ax, x, y, nm)
ax.plot([1.55, 1.95], [0.45, 0.45], color=GREEN_DK, lw=5, solid_capstyle="round")
ax.text(2.1, 0.45, "one pair: {A, C}", fontsize=12, fontweight="bold", color=INK, ha="left", va="center")
ax.text(2.1, 0.2, "{C, A} is the same pair,\nso it is not counted again", fontsize=11, color=MUTED,
        ha="left", va="top")
ax.set_xlim(-1.75, 3.9)
ax.set_ylim(-1.15, 1.3)

# ---------- 2. count without repeats ----------
ax = fig.add_subplot(gs[0, 1])
ax.axis("off")
heading(gs[0, 1], 2, "Count them without repeats",
        "Go person by person. Each one only adds lines to people not yet counted.")
sub = gs[0, 1].subgridspec(1, 4, wspace=0.08)
Pm = ring(N)
for k in range(4):
    a = fig.add_subplot(sub[0, k])
    blank(a)
    for i in range(k):
        for j in range(i + 1, N):
            a.plot([Pm[i][0], Pm[j][0]], [Pm[i][1], Pm[j][1]], color=GREY, lw=1.4, zorder=1)
    for j in range(k + 1, N):
        a.plot([Pm[k][0], Pm[j][0]], [Pm[k][1], Pm[j][1]], color=GREEN, lw=3,
               solid_capstyle="round", zorder=2)
    for i, ((x, y), nm) in enumerate(zip(Pm, NAMES)):
        if i == k:
            node(a, x, y, nm, fc=GREEN, ec=GREEN_DK, tc="white", r=0.2, fs=11)
        elif i < k:
            node(a, x, y, nm, fc="#eceeeb", ec=GREY, tc=MUTED, r=0.2, fs=11)
        else:
            node(a, x, y, nm, r=0.2, fs=11)
    a.set_xlim(-1.35, 1.35)
    a.set_ylim(-1.75, 1.3)
    new = N - 1 - k
    a.text(0, -1.5, f"{NAMES[k]} adds {new}", ha="center", va="center", fontsize=13,
           fontweight="bold", color=INK)
ax.text(0.5, 0.04, "4  +  3  +  2  +  1   =   10        (E adds 0: everyone is already joined to E)",
        transform=ax.transAxes, ha="center", va="center", fontsize=13, color=INK)

# ---------- 3. the grid: why n(n-1)/2 ----------
ax = fig.add_subplot(gs[1, 0])
blank(ax)
heading(gs[1, 0], 3, "Why the formula is n(n − 1) / 2",
        "List every first pick against every second pick, then remove the fakes.")
g = 0.05
for r in range(N):
    for c in range(N):
        x, y = c, N - 1 - r
        if r == c:
            fc, tc, lab, fw = "#eceeeb", "#9aa19c", "×", "normal"
        elif r < c:
            fc, tc, lab, fw = GREEN, "white", NAMES[r] + NAMES[c], "bold"
        else:
            fc, tc, lab, fw = GREEN_LT, "#7fa98e", NAMES[r] + NAMES[c], "normal"
        ax.add_patch(FancyBboxPatch((x + g, y + g), 1 - 2 * g, 1 - 2 * g,
                                    boxstyle="round,pad=0,rounding_size=0.1", fc=fc, ec="none"))
        ax.text(x + 0.5, y + 0.48, lab, ha="center", va="center", fontsize=11.5,
                color=tc, fontweight=fw)
for i, nm in enumerate(NAMES):
    ax.text(i + 0.5, N + 0.3, nm, ha="center", va="center", fontsize=12, fontweight="bold", color=INK)
    ax.text(-0.35, N - 1 - i + 0.48, nm, ha="center", va="center", fontsize=12, fontweight="bold", color=INK)
ax.text(2.5, N + 0.85, "second pick", ha="center", va="center", fontsize=10.5, color=MUTED)
ax.text(-0.95, 2.5, "first pick", ha="center", va="center", fontsize=10.5, color=MUTED, rotation=90)

lx = 5.75
rows = [
    (4.45, None, "5 × 5 = 25 cells", "n × n"),
    (3.35, "#eceeeb", "− 5 self-pairs  →  20", "n(n − 1)"),
    (2.25, GREEN_LT, "÷ 2, since BA is AB again", "each pair shows up twice"),
    (1.15, GREEN, "= 10 real pairs", "n(n − 1) / 2"),
]
for y, sw, main, note in rows:
    if sw:
        ax.add_patch(FancyBboxPatch((lx, y - 0.2), 0.4, 0.4,
                                    boxstyle="round,pad=0,rounding_size=0.08", fc=sw,
                                    ec=RULE if sw != GREEN else "none", lw=0.8))
    ax.text(lx + 0.62, y + 0.13, main, ha="left", va="center", fontsize=12.5,
            fontweight="bold", color=INK)
    ax.text(lx + 0.62, y - 0.3, note, ha="left", va="center", fontsize=11, color=MUTED)
ax.text(lx + 0.62, 0.12, "Staircase rows: 4, 3, 2, 1",
        ha="left", va="center", fontsize=11, color=MUTED)
ax.set_xlim(-1.3, 11.4)
ax.set_ylim(-0.15, 6.15)

# ---------- 4. triangular numbers ----------
ax = fig.add_subplot(gs[1, 1])
blank(ax)
heading(gs[1, 1], 4, "That staircase is a triangular number",
        "Each newcomer pairs with everyone already there, adding one more row to the triangle.")
x0 = 0.0
gap = 2.1
for k in range(1, 6):          # k rows  ->  n = k + 1 people
    n = k + 1
    cx = x0 + (k - 1) / 2
    for r in range(1, k + 1):
        yy = k - r             # bottom row at y = 0
        for d in range(r):
            xx = cx - (r - 1) / 2 + d
            new = r == k
            ax.add_patch(Circle((xx, yy * 0.9), 0.34, fc=GREEN if new else GREEN_MID,
                                ec=GREEN_DK if new else "none", lw=1.2))
    ax.text(cx, -1.15, f"n = {n}", ha="center", va="center", fontsize=11.5, color=MUTED)
    ax.text(cx, -2.25, rf"$\binom{{{n}}}{{2}}$ = {k * (k + 1) // 2}", ha="center", va="center",
            fontsize=15, color=INK, fontweight="bold")
    ax.text(cx, -3.3, rf"$T_{{{k}}}$", ha="center", va="center", fontsize=13, color=MUTED)
    if k < 5:
        ax.text(x0 + (k - 1) + gap / 2 + 0.05, 0.02, f"+{k + 1}", ha="center", va="center",
                fontsize=12.5, fontweight="bold", color=INK)
    x0 += (k - 1) + gap
ax.add_patch(Circle((-0.2, 4.05), 0.26, fc=GREEN, ec=GREEN_DK, lw=1.2))
ax.text(0.3, 4.05, "new pairs from the newest person", ha="left", va="center",
        fontsize=11, color=MUTED)
ax.set_xlim(-1.2, 21.6)
ax.set_ylim(-3.9, 4.6)

# ---------- footer: the identity ----------
fig.patches.append(FancyBboxPatch((0.045, 0.03), 0.92, 0.105, transform=fig.transFigure,
                                  boxstyle="round,pad=0,rounding_size=0.012",
                                  fc=GREEN_LT, ec=GREEN_MID, lw=1.2))
fig.text(0.07, 0.0825,
         r"$\binom{n}{2}\ =\ \frac{n(n-1)}{2}\ =\ 1+2+3+\cdots+(n-1)\ =\ T_{n-1}$",
         fontsize=25, color=INK, ha="left", va="center")
fig.text(0.945, 0.096, "Choosing 2 out of n gives the (n − 1)th triangular number.",
         fontsize=13.5, fontweight="bold", color=INK, ha="right", va="center")
fig.text(0.945, 0.066, "1, 3, 6, 10, 15, 21, 28, …   for n = 2, 3, 4, 5, 6, 7, 8, …",
         fontsize=12.5, color=MUTED, ha="right", va="center")

fig.savefig("nc2.png", dpi=170, facecolor=BG)
print("saved nc2.png")
