"""Sinh các sơ đồ Buổi 3 (HTML + SVG) theo đúng phong cách diagram-design của Buổi 1.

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


# 1. Tổng quan: bốn nhóm kỹ thuật cho học sâu -------------------------------------------
def tong_quan():
    s = Svg(660, 240, "Bốn nhóm kỹ thuật cho ảnh, văn bản, âm thanh",
            "Bốn nhóm kỹ thuật nối tiếp; ô vuông cam là kỹ thuật mới của buổi này.")
    cols = [("Tiền xử lý", "ĐƯA VỀ TENSOR", [("đổi cỡ ảnh (resize)", 1), ("chuẩn hóa từng kênh", 1),
                                                ("tăng cường dữ liệu", 1), ("tokenizer (văn bản)", 1),
                                                ("ảnh phổ mel (âm thanh)", 1)]),
            ("Biểu diễn", "ĐẶC TRƯNG", [("TF-IDF, PCA", 0), ("CNN tự học đặc trưng", 1),
                                        ("đặc trưng pretrained", 1), ("embedding câu", 1)]),
            ("Huấn luyện", "MÔ HÌNH, VALIDATION", [("chia train/val, seed", 0), ("vòng lặp train/val", 1),
                                                   ("transfer learning", 1), ("đóng băng, mở dần", 1),
                                                   ("lưu checkpoint tốt nhất", 1)]),
            ("Hậu xử lý", "RA FILE NỘP", [("eval() + no_grad()", 1), ("softmax, argmax", 1),
                                          ("chỉ số → tên lớp", 1), ("kiểm tra file nộp", 0)])]
    x = 12
    for i, (t, sub, items) in enumerate(cols):
        s.box(x, 16, 148, 48, t, sub)
        if i < 3:
            s.arrow(x + 148, 40, x + 160, 40)
        y = 91
        for it, new in items:
            s.bullet(x + 4, y, it, new=bool(new))
            y += 22
        x += 162
    s.add(f'<rect x="12" y="223" width="6" height="6" fill="{ACCENT}"/>')
    s.text(24, 230, "mới ở buổi này", size=11.5, color=MUTED)
    s.add(f'<rect x="130" y="223" width="6" height="6" fill="{INK}"/>')
    s.text(142, 230, "đã dùng ở các buổi trước", size=11.5, color=MUTED)
    s.save("tong_quan")


# 2. Vòng lặp huấn luyện --------------------------------------------------------------
def vong_lap():
    s = Svg(660, 236, "Vòng lặp huấn luyện",
            "Mỗi batch: dự đoán, tính loss, tính gradient, cập nhật trọng số; hết epoch thì chấm validation và lưu checkpoint.")
    s.box(12, 24, 120, 50, "Dataset", "MỘT MẪU (x, y)", kind="soft")
    s.box(160, 24, 120, 50, "DataLoader", "BATCH N MẪU")
    s.box(308, 24, 120, 50, "Mô hình", "LOGITS")
    s.box(456, 24, 120, 50, "Loss", "SO VỚI NHÃN")
    s.arrow(132, 49, 158, 49)
    s.arrow(280, 49, 306, 49)
    s.arrow(428, 49, 454, 49)
    s.box(456, 116, 120, 50, "backward()", "TÍNH GRADIENT")
    s.box(308, 116, 120, 50, "step()", "CẬP NHẬT TRỌNG SỐ", kind="accent")
    s.arrow(516, 74, 516, 114)
    s.arrow(456, 141, 430, 141)
    s.path("M368 116 L368 76", kind="arrow-accent")
    s.text(376, 100, "lặp lại mỗi batch", size=11.5, color=ACCENT)
    s.box(12, 116, 268, 50, "Hết một epoch", "CHẤM VALIDATION → LƯU NẾU TỐT HƠN", kind="dark", tsize=14)
    s.text(12, 196, "iteration: một lần cập nhật trên một batch", size=12.5)
    s.text(12, 216, "epoch: mô hình đã nhìn hết tập train một lượt", size=12.5)
    s.text(340, 196, "zero_grad() trước mỗi batch: xóa gradient cũ", size=12.5, color=MUTED)
    s.save("vong_lap")


# 3. CNN nhỏ và shape từng lớp ---------------------------------------------------------
def cnn():
    s = Svg(660, 196, "CNN nhỏ: shape sau từng lớp",
            "Ảnh 3x32x32 qua hai khối tích chập và gộp, duỗi phẳng, rồi lớp tuyến tính ra 10 logits.")
    steps = [("Ảnh", "3×32×32", "soft"), ("Conv+ReLU", "16×32×32", "node"), ("MaxPool", "16×16×16", "node"),
             ("Conv+ReLU", "32×16×16", "node"), ("MaxPool", "32×8×8", "node"), ("Flatten", "2048", "node"),
             ("Linear", "10 logits", "dark")]
    x = 12
    for i, (t, sub, k) in enumerate(steps):
        s.box(x, 22, 84, 50, t, sub, kind=k, tsize=13)
        if i < 6:
            s.arrow(x + 84, 47, x + 92, 47)
        x += 92
    s.label(12, 108, "KÍCH THƯỚC SAU TÍCH CHẬP")
    s.text(12, 132, "H_out = ⌊(H + 2p − k) / s⌋ + 1", size=14, mono=True)
    s.text(12, 156, "k: cỡ kernel · p: padding · s: stride", size=12.5, color=MUTED)
    s.text(12, 178, "k=3, p=1, s=1 giữ nguyên H; MaxPool 2 chia đôi H và W", size=12.5, color=MUTED)
    s.label(420, 108, "FLATTEN")
    s.text(420, 132, "32 × 8 × 8 = 2048", size=14, mono=True)
    s.text(420, 156, "= in_features của Linear", size=12.5, color=MUTED)
    s.save("cnn")


# 4. Transfer learning ----------------------------------------------------------------
def transfer():
    s = Svg(660, 214, "Transfer learning: giữ thân, thay đầu ra",
            "Ảnh đi qua thân mạng pretrained thành vector 512 chiều, rồi vào lớp đầu ra mới K lớp.")
    s.box(12, 22, 84, 50, "Ảnh", "3×224×224", kind="soft", tsize=14)
    s.box(120, 22, 230, 50, "Thân mạng pretrained", "RESNET18 · HỌC TRÊN IMAGENET")
    s.box(374, 22, 92, 50, "Vector", "512 CHIỀU", tsize=14)
    s.box(490, 22, 158, 50, "Đầu ra mới", "LINEAR(512, K)", kind="accent")
    s.arrow(96, 47, 118, 47)
    s.arrow(350, 47, 372, 47)
    s.arrow(466, 47, 488, 47)
    rows = [("CÁCH 1", "đóng băng thân, chỉ học đầu ra mới (nhanh, ít dữ liệu vẫn ổn)"),
            ("CÁCH 2", "mở thêm các khối cuối của thân, learning rate nhỏ hơn"),
            ("KHÔNG GPU", "lấy vector 512 một lần cho mọi ảnh → LogisticRegression")]
    y = 112
    for lab, t in rows:
        s.label(12, y, lab)
        s.text(110, y, t, size=12.5)
        y += 30
    s.text(12, 200, "Đầu vào phải chuẩn hóa đúng như lúc pretrain (mean, std của ImageNet)", size=12, color=MUTED)
    s.save("transfer")


# 5. Transformer cho văn bản -----------------------------------------------------------
def transformer_text():
    s = Svg(660, 214, "Văn bản qua Transformer pretrained",
            "Văn bản được tokenizer đổi thành mã token, qua Transformer thành vector theo ngữ cảnh; "
            "dùng cho phân loại hoặc gộp thành vector câu để so độ giống.")
    s.box(12, 80, 96, 50, "Văn bản", "CHUỖI", kind="soft", tsize=14)
    s.box(126, 80, 132, 50, "Tokenizer", "ID + MASK")
    s.box(276, 80, 134, 50, "Transformer", "VECTOR MỖI TOKEN")
    s.arrow(108, 105, 124, 105)
    s.arrow(258, 105, 274, 105)
    s.box(450, 18, 198, 50, "Đầu phân loại", "FINE-TUNE → K LỚP", kind="accent")
    s.box(450, 142, 198, 50, "Gộp trung bình", "VECTOR CÂU → COSINE", kind="accent")
    s.path("M410 105 L430 105 L430 43 L448 43")
    s.path("M430 105 L430 167 L448 167")
    s.text(12, 30, "Tokenizer và mô hình phải", size=12.5, color=MUTED)
    s.text(12, 48, "lấy từ cùng một checkpoint", size=12.5, color=MUTED)
    s.text(12, 170, "max_length: cắt bớt token thừa,", size=12.5, color=MUTED)
    s.text(12, 188, "padding: thêm token đệm cho đủ dài", size=12.5, color=MUTED)
    s.save("transformer_text")


# 6. Âm thanh → ảnh phổ mel ------------------------------------------------------------
def am_thanh():
    s = Svg(660, 196, "Âm thanh → ảnh phổ mel → CNN",
            "Sóng âm được cắt thành các khung chồng lên nhau, biến đổi Fourier từng khung, gom theo thang mel, lấy log, rồi vào CNN.")
    steps = [("Sóng âm", "MẪU / GIÂY", "soft"), ("Cắt khung", "N_FFT, HOP", "node"),
             ("STFT", "PHỔ MỖI KHUNG", "node"), ("Thang mel", "N_MELS DẢI", "node"),
             ("Log (dB)", "NÉN GIÁ TRỊ", "node"), ("CNN", "ẢNH 1 KÊNH", "dark")]
    x = 12
    for i, (t, sub, k) in enumerate(steps):
        s.box(x, 22, 100, 50, t, sub, kind=k, tsize=14)
        if i < 5:
            s.arrow(x + 100, 47, x + 108, 47)
        x += 108
    s.label(12, 108, "SHAPE")
    s.text(12, 132, "ảnh phổ: n_mels × số khung", size=13)
    s.text(12, 154, "số khung = 1 + ⌊số mẫu / hop_length⌋", size=13, mono=True)
    s.text(12, 176, "(mặc định center=True của torchaudio)", size=12, color=MUTED)
    s.label(400, 108, "VÍ DỤ")
    s.text(400, 132, "1 giây, 16 kHz → 16 000 mẫu", size=13)
    s.text(400, 154, "n_fft=1024, hop=256, n_mels=64", size=13, mono=True)
    s.text(400, 176, "→ ảnh phổ 64 × 63", size=13)
    s.save("am_thanh")


# 7. Bậc thang 5 bài -----------------------------------------------------------------
def bac_thang():
    s = Svg(660, 222, "Năm bài luyện tập, độ khó tăng dần",
            "Năm bài trên Nitro AI Judge xếp theo độ khó; mỗi bậc ghi loại dữ liệu và metric.")
    tasks = [("1", "Brain Anomaly", "ẢNH XÁM · F1"),
             ("2", "Rabbit Hole", "53 LỚP · F1"),
             ("3", "Hieroglyph", "EMOJI → CÂU"),
             ("4", "Gabi", "ẢNH · ACC + ARI"),
             ("5", "Digit Tags", "ÂM THANH · CHUỖI")]
    for i, (n, t, sub) in enumerate(tasks):
        x = 12 + i * 128
        y = 160 - i * 32
        s.box(x, y, 124, 50, t, sub, kind="accent" if i == 4 else "node", tsize=14)
        s.add(f'<rect x="{x}" y="{y + 50}" width="124" height="{210 - y - 50}" fill="{SOFT}"/>')
        s.text(x + 4, y - 6, f"BÀI {n}", size=11, color=MUTED, mono=True, spacing="0.1em")
    s.label(12, 22, "DỄ → KHÓ")
    s.save("bac_thang_5_bai")


if __name__ == "__main__":
    for f in (tong_quan, vong_lap, cnn, transfer, transformer_text, am_thanh, bac_thang):
        f()
