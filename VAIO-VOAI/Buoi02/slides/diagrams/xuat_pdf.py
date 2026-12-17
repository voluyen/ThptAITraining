"""Xuất các sơ đồ diagram-design (*.html) sang PDF vector để chèn vào Beamer.

Mỗi file HTML là nguồn gốc (vẽ theo skill diagram-design). Script tách thẻ <svg>,
đặt vào một trang in đúng kích thước viewBox, rồi để Chrome headless in ra PDF
(chữ vẫn là vector, font Geist tải từ Google Fonts nên cần mạng).

Chạy:  python xuat_pdf.py            (xuất tất cả)
       python xuat_pdf.py pipeline   (xuất một sơ đồ)
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CHROME = next((c for c in map(shutil.which, ("google-chrome", "chromium", "chromium-browser")) if c),
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
HERE = Path(__file__).resolve().parent
FONTS = ("https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600"
         "&family=Geist+Mono:wght@400;500;600&display=swap")


def xuat(html_path: Path) -> Path:
    src = html_path.read_text(encoding="utf-8")
    m = re.search(r"<svg\b.*?</svg>", src, flags=re.S)
    if m is None:
        raise SystemExit(f"{html_path.name}: không tìm thấy <svg>")
    svg = m.group(0)
    vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg)
    w, h = int(vb.group(1)), int(vb.group(2))
    page = f"""<!DOCTYPE html><html><head><meta charset="UTF-8">
<link href="{FONTS}" rel="stylesheet">
<style>@page {{ size: {w}px {h}px; margin: 0; }}
html, body {{ margin: 0; padding: 0; }}
svg {{ display: block; width: {w}px; height: {h}px; }}</style>
</head><body>{svg}</body></html>"""
    out = html_path.with_suffix(".pdf")
    out.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        wrapper = Path(tmp) / "page.html"
        wrapper.write_text(page, encoding="utf-8")
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        "--virtual-time-budget=8000", f"--user-data-dir={tmp}/profile", f"--print-to-pdf={out}",
                        wrapper.as_uri()], check=False, capture_output=True)
        if not out.exists() or out.stat().st_size == 0:
            raise SystemExit(f"{html_path.name}: Chrome không xuất được PDF")
    return out


if __name__ == "__main__":
    names = sys.argv[1:]
    files = [HERE / f"{n}.html" for n in names] if names else sorted(HERE.glob("*.html"))
    for f in files:
        print("->", xuat(f).name)
