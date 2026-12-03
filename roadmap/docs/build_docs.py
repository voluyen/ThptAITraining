"""Chuyển docs/p*.md thành docs/p*.js để trang index.html đọc được khi mở trực tiếp bằng file.
Mỗi file .md có 4 mục cấp 1, theo thứ tự: Đã dạy, Nguồn, Bài tập, Tự học ở nhà.
Chạy: python3 build_docs.py"""
import glob, json, os, re
KEYS = ["taught", "sources", "practice", "home"]
here = os.path.dirname(os.path.abspath(__file__))
for md in sorted(glob.glob(os.path.join(here, "p*.md"))):
    n = int(re.search(r"p(\d+)\.md$", md).group(1))
    parts = re.split(r"(?m)^# .*$", open(md, encoding="utf-8").read())[1:]
    d = {k: (parts[i].strip() if i < len(parts) else "") for i, k in enumerate(KEYS)}
    with open(md[:-3] + ".js", "w", encoding="utf-8") as f:
        f.write("(window.DOCS=window.DOCS||{})[%d]=%s;\n" % (n, json.dumps(d, ensure_ascii=False)))
    print("ok", os.path.basename(md))
