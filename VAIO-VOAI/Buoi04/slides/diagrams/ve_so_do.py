"""Sinh các sơ đồ Buổi 4 (HTML + SVG) theo đúng phong cách diagram-design của Buổi 1.

Chạy:  python ve_so_do.py      -> ghi *.html
       python xuat_pdf.py      -> xuất *.pdf để chèn vào Beamer
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK, MUTED, ACCENT, LINK, BG = "#2d3142", "#4f5d75", "#bf4520", "#2e5aa8", "#f5f5f5"
SOFT = "rgba(45,49,66,0.08)"
SOFT_LINE = "rgba(45,49,66,0.30)"
SANS = "'Geist', system-ui, sans-serif"
MONO = "'Geist Mono', ui-monospace, monospace"

HEAD = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&family=Noto+Serif:ital@0;1&display=swap" rel="stylesheet">
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: 'Geist', system-ui, sans-serif; background: #f5f5f5; color: #2d3142;
           min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 3rem 2rem; }}
    .frame {{ max-width: 1200px; width: 100%; }}
    .eyebrow {{ font-family: 'Geist Mono', ui-monospace, monospace; font-size: 0.66rem; font-weight: 500;
               letter-spacing: 0.18em; text-transform: uppercase; color: #4f5d75; margin-bottom: 0.5rem; }}
    h1 {{ font-family: 'Instrument Serif', 'Noto Serif', serif; font-size: 2rem; font-weight: 400;
         letter-spacing: -0.02em; line-height: 1.15; margin-bottom: 1.5rem; }}
    svg {{ width: 100%; min-width: 280px; display: block; }}
  </style>
</head>
<body>
  <div class="frame">
    <p class="eyebrow">Diagram Design</p>
    <h1>{title}</h1>
    <div class="diagram-container">
"""
TAIL = """    </div>
  </div>
</body>
</html>
"""
DEFS = f"""<defs>
  <marker id="arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{MUTED}"/></marker>
  <marker id="arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{ACCENT}"/></marker>
  <marker id="arrow-link" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{LINK}"/></marker>
</defs>
<rect width="100%" height="100%" fill="{BG}"/>
"""


class Svg:
    def __init__(self, w, h, title, desc):
        self.w, self.h, self.title, self.desc, self.parts = w, h, title, desc, []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=12.5, color=INK, weight=None, anchor="start", mono=False, spacing=None):
        fw = f' font-weight="{weight}"' if weight else ""
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        fam = MONO if mono else SANS
        self.add(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}"{fw} font-family="{fam}"'
                 f' text-anchor="{anchor}"{ls}>{s}</text>')

    def label(self, x, y, s, anchor="start", color=MUTED):
        self.text(x, y, s, size=11, color=color, weight=500, anchor=anchor, mono=True, spacing="0.14em")

    def box(self, x, y, w, h, title=None, sub=None, kind="node", rx=6, tsize=15):
        fill, stroke, sw = {"node": ("#ffffff", INK, 1), "soft": (SOFT, SOFT_LINE, 0.8),
                            "dark": (MUTED, MUTED, 1), "accent": ("#ffffff", ACCENT, 1.4)}[kind]
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{BG}"/>')
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        tc = "#ffffff" if kind == "dark" else INK
        cx = x + w / 2
        if title and sub:
            self.text(cx, y + h / 2 - 3, title, size=tsize, color=tc, weight=600, anchor="middle")
            self.text(cx, y + h / 2 + 14, sub, size=11.5, color="#ffffff" if kind == "dark" else MUTED,
                      anchor="middle", mono=True)
        elif title:
            self.text(cx, y + h / 2 + tsize * 0.35, title, size=tsize, color=tc, weight=600, anchor="middle")

    def arrow(self, x1, y1, x2, y2, kind="arrow", dash=False):
        col = {"arrow": MUTED, "arrow-accent": ACCENT, "arrow-link": LINK}[kind]
        d = ' stroke-dasharray="4 3"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="1.2"'
                 f'{d} marker-end="url(#{kind})"/>')

    def path(self, d, kind="arrow", dash=False):
        col = {"arrow": MUTED, "arrow-accent": ACCENT, "arrow-link": LINK}[kind]
        da = ' stroke-dasharray="4 3"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.2"{da} marker-end="url(#{kind})"/>')

    def bullet(self, x, y, s, new=False):
        c = ACCENT if new else INK
        self.add(f'<rect x="{x}" y="{y - 6}" width="4" height="4" fill="{c}"/>')
        self.text(x + 10, y, s, size=12.5, color=INK)

    def save(self, name):
        sid = name.replace("_", "-")
        svg = (f'<svg viewBox="0 0 {self.w} {self.h}" xmlns="http://www.w3.org/2000/svg" role="img" '
               f'aria-labelledby="{sid}-title {sid}-desc">\n<title id="{sid}-title">{self.title}</title>\n'
               f'<desc id="{sid}-desc">{self.desc}</desc>\n{DEFS}' + "\n".join(self.parts) + "\n</svg>\n")
        (HERE / f"{name}.html").write_text(HEAD.format(title=self.title) + svg + TAIL, encoding="utf-8")
        print("->", name)




