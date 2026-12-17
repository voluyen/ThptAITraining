"""Bộ glyph dùng chung cho mọi sơ đồ Buổi 2: hình nhỏ đặt cạnh nhãn, gợi ra nội dung của ô.

Mỗi glyph vẽ trên lưới cao 16 đơn vị (y hướng xuống, như SVG), gồm ba phần:
    rộng, các nét (stroke), các mảng tô (fill)
ve_so_do.py gọi svg() để chèn vào HTML. Chạy file này để sinh ../glyphs.tex cho TikZ:
    python glyph.py
Trong slide: \\gl{cay} (màu đen), \\gl[structure]{cay} (đổi màu).
"""
from pathlib import Path


def so(*v):
    return " ".join(f"{round(x, 2):g}" for x in v)


def tron(x, y, r):
    # bốn cung Bezier thay cho lệnh "a": thư viện svg.path của TikZ vẽ sai cung tròn
    k = 0.5523 * r
    return (f"M {so(x - r, y)} C {so(x - r, y - k, x - k, y - r, x, y - r)} C {so(x + k, y - r, x + r, y - k, x + r, y)}"
            f" C {so(x + r, y + k, x + k, y + r, x, y + r)} C {so(x - k, y + r, x - r, y + k, x - r, y)} Z")


def hcn(x, y, w, h):
    return f"M {so(x, y)} L {so(x + w, y)} L {so(x + w, y + h)} L {so(x, y + h)} Z"


