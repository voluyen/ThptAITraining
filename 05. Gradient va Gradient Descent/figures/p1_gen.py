import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 18})
rng = np.random.default_rng(12)
fig, axes = plt.subplots(1, 2, figsize=(11.2, 3.55), constrained_layout=True)

# Hồi quy: giá nhà theo diện tích.
x = np.array([38, 48, 57, 67, 76, 88, 101, 112])
y = 0.72 * x + 14 + rng.normal(0, 5, len(x))
axes[0].scatter(x, y, s=44, color="#0173B2", edgecolor="white", linewidth=0.6,
                label="mẫu dữ liệu", zorder=3)
xx = np.linspace(30, 120, 100)
axes[0].plot(xx, 0.72 * xx + 14, color="#DE8F05", lw=2.3, label="mô hình")
axes[0].set_title("Hồi quy: giá nhà", fontsize=19, pad=9)
axes[0].set_xlabel("Diện tích (m²)", fontsize=17)
axes[0].set_ylabel("Giá (trăm triệu đồng)", fontsize=17)
axes[0].set_xlim(30, 120)
axes[0].set_ylim(25, 110)
axes[0].legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.27),
               ncol=2, fontsize=15, columnspacing=1.2)

# Phân loại: spam và không spam.
n = 18
a = rng.normal([1.9, 2.8], [0.48, 0.50], (n, 2))
b = rng.normal([4.5, 1.35], [0.52, 0.43], (n, 2))
axes[1].scatter(a[:, 0], a[:, 1], s=42, color="#0173B2", edgecolor="white", linewidth=0.6,
                label="Không spam", zorder=3)
axes[1].scatter(b[:, 0], b[:, 1], s=42, marker="s", color="#DE8F05", edgecolor="white", linewidth=0.6,
                label="Spam", zorder=3)
axes[1].plot([1.1, 5.5], [1.0, 3.6], "--", color="#029E73", lw=2, label="ranh giới")
axes[1].set_title("Phân loại: email spam?", fontsize=19, pad=9)
axes[1].set_xlabel("Số từ khóa quảng cáo", fontsize=17)
axes[1].set_ylabel("Tỉ lệ ký tự đặc biệt", fontsize=17)
axes[1].set_xlim(0.8, 5.9)
axes[1].set_ylim(0.45, 5.2)
axes[1].legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.27),
               ncol=3, fontsize=13, columnspacing=0.7, handletextpad=0.35)

for ax in axes:
    ax.tick_params(labelsize=14)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(alpha=0.18)

fig.savefig("figures/p1_regression_classification.png", dpi=200, bbox_inches="tight", pad_inches=0.06)
