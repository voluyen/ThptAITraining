"""Sinh các sơ đồ Buổi 2 (HTML + SVG) theo đúng phong cách diagram-design của Buổi 1.

Chạy:  python ve_so_do.py      -> ghi *.html
       python xuat_pdf.py      -> xuất *.pdf để chèn vào Beamer
Glyph trong ô lấy từ glyph.py, dùng chung với các hình TikZ.
"""
from pathlib import Path

import glyph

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

    def box(self, x, y, w, h, title=None, sub=None, kind="node", rx=6, tsize=15, gl=None, gcao=16):
        """gl: tên glyph, đặt bên trái tên ô; cả cụm căn giữa."""
        fill, stroke, sw = {"node": ("#ffffff", INK, 1), "soft": (SOFT, SOFT_LINE, 0.8),
                            "dark": (MUTED, MUTED, 1), "accent": ("#ffffff", ACCENT, 1.4)}[kind]
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{BG}"/>')
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        tc = "#ffffff" if kind == "dark" else INK
        cx = x + w / 2
        tx = cx
        if title and gl:
            gw, tw = glyph.rong(gl, gcao), len(title) * tsize * 0.55
            tx = cx + (gw + 7) / 2
            ty = y + h / 2 + (-3 if sub else tsize * 0.35)
            gc = "#ffffff" if kind == "dark" else ACCENT if kind == "accent" else LINK
            self.add(glyph.svg(gl, round(tx - tw / 2 - 7 - gw, 1), round(ty - tsize * 0.36 - gcao / 2, 1), gc, gcao))
        if title and sub:
            self.text(tx, y + h / 2 - 3, title, size=tsize, color=tc, weight=600, anchor="middle")
            self.text(cx, y + h / 2 + 14, sub, size=11.5, color="#ffffff" if kind == "dark" else MUTED,
                      anchor="middle", mono=True)
        elif title:
            self.text(tx, y + h / 2 + tsize * 0.35, title, size=tsize, color=tc, weight=600, anchor="middle")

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


# 1. Tổng quan: bốn nhóm kỹ thuật, kỹ thuật mới đánh dấu cam ----------------------------
def tong_quan():
    s = Svg(660, 218, "Bốn nhóm kỹ thuật: thêm gì ở buổi này",
            "Bốn nhóm kỹ thuật nối tiếp; ô vuông cam là kỹ thuật mới của buổi này.")
    cols = [("Tiền xử lý", "LÀM SẠCH, MÃ HÓA", [("điền thiếu, one-hot", 0), ("sửa dữ liệu bẩn", 1),
                                                   ("gộp giá trị hiếm", 1), ("target encoding", 1)]),
            ("Tạo đặc trưng", "THÊM CỘT", [("tỷ lệ, tương tác", 1), ("thống kê theo nhóm", 1),
                                           ("tách số từ chuỗi", 1), ("ghép bảng phụ", 1),
                                           ("ghép cặp cột chữ", 1)]),
            ("Huấn luyện", "MÔ HÌNH, CV", [("cách chia CV, OOF", 0), ("gradient boosting", 1),
                                           ("early stopping", 1), ("blending", 1),
                                           ("stacking", 1)]),
            ("Hậu xử lý", "RA FILE NỘP", [("đảo log, kẹp miền", 0), ("TB test qua các fold", 1),
                                          ("log thí nghiệm", 1), ("phân tích lỗi", 1),
                                          ("chọn bản nộp", 1)])]
    x = 12
    for i, (t, sub, items) in enumerate(cols):
        s.box(x, 16, 148, 48, t, sub, gl=("loc", "themcot", "cay", "nop")[i])
        if i < 3:
            s.arrow(x + 148, 40, x + 160, 40)
        y = 91
        for it, new in items:
            if new == -1:
                s.text(x + 14, y, it, size=12.5)
            else:
                s.bullet(x + 4, y, it, new=bool(new))
            y += 22
        x += 162
    s.add(f'<rect x="12" y="203" width="6" height="6" fill="{ACCENT}"/>')
    s.text(24, 210, "mới ở buổi này", size=11.5, color=MUTED)
    s.add(f'<rect x="130" y="203" width="6" height="6" fill="{INK}"/>')
    s.text(142, 210, "đã dùng ở Buổi 1", size=11.5, color=MUTED)
    s.save("tong_quan")


