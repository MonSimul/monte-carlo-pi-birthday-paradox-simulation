"""Shared look for the math-vis images. All positions are in inches from the top-left."""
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

LEFT = 0.8


def new_fig(w, h):
    return plt.figure(figsize=(w, h), facecolor=BG)


def _wh(fig):
    return fig.get_size_inches()


def ftext(fig, x, top, s, **kw):
    W, H = _wh(fig)
    kw.setdefault("color", INK)
    kw.setdefault("ha", "left")
    kw.setdefault("va", "center")
    return fig.text(x / W, 1 - top / H, s, **kw)


def page_title(fig, title, sub1, sub2=None):
    ftext(fig, LEFT, 0.8, title, fontsize=32, fontweight="bold")
    ftext(fig, LEFT, 1.38, sub1, fontsize=14.5)
    if sub2:
        ftext(fig, LEFT, 1.72, sub2, fontsize=13, color=MUTED)


def heading(fig, x, top, num, title, sub=None):
    ftext(fig, x + 0.16, top, str(num), fontsize=13, fontweight="bold", color="white", ha="center",
          bbox=dict(boxstyle="circle,pad=0.32", fc=GREEN, ec="none"))
    ftext(fig, x + 0.5, top, title, fontsize=17, fontweight="bold")
    if sub:
        ftext(fig, x + 0.5, top + 0.33, sub, fontsize=12, color=MUTED)


def ax_units(fig, x, top, w, h, upi=1.4):
    """Blank drawing area. 1 data unit = 1/upi inch, so shapes keep their proportions."""
    W, H = _wh(fig)
    ax = fig.add_axes([x / W, 1 - (top + h) / H, w / W, h / H], facecolor=BG)
    ax.axis("off")
    ax.set_xlim(0, w * upi)
    ax.set_ylim(0, h * upi)
    return ax


def ax_plot(fig, x, top, w, h):
    W, H = _wh(fig)
    ax = fig.add_axes([x / W, 1 - (top + h) / H, w / W, h / H], facecolor=BG)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    ax.set_axisbelow(True)
    return ax


def rbox(ax, x, y, w, h, fc="white", ec=GREEN_MID, lw=1.4, r=0.14, z=1):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, zorder=z)
    ax.add_patch(p)
    return p


def dot(ax, x, y, r=0.2, fc="white", ec=INK, lw=1.4, z=3):
    ax.add_patch(Circle((x, y), r, fc=fc, ec=ec, lw=lw, zorder=z))


def footer(fig, top, h, title, lines, note=None):
    W, H = _wh(fig)
    fig.patches.append(FancyBboxPatch((LEFT / W, 1 - (top + h) / H), (W - LEFT - 0.7) / W, h / H,
                                      transform=fig.transFigure, boxstyle="round,pad=0,rounding_size=0.008",
                                      fc=GREEN_LT, ec=GREEN_MID, lw=1.2))
    ftext(fig, LEFT + 0.35, top + 0.42, title, fontsize=17, fontweight="bold")
    for i, ln in enumerate(lines):
        ftext(fig, LEFT + 0.35, top + 0.82 + 0.34 * i, ln, fontsize=13.2)
    if note:
        ftext(fig, LEFT, top + h + 0.28, note, fontsize=10.5, color=MUTED)


def p_exact(n, days=365):
    p = 1.0
    for k in range(n):
        p *= (days - k) / days
    return 1 - p


def save(fig, name, dpi=150):
    fig.savefig(name, dpi=dpi, facecolor=BG)
    print("saved", name)
