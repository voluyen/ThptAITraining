"""Generate the PNG figures used by main.tex.

Run from this folder:  ../../.venv/bin/python make_figures.py
Every figure is written next to this script at 150 dpi with a white background.
"""

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# DejaVu Sans is matplotlib's default and covers Vietnamese diacritics.
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.grid"] = False
plt.rcParams["savefig.facecolor"] = "white"

CSV = "../data/diem_hocsinh.csv"
DPI = 150

# Palette matching the npA..npE colors defined in main.tex
C_A = "#4DC7BE"
C_C = "#3AC7EB"
C_D = "#2A8CCE"
C_E = "#16477C"
C_WARN = "#E67828"


def save(fig, name):
    fig.savefig(name, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name)


# --------------------------------------------------------------------
# 1. A table of numbers vs the same data drawn as a chart
# --------------------------------------------------------------------
def fig_bang_vs_bieudo():
    thang = np.arange(1, 13)
    luot = [120, 135, 128, 160, 205, 240, 268, 255, 310, 352, 390, 455]

    fig, (ax_t, ax_c) = plt.subplots(1, 2, figsize=(11, 4))

    ax_t.axis("off")
    rows = [[str(t), str(v)] for t, v in zip(thang, luot)]
    table = ax_t.table(cellText=rows, colLabels=["Tháng", "Lượt truy cập"],
                       loc="center", cellLoc="center")
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 1.15)
    for j in range(2):
        cell = table[0, j]
        cell.set_facecolor(C_E)
        cell.set_text_props(color="white", weight="bold")
    ax_t.set_title("Nhìn bảng số", fontsize=13, weight="bold", pad=16)

    ax_c.plot(thang, luot, marker="o", color=C_D, linewidth=2.2)
    ax_c.set_title("Nhìn biểu đồ", fontsize=13, weight="bold", pad=16)
    ax_c.set_xlabel("Tháng")
    ax_c.set_ylabel("Lượt truy cập")
    ax_c.set_xticks(thang)
    ax_c.grid(alpha=0.3)
    ax_c.annotate("tăng đều suốt cả năm",
                  xy=(9, 310), xytext=(3.2, 380),
                  fontsize=11, color=C_WARN, weight="bold",
                  arrowprops=dict(arrowstyle="->", color=C_WARN, lw=1.8))

    save(fig, "bang_vs_bieudo.png")


# --------------------------------------------------------------------
# 2. Anatomy of a plot: which method draws which part
# --------------------------------------------------------------------
def fig_anatomy():
    x = np.linspace(0, 10, 40)

    fig, ax = plt.subplots(figsize=(9, 5.2))
    fig.subplots_adjust(left=0.12, right=0.78, top=0.84, bottom=0.14)

    ax.plot(x, np.sin(x) + 2, color=C_D, linewidth=2.2, label="đường 1")
    ax.plot(x, np.cos(x) + 2, color=C_WARN, linewidth=2.2,
            linestyle="--", label="đường 2")
    ax.set_title("plt.title(...)", fontsize=14, weight="bold")
    ax.set_xlabel("plt.xlabel(...)", fontsize=12)
    ax.set_ylabel("plt.ylabel(...)", fontsize=12)
    ax.legend(loc="upper right", title="plt.legend()")
    ax.grid(alpha=0.35)

    # Keep both callouts inside the Axes so the dotted Figure frame contains them
    note = dict(fontsize=11, color=C_E, weight="bold",
                arrowprops=dict(arrowstyle="->", color=C_E, lw=1.6))
    ax.annotate("plt.grid(True)", xy=(2.0, 1.5), xytext=(1.1, 1.12), **note)
    ax.annotate("plt.plot(x, y)", xy=(4.9, 1.05), xytext=(5.6, 1.35), **note)

    # Outer frame = the whole Figure
    fig.patches.append(plt.Rectangle(
        (0.012, 0.012), 0.976, 0.976, transform=fig.transFigure,
        fill=False, edgecolor=C_A, linewidth=2.5, linestyle=":"))
    fig.text(0.02, 0.965, "Figure  (cả khung hình)", color=C_A,
             fontsize=12, weight="bold", va="top")
    fig.text(0.815, 0.50, "Axes\n(vùng vẽ\nbên trong)", color=C_C,
             fontsize=12, weight="bold", va="center", ha="left")
    ax.annotate("", xy=(1.005, 0.5), xytext=(1.055, 0.5),
                xycoords="axes fraction", textcoords="axes fraction",
                arrowprops=dict(arrowstyle="->", color=C_C, lw=2))

    save(fig, "anatomy.png")