# 2. Gradient boosting ----------------------------------------------------------------
def boosting():
    s = Svg(640, 222, "Gradient boosting: mỗi cây sửa phần sai còn lại",
            "Cây sau học phần sai của tổng các cây trước; dự đoán là tổng có hệ số học.")
    s.box(12, 20, 96, 46, "Mốc", "TB NHÃN", kind="soft", gl="moc")
    xs = [140, 262, 384]
    for i, x in enumerate(xs):
        s.box(x, 20, 96, 46, f"Cây {i + 1}", "HỌC PHẦN SAI", gl="cay")
    s.box(506, 20, 120, 46, "Cây M", "DỪNG KHI VAL", kind="accent", gl="cay")
    s.arrow(108, 43, 138, 43)
    s.arrow(236, 43, 260, 43)
    s.arrow(358, 43, 382, 43)
    s.add(f'<line x1="480" y1="43" x2="504" y2="43" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="3 3" marker-end="url(#arrow)"/>')
    s.text(492, 37, "…", size=13, color=MUTED, anchor="middle")
    # phần sai còn lại dưới mỗi ô: cùng 5 dòng dữ liệu, cột ngắn dần (minh họa)
    for x, k in [(60, 1.0), (188, 0.62), (310, 0.4), (432, 0.25), (566, 0.1)]:
        s.add(f'<line x1="{x - 28}" y1="88" x2="{x + 28}" y2="88" stroke="{MUTED}" stroke-width="0.8"/>')
        for j, v in enumerate((12, -9, 7, -13, 10)):
            h = abs(v) * k
            s.add(f'<rect x="{x - 24 + j * 10}" y="{88 - h if v > 0 else 88:.1f}" width="7" height="{h:.1f}" fill="{ACCENT}"/>')
    s.text(632, 114, "cột cam: phần sai còn lại của 5 dòng", size=11.5, color=ACCENT, anchor="end")
    s.label(12, 134, "SAU MỖI CÂY")
    s.text(12, 156, "phần sai = nhãn thật − dự đoán hiện tại", size=13)
    s.text(12, 178, "dự đoán mới = dự đoán cũ + η × (dự đoán của cây mới)", size=13)
    s.text(12, 204, "η (learning_rate) nhỏ → mỗi cây sửa ít → cần nhiều cây hơn nhưng thường tốt hơn",
           size=12, color=MUTED)
    s.save("boosting")


# 3. Target encoding trong fold -------------------------------------------------------
def target_encoding():
    s = Svg(620, 232, "Target encoding trong từng fold",
            "Mỗi phần train nhận giá trị mã hóa tính từ bốn phần còn lại; test nhận giá trị tính từ toàn bộ train.")
    # ô vuông nhỏ ngay trong câu, cùng màu với ô trên lưới
    dam = f'mã hóa <tspan fill="{MUTED}" font-size="19">■</tspan><tspan font-size="12"> </tspan>'
    nhat = '<tspan fill="#b9bcc4" font-size="19">■</tspan>'
    s.label(70, 22, "TRAIN CHIA 5 PHẦN")
    for r in range(5):
        y = 34 + r * 32
        s.text(62, y + 19, f"Phần {r + 1}", size=12, color=MUTED, anchor="end")
        for c in range(5):
            x = 70 + c * 44
            kind = "dark" if c == r else "soft"
            s.box(x, y, 40, 26, rx=2, kind=kind)
        s.arrow(290, y + 13, 318, y + 13)
        s.text(326, y + 18, f"{dam} phần {r + 1} = TB nhãn theo nhóm trên {nhat * 4}", size=12)
    s.label(70, 214, "TEST")
    s.text(130, 214, f"mã hóa = TB nhãn theo nhóm trên {nhat * 5} (toàn bộ train)", size=12)
    s.save("target_encoding")


# 4. Out-of-fold và ensemble -----------------------------------------------------------
def oof():
    s = Svg(660, 250, "Dự đoán out-of-fold (OOF) và ensemble",
            "Mỗi fold dự đoán phần nó không học (ghép lại thành cột OOF) và dự đoán test (lấy trung bình); "
            "cột OOF của nhiều mô hình dùng để chọn trọng số ensemble.")
    s.label(12, 20, "MÔ HÌNH A, 5 FOLD")
    for r in range(5):
        y = 30 + r * 30
        for c in range(5):
            s.box(12 + c * 34, y, 30, 24, rx=2, kind="dark" if c == r else "soft")
        s.arrow(186, y + 12, 206, y + 12)
    s.box(212, 30, 110, 144, kind="node")
    s.add(glyph.svg("oof", 254, 46, LINK, 26))
    s.text(267, 92, "Cột OOF", size=14, weight=600, anchor="middle")
    s.text(267, 112, "mỗi dòng train", size=11.5, color=MUTED, anchor="middle")
    s.text(267, 127, "1 dự đoán trung thực", size=10.5, color=MUTED, anchor="middle")
    s.box(212, 190, 110, 44, "Test", "TB 5 FOLD", kind="soft", tsize=14, gl="trungbinh")
    s.text(12, 216, "mỗi fold còn dự đoán cả test →", size=11.5, color=MUTED)
    # bên phải: ensemble
    s.arrow(322, 60, 354, 60)
    s.box(356, 30, 130, 60, "OOF A, B, C", "ĐIỂM CV TỪNG CÁI", kind="node", tsize=14, gl="bacot")
    s.box(356, 114, 130, 60, "Trọng số", "w₁A + w₂B + w₃C", kind="accent", tsize=14, gl="trongso")
    s.arrow(421, 90, 421, 112)
    s.arrow(486, 144, 516, 144)
    s.box(520, 114, 126, 60, "Bản nộp", "TB CÓ TRỌNG SỐ", kind="dark", tsize=14, gl="nop")
    s.text(356, 200, "trọng số chọn trên OOF, không nhìn test", size=12)
    s.text(356, 218, "→ áp dụng y hệt cho dự đoán test", size=12)
    s.save("oof_ensemble")


