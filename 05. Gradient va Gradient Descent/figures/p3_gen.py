"""Generate the learning-rate comparison used in part 3."""
import matplotlib.pyplot as plt
import numpy as np

BLUE = "#0173B2"
ORANGE = "#DE8F05"
GREEN = "#029E73"


def trajectory(eta, steps=10):
    w = 0.0
    values = [w]
    for _ in range(steps):
        w = w - eta * 2 * (w - 4)
        values.append(w)
    return np.array(values)


settings = [
    (0.05, "Quá nhỏ: chậm", BLUE, 12, "0 → 0.4 → 0.76 → …"),
    (0.30, "Hợp lý: hội tụ", GREEN, 7, "0 → 2.4 → 3.36 → …"),
    (1.10, "Quá lớn: phân kỳ", ORANGE, 6, "0 → 8.8 → −1.76 → …"),
]

fig, axes = plt.subplots(1, 3, figsize=(10.6, 3.75), sharey=True)
x = np.linspace(-6, 13, 400)
for ax, (eta, title, color, steps, values) in zip(axes, settings):
    ws = trajectory(eta, steps)
    ax.plot(x, (x - 4) ** 2, color="#6c757d", lw=1.6, zorder=1)
    ax.plot(ws, (ws - 4) ** 2, "o-", color=color, lw=2.2, ms=4.5, zorder=2)
    ax.axvline(4, color="#555555", ls="--", lw=0.9)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("w", fontsize=11)
    ax.set_xlim(-6, 13)
    ax.set_ylim(-1, 31)
    ax.set_xticks([0, 4, 8, 12])
    ax.tick_params(labelsize=10)
    ax.grid(alpha=0.20)
    ax.text(0.04, 0.88, rf"$\eta={eta}$", transform=ax.transAxes, fontsize=11,
            bbox=dict(boxstyle="round,pad=.22", fc="white", ec="none", alpha=.85))
    ax.text(0.04, 0.74, "w: " + values, transform=ax.transAxes, fontsize=10,
            bbox=dict(boxstyle="round,pad=.18", fc="white", ec="none", alpha=.85))
axes[0].set_ylabel("Loss  L(w) = (w − 4)²", fontsize=11)
fig.tight_layout(w_pad=1.0)
fig.savefig("p3_learning_rates.png", dpi=200, bbox_inches="tight")


# Slide 14: a larger, uncluttered loss curve plus the numerical GD trace.
fig, (ax, table_ax) = plt.subplots(
    1, 2, figsize=(8.0, 4.0), gridspec_kw={"width_ratios": [1.65, 1]}
)
ws = trajectory(0.1, 5)
losses = (ws - 4) ** 2
x = np.linspace(-0.1, 4.55, 400)
ax.plot(x, (x - 4) ** 2, color=BLUE, lw=2.7, label="L(w) = (w − 4)²")
ax.plot(ws, losses, "o-", color=ORANGE, lw=2.1, ms=6, label="các bước GD")
for t, (w, loss) in enumerate(zip(ws[:4], losses[:4])):
    offset = (7, 8) if t != 3 else (7, -16)
    ax.annotate(f"t={t}", (w, loss), xytext=offset, textcoords="offset points", fontsize=10)
ax.set_xlim(-0.12, 4.55)
ax.set_ylim(-0.5, 17.4)
ax.set_xticks([0, 1, 2, 3, 4])
ax.set_yticks([0, 4, 8, 12, 16])
ax.set_xlabel("w", fontsize=12)
ax.set_ylabel("L(w)", fontsize=12)
ax.tick_params(labelsize=10)
ax.grid(alpha=0.2)
ax.legend(loc="upper right", fontsize=9, frameon=False)

table_ax.axis("off")
table_ax.set_title("Các bước đầu", fontsize=12, fontweight="bold", pad=10)
rows = [[str(t), f"{w:.3g}", f"{loss:.3g}"] for t, (w, loss) in enumerate(zip(ws[:4], losses[:4]))]
table = table_ax.table(cellText=rows, colLabels=["t", "$w_t$", "$L(w_t)$"],
                       cellLoc="center", colLoc="center", loc="center")
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1.15, 1.55)
for (row, col), cell in table.get_celld().items():
    if row == 0:
        cell.set_facecolor("#deecfa")
        cell.set_text_props(weight="bold")
    elif row % 2 == 0:
        cell.set_facecolor("#f5f5f5")
fig.tight_layout(w_pad=1.4)
fig.savefig("p3_many_steps.png", dpi=200, bbox_inches="tight")