# --------------------------------------------------------------------
# 3. The six basic chart types side by side
# --------------------------------------------------------------------
def fig_chart_types():
    rng = np.random.default_rng(42)
    df = pd.read_csv(CSV)

    fig, axes = plt.subplots(2, 3, figsize=(11.5, 6.2))

    x = np.arange(1, 11)
    axes[0, 0].plot(x, np.cumsum(rng.integers(2, 9, 10)),
                    marker="o", color=C_D)
    axes[0, 0].set_title("plot  — đường", weight="bold")

    mon = ["Toán", "Văn", "Anh"]
    axes[0, 1].bar(mon, [df["toan"].mean(), df["van"].mean(), df["anh"].mean()],
                   color=[C_D, C_A, C_C])
    axes[0, 1].set_title("bar  — cột", weight="bold")

    axes[0, 2].scatter(df["toan"], df["van"], color=C_D, s=45, alpha=0.85)
    axes[0, 2].set_title("scatter  — điểm", weight="bold")
    axes[0, 2].set_xlabel("toán")
    axes[0, 2].set_ylabel("văn")

    axes[1, 0].hist(rng.normal(7, 1.4, 400), bins=14,
                    color=C_C, edgecolor="white")
    axes[1, 0].set_title("hist  — phân bố", weight="bold")

    axes[1, 1].pie(df["lop"].value_counts().values,
                   labels=df["lop"].value_counts().index,
                   autopct="%1.0f%%", colors=[C_D, C_A, C_C])
    axes[1, 1].set_title("pie  — tỉ lệ", weight="bold")

    bp = axes[1, 2].boxplot([df["toan"], df["van"], df["anh"]],
                            tick_labels=mon, patch_artist=True)
    for patch in bp["boxes"]:
        patch.set_facecolor(C_A)
    axes[1, 2].set_title("boxplot  — hộp", weight="bold")

    for ax in axes.flat:
        ax.tick_params(labelsize=8)
    fig.tight_layout()
    save(fig, "chart_types.png")


# --------------------------------------------------------------------
# 4. Same chart before and after decoration
# --------------------------------------------------------------------
def fig_trang_tri():
    thang = np.arange(1, 8)
    lop_a = [6.5, 6.8, 7.1, 7.0, 7.6, 7.9, 8.2]
    lop_b = [7.2, 7.0, 6.8, 7.3, 7.4, 7.2, 7.8]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2))

    ax1.plot(thang, lop_a)
    ax1.plot(thang, lop_b)
    ax1.set_title("Trước: người xem không hiểu gì", fontsize=12,
                  weight="bold", color="gray")

    ax2.plot(thang, lop_a, marker="o", color=C_D, linewidth=2.2, label="Lớp 10A1")
    ax2.plot(thang, lop_b, marker="s", color=C_WARN, linewidth=2.2,
             linestyle="--", label="Lớp 10A2")
    ax2.set_title("Sau: đọc là hiểu ngay", fontsize=12, weight="bold", color=C_E)
    ax2.set_xlabel("Tháng")
    ax2.set_ylabel("Điểm trung bình")
    ax2.set_ylim(6, 9)
    ax2.legend()
    ax2.grid(alpha=0.3)

    fig.tight_layout()
    save(fig, "trang_tri.png")


# --------------------------------------------------------------------
# 5. A 2x2 grid of subplots
# --------------------------------------------------------------------
def fig_subplots():
    df = pd.read_csv(CSV)
    rng = np.random.default_rng(7)
    x = np.linspace(0, 6, 60)

    fig, axes = plt.subplots(2, 2, figsize=(9.5, 5.6))

    axes[0, 0].plot(x, np.sin(x), color=C_D)
    axes[0, 0].set_title("ax[0, 0]", weight="bold")

    axes[0, 1].bar(["Toán", "Văn", "Anh"],
                   [df["toan"].mean(), df["van"].mean(), df["anh"].mean()],
                   color=C_A)
    axes[0, 1].set_title("ax[0, 1]", weight="bold")

    axes[1, 0].scatter(rng.normal(size=60), rng.normal(size=60),
                       color=C_C, alpha=0.8)
    axes[1, 0].set_title("ax[1, 0]", weight="bold")

    axes[1, 1].hist(df["chieucao"], bins=8,
                    color=C_D, edgecolor="white")
    axes[1, 1].set_title("ax[1, 1]", weight="bold")

    for ax in axes.flat:
        ax.tick_params(labelsize=8)
    fig.suptitle("plt.subplots(2, 2) — bốn Axes trong một Figure",
                 fontsize=13, weight="bold")
    fig.tight_layout()
    save(fig, "subplots.png")


# --------------------------------------------------------------------
# 6. Chart drawn straight from a DataFrame
# --------------------------------------------------------------------
def fig_pandas_plot():
    df = pd.read_csv(CSV)
    tb = df.groupby("lop")[["toan", "van", "anh"]].mean()

    ax = tb.plot(kind="bar", figsize=(8, 4.4),
                 color=[C_D, C_A, C_WARN], edgecolor="white", rot=0)
    ax.set_title("df.groupby('lop')[['toan','van','anh']].mean().plot(kind='bar')",
                 fontsize=11, weight="bold")
    ax.set_xlabel("Lớp")
    ax.set_ylabel("Điểm trung bình")
    ax.set_ylim(0, 10)
    ax.legend(title="Môn")
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)

    save(ax.figure, "pandas_plot.png")


if __name__ == "__main__":
    fig_bang_vs_bieudo()
    fig_anatomy()
    fig_chart_types()
    fig_trang_tri()
    fig_subplots()
    fig_pandas_plot()
    print("done")