# 5. Pipeline cụm + PCA ----------------------------------------------------------------
def pipeline_cum():
    s = Svg(660, 196, "K-means và PCA làm đặc trưng, đặt trong Pipeline",
            "Cột số được chuẩn hóa, rồi tách hai nhánh PCA và K-means; kết quả nối với cột gốc trước khi vào mô hình.")
    s.box(12, 70, 92, 50, "Cột số", "X", kind="soft")
    s.box(128, 70, 104, 50, "Chuẩn hóa", "STANDARDSCALER")
    s.arrow(104, 95, 126, 95)
    s.box(272, 14, 150, 50, "PCA", "→ VÀI THÀNH PHẦN")
    s.box(272, 126, 150, 50, "K-means", "→ K KHOẢNG CÁCH")
    s.path("M232 95 L252 95 L252 39 L270 39")
    s.path("M252 95 L252 151 L270 151")
    s.box(462, 70, 92, 50, "Nối cột", "+ CỘT GỐC")
    s.path("M422 39 L442 39 L442 88 L460 88")
    s.path("M422 151 L442 151 L442 102 L460 102")
    s.box(578, 70, 70, 50, "Mô hình", kind="dark", tsize=14)
    s.arrow(554, 95, 576, 95)
    s.add(f'<rect x="120" y="4" width="312" height="186" rx="8" fill="none" stroke="{ACCENT}" '
          f'stroke-width="1" stroke-dasharray="5 4"/>')
    s.text(126, 186, "fit chỉ trên phần học của từng fold", size=11.5, color=ACCENT)
    s.save("pipeline_cum")


# 6. TF-IDF (dùng ở de_danh/van_ban_cho_buoi4.tex) ---------------------------------------------------------------------------
def tfidf():
    s = Svg(660, 200, "Văn bản → ma trận TF-IDF → mô hình tuyến tính",
            "Văn bản được tách thành từ hoặc chuỗi ký tự, đếm, nhân trọng số IDF, chuẩn hóa thành ma trận thưa rồi vào mô hình.")
    steps = [("Văn bản", "\"pin yếu quá\""), ("Tách", "TỪ HOẶC KÝ TỰ"), ("Đếm", "TF"),
             ("× IDF", "TỪ HIẾM NẶNG HƠN"), ("Chuẩn hóa", "ĐỘ DÀI = 1")]
    x = 12
    for i, (t, sub) in enumerate(steps):
        w = 112 if i == 0 else 122
        s.box(x, 20, w, 50, t, sub, kind="soft" if i == 0 else "node", tsize=14)
        if i < 4:
            s.arrow(x + w, 45, x + w + 10, 45)
        x += w + 12
    s.label(12, 104, "MA TRẬN THƯA")
    s.text(12, 126, "mỗi văn bản 1 dòng, mỗi từ / n-gram 1 cột; hầu hết ô bằng 0", size=12.5)
    s.box(480, 92, 166, 50, "LogisticRegression", "HOẶC LINEARSVC", kind="dark", tsize=14)
    s.arrow(563, 70, 563, 90)
    s.text(12, 164, "Ví dụ n-gram ký tự (3) của \"pin yếu\":", size=12.5)
    s.text(12, 184, "\" pi\"  \"pin\"  \"in \"  \" yế\"  \"yếu\"  \"ếu \"", size=12.5, mono=True, color=MUTED)
    s.save("tfidf")


if __name__ == "__main__":
    for f in (tong_quan, boosting, target_encoding, oof, pipeline_cum, tfidf):
        f()
