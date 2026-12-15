"""Box C of the birthday poster, explained slowly with 4 students -> pairs-shortcut.png"""
from vis_style import *

B = 364 / 365
FR = r"\left(\frac{364}{365}\right)"

GAP = max(abs(p_exact(n) - (1 - B ** (n * (n - 1) // 2))) for n in range(2, 61)) * 100
print('max gap, n = 2..60:', round(GAP, 3))
fig = new_fig(16, 22.6)
page_title(fig, "The pairs shortcut, one step at a time",
           "This is box C from the birthday poster. The goal: see why the chance that nobody shares a birthday "
           "is close to 364/365 raised to the number of pairs.",
           "Small example used all the way through: 4 students called A, B, C and D.")


def person(ax, x, y, name, new=False, r=0.36):
    dot(ax, x, y, r=r, fc=GREEN if new else "white", ec=GREEN_DK if new else INK, lw=1.6, z=5)
    ax.text(x, y - 0.02, name, ha="center", va="center", fontsize=12, fontweight="bold",
            color="white" if new else INK, zorder=6)


# ---------- 1. one pair ----------
heading(fig, LEFT, 2.6, 1, "Start with one pair", "Two students, A and B.")
ax = ax_units(fig, LEFT, 3.35, 4.6, 3.0)
ax.plot([1.3, 4.6], [2.75, 2.75], color=GREEN, lw=3.5, solid_capstyle="round", zorder=2)
person(ax, 1.3, 2.75, "A")
person(ax, 4.6, 2.75, "B", new=True)
ax.text(2.95, 3.5, r"$\frac{364}{365}$", ha="center", va="center", fontsize=22, color=INK)
ax.text(0.3, 1.45, "B can have any of the 364 days that", ha="left", va="center", fontsize=12, color=MUTED)
ax.text(0.3, 0.95, "are not A's birthday.", ha="left", va="center", fontsize=12, color=MUTED)
ax.text(0.3, 0.3, "Chance that one pair is different: 364/365.", ha="left", va="center", fontsize=12,
        fontweight="bold", color=INK)

# ---------- 2. new pairs ----------
X2 = 6.0
heading(fig, X2, 2.6, 2, "Each new student brings new pairs",
        "The newcomer (green) must be different from everyone already there: one “miss” for every new line.")
ax = ax_units(fig, X2, 3.35, 9.3, 3.0)
POS = {"A": (-0.95, 0.8), "B": (0.95, 0.8), "C": (0.95, -0.8), "D": (-0.95, -0.8)}
for i, cxm in enumerate((2.2, 6.5, 10.8)):
    here = "ABCD"[:i + 2]
    new = here[-1]
    cy = 2.95
    for a in range(len(here)):
        for b in range(a + 1, len(here)):
            p, q = POS[here[a]], POS[here[b]]
            isnew = here[b] == new
            ax.plot([cxm + p[0], cxm + q[0]], [cy + p[1], cy + q[1]], color=GREEN if isnew else GREY,
                    lw=3 if isnew else 1.5, solid_capstyle="round", zorder=2 if isnew else 1)
    for nm in here:
        person(ax, cxm + POS[nm][0], cy + POS[nm][1], nm, new=nm == new, r=0.33)
    k = i + 1
    ax.text(cxm, 1.2, f"{new} arrives: {k} new pair{'s' if k > 1 else ''}", ha="center", va="center",
            fontsize=12.5, fontweight="bold", color=INK)
    ax.text(cxm, 0.42, rf"chance of missing $\approx {FR}^{{{k}}}$", ha="center", va="center",
            fontsize=13, color=INK)

# ---------- 3. compare with exact ----------
heading(fig, LEFT, 7.2, 3, "Is that fair? Compare with the exact chance",
        "Exactly, the 3rd student has to avoid 2 days, which is 363/365. The shortcut says (364/365)². "
        "The two numbers are almost the same.")
ax = ax_units(fig, LEFT, 7.95, 14.5, 3.3)
cols = [0.4, 4.4, 7.4, 12.3, 17.4]
for x, h in zip(cols, ["New student", "New pairs", "Exact chance of missing", "Shortcut", "Difference"]):
    ax.text(x, 4.15, h, ha="left", va="center", fontsize=11.5, fontweight="bold", color=MUTED)
ax.plot([0.2, 20.1], [3.75, 3.75], color=GREY, lw=1.2)
rows = [("B, the 2nd student", 1), ("C, the 3rd student", 2), ("D, the 4th student", 3), ("the 23rd student", 22)]
for r, (name, k) in enumerate(rows):
    y = 3.2 - r * 0.85
    exact = (365 - k) / 365
    short = B ** k
    ax.text(cols[0], y, name, ha="left", va="center", fontsize=13, color=INK)
    ax.text(cols[1], y, str(k), ha="left", va="center", fontsize=13, color=INK)
    ax.text(cols[2], y, rf"$\frac{{{365 - k}}}{{365}}$  =  {exact:.5f}", ha="left", va="center", fontsize=14, color=INK)
    ax.text(cols[3], y, rf"${FR}^{{{k}}}$  =  {short:.5f}", ha="left", va="center", fontsize=14, color=INK)
    ax.text(cols[4], y, f"{short - exact:.5f}", ha="left", va="center", fontsize=13, color=MUTED)
    if r < len(rows) - 1:
        ax.plot([0.2, 20.1], [y - 0.43, y - 0.43], color=RULE, lw=0.8)

# ---------- 4. add the powers ----------
heading(fig, LEFT, 12.05, 4, "Multiply the chances: add the powers",
        "Same base, so the powers add. The rule you already know:")
ax = ax_units(fig, LEFT, 12.8, 7.0, 3.7)
ax.text(0.3, 4.55, r"$a^{2}\times a^{3}\ =\ (a\times a)\times(a\times a\times a)\ =\ a^{5}$", ha="left",
        va="center", fontsize=16, color=INK)
ax.plot([0.3, 9.4], [3.9, 3.9], color=RULE, lw=1)
ax.text(0.3, 3.4, "All 4 students are different when B, C and D all miss:", ha="left", va="center",
        fontsize=12, color=MUTED)
ax.text(0.3, 2.5, rf"${FR}^{{1}}\times{FR}^{{2}}\times{FR}^{{3}}$", ha="left", va="center", fontsize=18, color=INK)
rbox(ax, 0.2, 0.75, 9.2, 1.15, fc=GREEN_LT, ec=GREEN_MID, lw=1.2)
ax.text(0.5, 1.32, rf"$=\ {FR}^{{1+2+3}}\ =\ {FR}^{{6}}\ =\ {B ** 6:.4f}$", ha="left", va="center",
        fontsize=18, color=INK)
exact4 = 364 * 363 * 362 / 365 ** 3
ax.text(0.3, 0.3, f"The exact answer is {exact4:.4f}. Very close.", ha="left", va="center", fontsize=12, color=MUTED)

# ---------- 5. the power is the number of pairs ----------
X5 = 8.4
heading(fig, X5, 12.05, 5, "That power is the number of pairs",
        "1 + 2 + 3 = 6, and 4 students have exactly 6 pairs.")
ax = ax_units(fig, X5, 12.8, 6.9, 3.7)
cxm, cy = 1.75, 3.45
names = "ABCD"
for a in range(4):
    for b in range(a + 1, 4):
        p, q = POS[names[a]], POS[names[b]]
        ax.plot([cxm + p[0], cxm + q[0]], [cy + p[1], cy + q[1]], color=GREEN, lw=2.6, solid_capstyle="round", zorder=2)
for nm in names:
    person(ax, cxm + POS[nm][0], cy + POS[nm][1], nm, r=0.33)
ax.text(3.9, 4.25, "AB   AC   AD", ha="left", va="center", fontsize=14, fontweight="bold", color=INK)
ax.text(3.9, 3.6, "BC   BD", ha="left", va="center", fontsize=14, fontweight="bold", color=INK)
ax.text(3.9, 2.95, "CD", ha="left", va="center", fontsize=14, fontweight="bold", color=INK)
ax.text(6.9, 3.6, "6 pairs", ha="left", va="center", fontsize=17, fontweight="bold", color=INK)
ax.text(0.3, 1.75, r"For $n$ students:  $1+2+\cdots+(n-1)\ =\ \sum_{k=1}^{n-1}k\ =\ \frac{n(n-1)}{2}$",
        ha="left", va="center", fontsize=14, color=INK)
rbox(ax, 0.2, 0.15, 9.2, 1.0, fc=GREEN_LT, ec=GREEN_MID, lw=1.2)
ax.text(0.5, 0.65, rf"chance nobody matches $\approx\ {FR}^{{\mathrm{{number\ of\ pairs}}}}$", ha="left",
        va="center", fontsize=15, color=INK)

# ---------- 6. whole class ----------
heading(fig, LEFT, 17.3, 6, "Does the shortcut work for a whole class?",
        "Chance of a shared birthday: the exact answer (multiply every fraction, Π) against the pairs shortcut.")
ax = ax_units(fig, LEFT, 18.05, 14.5, 2.35)
TW, TG = 3.74, 0.4
for i, n in enumerate((4, 10, 23, 40, 60)):
    x = i * (TW + TG)
    pairs = n * (n - 1) // 2
    hi = n == 23
    rbox(ax, x, 0.1, TW, 3.05, fc=GREEN_LT if hi else "white", ec=GREEN if hi else GREEN_MID, lw=2 if hi else 1.4)
    ax.text(x + 0.3, 2.65, f"{n} students", ha="left", va="center", fontsize=14.5, fontweight="bold", color=INK)
    ax.text(x + 0.3, 2.1, f"{pairs} pairs", ha="left", va="center", fontsize=12, color=MUTED)
    ax.text(x + 0.3, 1.3, "exact", ha="left", va="center", fontsize=12, color=MUTED)
    ax.text(x + TW - 0.3, 1.3, f"{p_exact(n) * 100:.1f}%", ha="right", va="center", fontsize=14.5,
            fontweight="bold", color=INK)
    ax.text(x + 0.3, 0.6, "shortcut", ha="left", va="center", fontsize=12, color=MUTED)
    ax.text(x + TW - 0.3, 0.6, f"{(1 - B ** pairs) * 100:.1f}%", ha="right", va="center", fontsize=14.5,
            fontweight="bold", color=INK)

footer(fig, 20.75, 1.55, "Box C in one sentence",
       ["Every pair of students is one chance for a match, and each pair misses with chance 364/365, "
        "so all the pairs miss with chance about (364/365) to the power “number of pairs”.",
        "It is “about” and not “exactly” because the pairs are not fully separate from each other. "
        f"Up to 60 students the gap is never more than {GAP:.1f} percentage points."])
save(fig, "pairs-shortcut.png")
