"""The pigeonhole principle and what it says about birthdays -> pigeonhole.png"""
from vis_style import *

fig = new_fig(16, 19.2)
page_title(fig, "The pigeonhole principle",
           "If there are more pigeons than holes, at least one hole must hold two or more pigeons.",
           "It sounds too obvious to be useful, but it proves things for certain, with no calculation at all.")

PIG = {1: [(0, 0)], 2: [(-0.27, 0), (0.27, 0)], 3: [(-0.27, -0.22), (0.27, -0.22), (0, 0.25)],
       4: [(-0.27, -0.27), (0.27, -0.27), (-0.27, 0.27), (0.27, 0.27)]}


def hole(ax, x, y, n, size=1.25, crowded=None, r=0.2):
    crowded = n >= 2 if crowded is None else crowded
    rbox(ax, x, y, size, size, fc=GREEN_LT if crowded else "white", ec=GREEN if crowded else GREY,
         lw=2 if crowded else 1.4)
    for dx, dy in PIG.get(n, []):
        dot(ax, x + size / 2 + dx, y + size / 2 + dy, r=r, fc=GREEN if crowded else "white",
            ec=GREEN_DK if crowded else INK)


# ---------- 1. every way to place 4 pigeons in 3 holes ----------
heading(fig, LEFT, 2.5, 1, "Put 4 pigeons into 3 holes",
        "Circles are pigeons, boxes are holes. These are all the ways to share them out. "
        "Every way has a crowded hole (green).")
ax = ax_units(fig, LEFT, 3.2, 14.5, 2.9)
ways = [(2, 1, 1), (2, 2, 0), (3, 1, 0), (4, 0, 0)]
S, G = 1.25, 0.15
GW = 3 * S + 2 * G
GG = (20.1 - 4 * GW) / 3
for i, way in enumerate(ways):
    gx = 0.1 + i * (GW + GG)
    for j, n in enumerate(way):
        hole(ax, gx + j * (S + G), 1.55, n)
    ax.text(gx + GW / 2, 3.35, f"Way {i + 1}", ha="center", va="center", fontsize=11.5, color=MUTED)
    ax.text(gx + GW / 2, 0.95, " + ".join(map(str, way)), ha="center", va="center", fontsize=15,
            fontweight="bold", color=INK)
    ax.text(gx + GW / 2, 0.4, f"biggest hole has {max(way)}", ha="center", va="center", fontsize=11.5, color=MUTED)

# ---------- 2. why ----------
heading(fig, LEFT, 7.0, 2, "Why it can never be avoided",
        "Try your best to keep them apart: one pigeon per hole.")
ax = ax_units(fig, LEFT, 7.75, 6.6, 3.6)
for j in range(3):
    hole(ax, 0.2 + j * 1.4, 3.3, 1)
dot(ax, 6.3, 3.92, r=0.24, fc=GREEN, ec=GREEN_DK)
ax.annotate("", xy=(4.35, 3.92), xytext=(5.9, 3.92), arrowprops=dict(arrowstyle="->", color=INK, lw=1.4))
ax.text(6.3, 4.55, "4th pigeon", ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK)
ax.text(5.1, 4.25, "?", ha="center", va="center", fontsize=15, fontweight="bold", color=INK)
ax.text(0.2, 2.6, "All 3 holes are taken, so the 4th pigeon must share.", ha="left", va="center",
        fontsize=12.5, fontweight="bold", color=INK)
rbox(ax, 0.2, 0.25, 8.8, 1.75, fc=GREEN_LT, ec=GREEN_MID, lw=1.2)
ax.text(0.55, 1.45, "The rule:  more pigeons than holes  →  some hole has 2 or more.", ha="left", va="center",
        fontsize=12.5, fontweight="bold", color=INK)
ax.text(0.55, 0.8, "With n pigeons and m holes, it must happen whenever n > m.", ha="left", va="center",
        fontsize=12, color=MUTED)

