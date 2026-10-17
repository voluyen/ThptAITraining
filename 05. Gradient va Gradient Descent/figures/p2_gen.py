"""Hình minh họa cho phần 2: Đạo hàm và gradient."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUT = Path(__file__).parent
BLUE = "#0173B2"
ORANGE = "#DE8F05"
GREEN = "#029E73"
GRAY = "#595959"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def f(x):
    return (x - 3) ** 2


def tangent_plot():
    x = np.linspace(-0.2, 6.2, 500)
    fig, ax = plt.subplots(figsize=(7.8, 4.6), constrained_layout=True)
    ax.plot(x, f(x), color=BLUE, lw=2.8, label=r"$f(x)=(x-3)^2$")
    samples = [
        (0, ORANGE, r"$x=0$: $f'(x)=-6<0$"),
        (3, GREEN, r"$x=3$: $f'(x)=0$"),
        (5, ORANGE, r"$x=5$: $f'(x)=4>0$"),
    ]
    for x0, color, label in samples:
        y0 = f(x0)
        slope = 2 * (x0 - 3)
        xt = np.linspace(max(-0.2, x0 - 0.78), min(6.2, x0 + 0.78), 2)
        ax.plot(xt, y0 + slope * (xt - x0), color=color, lw=2, ls="--")
        ax.scatter([x0], [y0], color=color, s=50, zorder=3)
        if x0 == 0:
            ax.annotate(label, (x0, y0), xytext=(0.28, 7.2), color=ORANGE,
                        arrowprops={"arrowstyle": "-", "color": ORANGE}, fontsize=11)
        elif x0 == 3:
            ax.annotate(label, (x0, y0), xytext=(2.15, 3.0), color=GREEN,
                        arrowprops={"arrowstyle": "-", "color": GREEN}, fontsize=11)
        else:
            ax.annotate(label, (x0, y0), xytext=(4.0, 7.2), color=ORANGE,
                        arrowprops={"arrowstyle": "-", "color": ORANGE}, fontsize=11)
    ax.axhline(0, color="#999999", lw=0.8)
    ax.set(xlim=(-0.2, 6.2), ylim=(-1, 12), xlabel=r"$x$", ylabel=r"$f(x)$")
    ax.set_xticks([0, 1, 2, 3, 4, 5, 6])
    ax.legend(loc="upper center", frameon=False)
    ax.grid(alpha=0.2)
    fig.savefig(OUT / "p2_tangent.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def contour_plot():
    w = np.linspace(-0.6, 4.6, 300)
    b = np.linspace(-3.0, 2.2, 300)
    W, B = np.meshgrid(w, b)
    loss = (W - 2) ** 2 + (B + 1) ** 2
    point = np.array([0.2, 0.8])
    grad = 2 * (point - np.array([2.0, -1.0]))
    descent = -grad

    fig, ax = plt.subplots(figsize=(7.8, 5.6), constrained_layout=True)
    levels = [0.25, 0.7, 1.5, 3, 5, 8, 12, 17]
    cs = ax.contour(W, B, loss, levels=levels, colors=BLUE, linewidths=1.15)
    ax.scatter(2, -1, color=GREEN, s=56, zorder=4)
    ax.annotate("cực tiểu", (2, -1), xytext=(2.35, -1.55), color=GREEN, fontsize=12)
    ax.scatter(*point, color=ORANGE, s=56, zorder=5)
    ax.annotate(r"$\theta=(w,b)$", point, xytext=(-0.45, 1.45), color=ORANGE, fontsize=12)
    scale = 0.25
    ax.annotate("", xy=point + scale * grad, xytext=point,
                arrowprops={"arrowstyle": "->", "lw": 2.4, "color": ORANGE})
    ax.annotate(r"$\nabla L$", point + scale * grad, xytext=(5, 4),
                textcoords="offset points", color=ORANGE, fontsize=12)
    ax.annotate("", xy=point + scale * descent, xytext=point,
                arrowprops={"arrowstyle": "->", "lw": 2.4, "color": GREEN})
    ax.annotate(r"$-\nabla L$", point + scale * descent, xytext=(-43, -12),
                textcoords="offset points", color=GREEN, fontsize=12)
    ax.set(xlim=(-0.6, 4.6), ylim=(-3, 2.2), xlabel=r"trọng số $w$", ylabel=r"bias $b$")
    ax.set_aspect("equal", adjustable="box")
    ax.grid(alpha=0.16)
    fig.savefig(OUT / "p2_gradient_contour.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    tangent_plot()
    contour_plot()