# 1. Tổng quan: bốn họ thuật toán của buổi này ------------------------------------------
def tong_quan():
    s = Svg(660, 250, "Bốn họ thuật toán: tìm kiếm, ra quyết định, đối kháng, suy luận xác suất",
            "Bốn cột, mỗi cột một họ thuật toán và các kỹ thuật trong đó; hàng dưới là phần chung.")
    cols = [("Tìm kiếm", "ĐƯỜNG ĐI TỐT NHẤT", ["BFS: ít bước nhất", "UCS / Dijkstra: rẻ nhất",
                                                "A*: thêm heuristic", "lập lại kế hoạch",
                                                "trạng thái trừu tượng"]),
            ("Ra quyết định", "MDP, HỌC TĂNG CƯỜNG", ["bandit: ε-greedy, UCB", "phương trình Bellman",
                                                     "value iteration → V, π", "Q-learning",
                                                     "ước lượng P, R từ log"]),
            ("Đối kháng", "TRÒ CHƠI HAI NGƯỜI", ["cây trò chơi", "minimax", "cắt tỉa alpha-beta",
                                                  "ghi nhớ trạng thái"]),
            ("Suy luận xác suất", "BAYES, HMM", ["công thức Bayes", "mạng Bayes: liệt kê",
                                                            "lấy mẫu Monte Carlo", "HMM: thuật toán tiến"])]
    x = 12
    for t, sub, items in cols:
        s.box(x, 16, 150, 48, t, sub)
        y = 91
        for it in items:
            s.bullet(x + 4, y, it)
            y += 22
        x += 162
    s.box(12, 206, 636, 34, "Chung: định nghĩa trạng thái, hành động, kết quả · kiểm tra bằng ví dụ nhỏ tính tay",
          kind="soft", tsize=13)
    s.save("tong_quan")


# 2. Vòng lặp tác tử – môi trường -----------------------------------------------------
def tac_tu():
    s = Svg(660, 200, "Tác tử và môi trường",
            "Tác tử quan sát trạng thái, chọn hành động theo chính sách; môi trường trả trạng thái mới và phần thưởng.")
    s.box(40, 70, 170, 56, "Tác tử", "CHÍNH SÁCH π(s) → a", kind="accent")
    s.box(450, 70, 170, 56, "Môi trường", "P(s′ | s, a), R")
    s.path("M125 70 L125 34 L535 34 L535 68")
    s.text(330, 26, "hành động a", size=13, anchor="middle")
    s.path("M535 126 L535 162 L125 162 L125 128")
    s.text(330, 182, "trạng thái mới s′ và phần thưởng r", size=13, anchor="middle")
    s.text(330, 92, "mục tiêu: tổng phần thưởng", size=12.5, color=MUTED, anchor="middle")
    s.text(330, 110, "có chiết khấu lớn nhất", size=12.5, color=MUTED, anchor="middle")
    s.save("tac_tu")


# 3. Bậc thang 5 bài -----------------------------------------------------------------
def bac_thang():
    s = Svg(660, 222, "Năm bài luyện tập, độ khó tăng dần",
            "Năm bài trên Nitro AI Judge xếp theo độ khó; mỗi bậc ghi dạng bài và thuật toán liên quan.")
    tasks = [("1", "Grid Pathfinding", "LƯỚI CÓ CHI PHÍ"),
             ("2", "ANPC", "QUA SÔNG"),
             ("3", "Markov Maze", "MDP 6×6"),
             ("4", "Vector War", "TRÒ CHƠI"),
             ("5", "Stochastic Rift", "MDP TỪ LOG")]
    for i, (n, t, sub) in enumerate(tasks):
        x = 12 + i * 128
        y = 160 - i * 32
        s.box(x, y, 124, 50, t, sub, kind="accent" if i == 4 else "node", tsize=14)
        s.add(f'<rect x="{x}" y="{y + 50}" width="124" height="{210 - y - 50}" fill="{SOFT}"/>')
        s.text(x + 4, y - 6, f"BÀI {n}", size=11, color=MUTED, mono=True, spacing="0.1em")
    s.label(12, 22, "DỄ → KHÓ")
    s.save("bac_thang_5_bai")


if __name__ == "__main__":
    for f in (tong_quan, tac_tu, bac_thang):
        f()