# ---------- 3. birth months ----------
X3 = 8.1
heading(fig, X3, 7.0, 3, "Try it with birth months", "Holes = the 12 months. Pigeons = the students.")
ax = ax_units(fig, X3, 7.75, 7.2, 3.6, upi=1.9)
ML = "JFMAMJJASOND"
cx = [1.0 + i * 1.03 for i in range(12)]
ax.text(0.45, 6.45, "13 students: one per month uses up 12, so the 13th must share a month.",
        ha="left", va="center", fontsize=11.5, fontweight="bold", color=INK)
for i, x in enumerate(cx):
    ax.text(x, 4.55, ML[i], ha="center", va="center", fontsize=11, color=MUTED)
    dot(ax, x, 5.1, r=0.2)
dot(ax, cx[4], 5.62, r=0.2, fc=GREEN, ec=GREEN_DK)
ax.plot([0.45, 12.9], [3.95, 3.95], color=RULE, lw=1)
ax.text(0.45, 3.45, "40 students: 3 per month uses up 36. The other 4 make some month hold 4 or more.",
        ha="left", va="center", fontsize=11.5, fontweight="bold", color=INK)
for i, x in enumerate(cx):
    ax.text(x, 0.4, ML[i], ha="center", va="center", fontsize=11, color=MUTED)
    for r in range(3):
        dot(ax, x, 0.95 + r * 0.5, r=0.2)
    if i < 4:
        dot(ax, x, 0.95 + 3 * 0.5, r=0.2, fc=GREEN, ec=GREEN_DK)

# ---------- 4. certain vs likely ----------
heading(fig, LEFT, 12.2, 4, "Birthdays: certain versus likely",
        "Holes = the 365 possible birthdays. With 366 students a shared birthday is certain. "
        "But it becomes likely much, much sooner.")
ax = ax_plot(fig, LEFT + 0.75, 13.1, 13.6, 3.4)
ns = list(range(1, 367))
ps = [p_exact(n) * 100 for n in ns]
ax.fill_between(ns, ps, color=GREEN_LT, zorder=1)
ax.plot(ns, ps, color=GREEN, lw=2.6, zorder=3, solid_capstyle="round")
for n, tx, ty, lab, ha in ((23, 40, 36, f"23 students: {p_exact(23) * 100:.1f}%", "left"),
                           (57, 78, 70, f"57 students: {p_exact(57) * 100:.0f}%", "left"),
                           (366, 366, 124, "366 students: 100%, guaranteed by the pigeonhole principle", "right")):
    ax.plot([n], [p_exact(n) * 100], marker="o", ms=11, mfc=GREEN_DK, mec=BG, mew=2, zorder=5, clip_on=False)
    ax.annotate(lab, xy=(n, p_exact(n) * 100), xytext=(tx, ty), fontsize=13, fontweight="bold", color=INK,
                ha=ha, va="center", arrowprops=dict(arrowstyle="-", color=MUTED, lw=1, shrinkA=2, shrinkB=7))
ax.text(215, 62, "From about 70 students up to 365 the chance is above 99.9%.\n"
        "It is still not certain: all of them could be different.", ha="center", va="center",
        fontsize=12, color=MUTED)
ax.set_xlim(0, 380)
ax.set_ylim(0, 135)
ax.set_xticks([0, 50, 100, 150, 200, 250, 300, 350])
ax.set_xticklabels([str(v) for v in (0, 50, 100, 150, 200, 250, 300, 350)], fontsize=12, color=INK)
ax.set_yticks([0, 50, 100])
ax.set_yticklabels(["0%", "50%", "100%"], fontsize=11, color=MUTED)
ax.set_xlabel("students in the room", fontsize=12, color=MUTED, labelpad=8)
ax.grid(axis="y", color=RULE, lw=0.8, zorder=0)
ax.axhline(0, color=GREY, lw=1.2)

footer(fig, 17.2, 1.55, "Two different questions",
       ["When is a shared birthday CERTAIN?  The pigeonhole principle answers: at 366 students.",
        "When is it LIKELY?  Probability answers: at only 23 students, because 23 students already make 253 pairs."],
       note="Uses 365 possible birthdays. If you count 29 February there are 366 holes, so certainty needs 367 students.")
save(fig, "pigeonhole.png")