KHUNG = hcn(1.5, 2.5, 13, 11)
GLYPH = {
    # dữ liệu
    "bang": (16, [KHUNG, "M 1.5 9.75 L 14.5 9.75 M 5.8 6 L 5.8 13.5 M 10.2 6 L 10.2 13.5"], [hcn(1.5, 2.5, 13, 3.5)]),
    "mau": (16, [hcn(2, 5.2, 12, 2.6), hcn(2, 12, 12, 2.6)], [hcn(1.5, 1.4, 13, 3), hcn(1.5, 8.4, 13, 3)]),
    "dong": (18, [hcn(1.5, 5, 15, 6), "M 6.5 5 L 6.5 11 M 11.5 5 L 11.5 11"], []),
    "oof": (16, [KHUNG, "M 5.8 2.5 L 5.8 13.5"], [hcn(10.2, 2.5, 4.3, 11)]),
    "bacot": (16, [], [hcn(1.5, 2.5, 3, 11), hcn(6.5, 2.5, 3, 11), hcn(11.5, 2.5, 3, 11)]),
    "themcot": (18, [hcn(1.5, 2.5, 8, 11), "M 5.5 2.5 L 5.5 13.5 M 14 5 L 14 11 M 11 8 L 17 8"], []),
    "loc": (16, ["M 1.5 2.5 L 14.5 2.5 L 9.8 8.2 L 9.8 13.8 L 6.2 11.8 L 6.2 8.2 Z"], []),
    "xao": (18, ["M 1.5 4 L 5 4 L 11.5 12 L 16 12 M 1.5 12 L 5 12 L 11.5 4 L 16 4",
                 "M 14 2 L 16.3 4 L 14 6 M 14 10 L 16.3 12 L 14 14"], []),
    # mô hình
    "cay": (16, ["M 8 3.5 L 3.2 12.5 M 8 3.5 L 12.8 12.5"],
            [tron(8, 3.4, 2.2), hcn(1.2, 10.5, 4, 4), hcn(10.8, 10.5, 4, 4)]),
    "nhieucay": (25, ["M 5.5 4 L 2.7 12.5 M 5.5 4 L 8.3 12.5 M 19.5 4 L 16.7 12.5 M 19.5 4 L 22.3 12.5",
                      "M 9.8 6.5 L 15 6.5 M 13.2 4.8 L 15 6.5 L 13.2 8.2"],
                 [tron(5.5, 3.4, 1.9), hcn(1.1, 11, 3.2, 3.2), hcn(6.7, 11, 3.2, 3.2),
                  tron(19.5, 3.4, 1.9), hcn(15.1, 11, 3.2, 3.2), hcn(20.7, 11, 3.2, 3.2)]),
    "svm": (16, ["M 2 14 L 14 2", tron(10.8, 11, 1.5), tron(13.8, 7.6, 1.5)],
            [tron(5.2, 5, 1.8), tron(2.4, 8.6, 1.8)]),
    "ridge": (16, ["M 1.5 13 L 14.5 3"], [tron(3.2, 8.6, 1.3), tron(6.6, 11.6, 1.3), tron(9, 4.8, 1.3), tron(13, 7.2, 1.3)]),
    "noron": (20, ["M 3 4.5 L 10 2.7 M 3 4.5 L 10 8 M 3 4.5 L 10 13.3 M 3 11.5 L 10 2.7 M 3 11.5 L 10 8 M 3 11.5 L 10 13.3",
                   "M 10 2.7 L 17 8 M 10 8 L 17 8 M 10 13.3 L 17 8"],
              [tron(3, 4.5, 1.8), tron(3, 11.5, 1.8), tron(10, 2.7, 1.8), tron(10, 8, 1.8), tron(10, 13.3, 1.8), tron(17, 8, 1.8)]),
    "knn": (16, [tron(8, 8, 6.6)], [tron(8, 8, 2.2), tron(5, 4.8, 1.2), tron(11.6, 6, 1.2), tron(7, 12.2, 1.2)]),
    "meta": (18, ["M 3 3 L 13 8 M 3 8 L 13 8 M 3 13 L 13 8"],
             [tron(3, 3, 1.8), tron(3, 8, 1.8), tron(3, 13, 1.8), tron(13.5, 8, 3.2)]),
    # kết hợp, kết quả
    "moc": (16, ["M 1.5 8 L 14.5 8"], [tron(3.2, 4, 1.4), tron(6.8, 12, 1.4), tron(10, 5, 1.4), tron(13, 11, 1.4)]),
    "dung": (18, ["M 1.5 2.5 C 4 11 7 12.5 9 12.5 C 11.5 12.5 14 9.5 16.5 5"], [tron(9, 12.5, 2.1)]),
    "trungbinh": (16, ["M 0.8 8 L 15.2 8 M 2.6 8 L 2.6 3.4 M 6.2 8 L 6.2 12.8 M 9.8 8 L 9.8 4.6 M 13.4 8 L 13.4 11.2"],
                  [tron(2.6, 3.2, 1.7), tron(6.2, 13, 1.7), tron(9.8, 4.6, 1.7), tron(13.4, 11.2, 1.7)]),
    "cong": (16, [tron(8, 8, 6.3), "M 8 4.8 L 8 11.2 M 4.8 8 L 11.2 8"], []),
    "phieu": (16, [hcn(1.5, 8, 13, 6), "M 4.5 8 L 4.5 1.8 L 11.5 1.8 L 11.5 8 M 6.2 4.9 L 7.5 6.2 L 9.9 3.7"], []),
    "trongso": (16, ["M 1.5 3.5 L 14.5 3.5 M 1.5 8 L 14.5 8 M 1.5 12.5 L 14.5 12.5"],
                [tron(11, 3.5, 1.9), tron(5, 8, 1.9), tron(8, 12.5, 1.9)]),
    "nop": (16, ["M 3 1.5 L 9.5 1.5 L 13 5 L 13 14.5 L 3 14.5 Z M 9.5 1.5 L 9.5 5 L 13 5", "M 5.4 9.6 L 7.3 11.5 L 10.6 7.8"], []),
    # khác
    "mat": (18, ["M 1.2 8 C 4 3.6 7 3 9 3 C 11 3 14 3.6 16.8 8 C 14 12.4 11 13 9 13 C 7 13 4 12.4 1.2 8 Z"], [tron(9, 8, 2.4)]),
    "khoa": (16, ["M 5 7.5 L 5 5 C 5 0.9 11 0.9 11 5 L 11 7.5"], [hcn(3, 7.2, 10, 7.3)]),
    "nguoi": (14, [], [tron(7, 4.6, 3), "M 1.5 14.5 C 1.5 7.2 12.5 7.2 12.5 14.5 Z"]),
}


def svg(ten, x, y, mau, cao=16):
    """Nhóm SVG của glyph, góc trên trái ở (x, y), cao `cao` px."""
    _, net, to = GLYPH[ten]
    return (f'<g aria-hidden="true" transform="translate({x} {y}) scale({cao / 16:g})" fill="none" stroke="{mau}"'
            f' stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(f'<path d="{d}"/>' for d in net)
            + "".join(f'<path d="{d}" fill="{mau}" stroke="none"/>' for d in to) + "</g>")


def rong(ten, cao=16):
    return GLYPH[ten][0] * cao / 16


def tex():
    out = [r"% File sinh tự động từ diagrams/glyph.py, không sửa tay.",
           r"% Mỗi glyph là một hộp: \gl[màu]{tên}, dùng được trong chữ và trong node TikZ."]
    for ten, (w, net, to) in GLYPH.items():
        ve = "".join(rf"\draw svg {{{d}}};" for d in net) + "".join(rf"\fill svg {{{d}}};" for d in to)
        out.append(rf"\expandafter\def\csname glyph@{ten}\endcsname{{\useasboundingbox (0,0) rectangle ({w}pt,16pt);{ve}}}")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    f = Path(__file__).resolve().parent.parent / "glyphs.tex"
    f.write_text(tex(), encoding="utf-8")
    print("->", f.name)
