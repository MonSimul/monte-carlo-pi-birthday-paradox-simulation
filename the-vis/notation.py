"""Sigma and Pi notation for beginners -> notation.png"""
from vis_style import *

fig = new_fig(16, 13.2)
page_title(fig, "Σ and Π: short ways to write long sums and products",
           "Σ (capital sigma) means add.  Π (capital pi) means multiply.  "
           "The small numbers say where to start and where to stop.")

P23_NO = 1 - p_exact(23)
UPI = 1.3
CW, CH = 6.95, 8.7


def boxes_row(ax, y, lead, terms, labels, op, result, bh=1.0, fs=15):
    ax.text(0.45, y, lead, ha="left", va="center", fontsize=19, color=INK)
    x = 2.05
    for i, (t, lb) in enumerate(zip(terms, labels)):
        if t is None:
            ax.text(x + 0.3, y, "…", ha="center", va="center", fontsize=17, color=INK)
            w = 0.5
        else:
            w = 0.74
            rbox(ax, x, y - bh / 2, w, bh, fc=GREEN_LT, ec=GREEN_MID, lw=1.2, r=0.1)
            ax.text(x + w / 2, y, t, ha="center", va="center", fontsize=fs, color=INK)
            ax.text(x + w / 2, y + bh / 2 + 0.28, lb, ha="center", va="center", fontsize=9.5, color=MUTED)
        if i < len(terms) - 1:
            ax.text(x + w + 0.15, y, op, ha="center", va="center", fontsize=15, fontweight="bold", color=GREEN_DK)
        x += w + 0.3
    ax.text(x - 0.05, y, f"=  {result}", ha="left", va="center", fontsize=14.5, fontweight="bold", color=INK)


def column(x_in, num, sym, title, op, stop, rule_note, ex1, ex2, ex2_caption):
    ax = ax_units(fig, x_in, 2.35, CW, CH, upi=UPI)
    Wd, Hd = CW * UPI, CH * UPI
    rbox(ax, 0.05, 0.05, Wd - 0.1, Hd - 0.1, fc="white", ec=GREEN_MID, lw=1.4, r=0.2, z=0)
    ax.text(0.75, Hd - 0.8, str(num), fontsize=13, fontweight="bold", color="white", ha="center", va="center",
            bbox=dict(boxstyle="circle,pad=0.32", fc=GREEN, ec="none"))
    ax.text(1.25, Hd - 0.8, title, fontsize=17, fontweight="bold", color=INK, ha="left", va="center")
    # anatomy
    sy = Hd - 3.15
    ax.text(1.7, sy, sym, fontsize=62, color=GREEN_DK, ha="center", va="center")
    ax.text(1.7, sy + 1.28, stop, fontsize=17, color=INK, ha="center", va="center")
    ax.text(1.7, sy - 1.3, "k = 1", fontsize=17, color=INK, ha="center", va="center")
    ax.text(2.85, sy, "$k$", fontsize=34, color=INK, ha="center", va="center")
    for yy, x0, lab in ((sy + 1.28, 2.1, f"stop when k reaches {stop}"),
                        (sy, 3.3, rule_note),
                        (sy - 1.3, 2.5, "start at k = 1, then go up by 1 each time")):
        ax.plot([x0, 4.15], [yy, yy], color=MUTED, lw=1)
        ax.text(4.3, yy, lab, fontsize=11.5, color=MUTED, ha="left", va="center")
    # examples
    y1 = Hd - 6.25
    ax.plot([0.45, Wd - 0.45], [y1 + 1.25, y1 + 1.25], color=RULE, lw=1)
    ax.text(0.45, y1 + 0.85, "A small example", fontsize=11.5, fontweight="bold", color=MUTED, ha="left", va="center")
    boxes_row(ax, y1 - 0.25, *ex1)
    y2 = y1 - 2.9
    ax.plot([0.45, Wd - 0.45], [y2 + 1.55, y2 + 1.55], color=RULE, lw=1)
    ax.text(0.45, y2 + 1.15, "In the birthday problem", fontsize=11.5, fontweight="bold", color=MUTED,
            ha="left", va="center")
    boxes_row(ax, y2 - 0.1, *ex2)
    ax.text(0.45, y2 - 1.25, ex2_caption, fontsize=12, color=INK, ha="left", va="center")


kl = ["k = 1", "k = 2", "k = 3", "k = 4"]
column(LEFT, 1, "Σ", "Σ means “add them all up”", "+", "4", "the rule: what to write for each k",
       (r"$\sum_{k=1}^{4}k$", ["1", "2", "3", "4"], kl, "+", "10"),
       (r"$\sum_{k=1}^{22}k$", ["1", "2", "3", None, "22"], ["k = 1", "k = 2", "k = 3", "", "k = 22"], "+", "253"),
       "This is the number of pairs among 23 students.")
column(LEFT + CW + 0.6, 2, "Π", "Π means “multiply them all”", "×", "4", "the rule: what to write for each k",
       (r"$\prod_{k=1}^{4}k$", ["1", "2", "3", "4"], kl, "×", "24"),
       (r"$\prod_{k=1}^{23}P_k$", [r"$\frac{365}{365}$", r"$\frac{364}{365}$", r"$\frac{363}{365}$", None,
                                   r"$\frac{343}{365}$"],
        ["k = 1", "k = 2", "k = 3", "", "k = 23"], "×", f"{P23_NO:.3f}", 1.15, 17),
       "This is the chance that 23 students all have different birthdays.")

footer(fig, 11.45, 1.25, "How to read both of them",
       ["Start with the bottom number, write the rule, go up by 1 each time, and stop at the top number.  "
        "Σ joins the pieces with +.  Π joins them with ×."])
save(fig, "notation.png")
