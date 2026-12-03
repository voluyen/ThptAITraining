"""Dựng wiki: đọc content/**/*.md -> wiki/data.js (đọc được khi mở file trực tiếp).
Chạy:  python3 build_wiki.py          dựng data.js
       python3 build_wiki.py --check  dựng và chạy thử mọi khối ```python``` trong bài viết
Khung bài: phần đầu giữa hai dòng '---' là metadata (title, author, reviewer, level, tags, iaio, ioai).
Khối ```python-error``` là ví dụ gây lỗi có chủ ý, không chạy khi --check.
Khối ':::spoiler Tiêu đề ... :::' là phần bấm để mở."""
import glob, json, os, re, shutil, subprocess, sys, tempfile, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "content")
INDEX = os.path.join(HERE, "..", "index.html")
ORDER = {"gd0": ["tong-quan-ai-tac-tu", "python-nen-tang", "ham-va-doc-loi", "cau-truc-du-lieu", "chuoi-file-csv", "terminal-va-git"]}
# Thứ tự đọc gợi ý: Python trước, công cụ, rồi tổng quan AI
ORDER["gd0"] = ["python-nen-tang", "ham-va-doc-loi", "cau-truc-du-lieu", "chuoi-file-csv", "terminal-va-git", "tong-quan-ai-tac-tu"]

def load_phases():
    s = open(INDEX, encoding="utf-8").read()
    m = re.search(r"const PH=(\[.*?\n\]);", s, re.S)
    js = "console.log(JSON.stringify(" + m.group(1) + "))"
    tmp = os.path.join(tempfile.gettempdir(), "ph_extract.js")
    open(tmp, "w", encoding="utf-8").write(js)
    return json.loads(subprocess.check_output(["node", tmp]))

def parse(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    meta, body = {}, raw
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip()
        body = m.group(2)
    meta["tags"] = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    meta["topics"] = [t.strip() for t in meta.get("topics", "").split(";") if t.strip()]
    return meta, body.strip()

def copy_notebooks():
    """Sao chép notebook sang roadmap/notebooks/ để link tương đối luôn hoạt động,
    dù mở trực tiếp file hay chạy server đặt ở thư mục roadmap."""
    src = os.path.join(HERE, "..", "..", "00.Python_basics")
    dst = os.path.join(HERE, "..", "notebooks")
    n = 0
    for sub in ("hs", "gv"):
        os.makedirs(os.path.join(dst, sub), exist_ok=True)
        for f in glob.glob(os.path.join(src, "buoi", sub, "*.ipynb")):
            shutil.copy(f, os.path.join(dst, sub)); n += 1
    shutil.copy(os.path.join(src, "python_basic_huong_dan_thuc_hanh.ipynb"), dst); n += 1
    print("Đã sao chép %d notebook vào roadmap/notebooks" % n)

def main():
    copy_notebooks()
    phases = load_phases()
    pages, found = {}, {}
    for f in glob.glob(os.path.join(CONTENT, "**", "*.md"), recursive=True):
        rel = os.path.relpath(f, CONTENT)[:-3].replace(os.sep, "/")
        meta, body = parse(f)
        meta["md"] = body
        pages[rel] = meta
        if "/" in rel and not rel.endswith("/index"):
            found.setdefault(rel.split("/")[0], []).append(rel)
    for k, lst in found.items():
        order = ORDER.get(k, [])
        lst.sort(key=lambda p: (order.index(p.split("/")[1]) if p.split("/")[1] in order else 99, p))

    lines = []
    for p in phases:
        n = len(found.get("gd%d" % p["id"], []))
        lines.append("- [Giai đoạn %d: %s](#/gd%d/index) · %s" % (p["id"], p["t"], p["id"], ("%d bài viết" % n) if n else "đang biên soạn"))
    pages["index"]["md"] = pages["index"]["md"].replace("@@PHASES@@", "\n".join(l for l in lines if not l.startswith("- [Giai đoạn 0:")))

    nav = [{"title": "Trang chủ", "path": "index"}, {"title": "Giới thiệu và quy ước", "path": "gioi-thieu"}]
    for p in phases:
        key = "gd%d" % p["id"]
        arts = found.get(key, [])
        # trang giai đoạn tự sinh
        md = ["# Giới thiệu", p["d"], ""]
        md.append("**Thời gian dự kiến:** %s." % p["w"])
        md.append("")
        md.append("# Bài viết")
        if arts:
            for a in arts:
                md.append("- [%s](#/%s)" % (pages[a]["title"], a))
        else:
            md.append("_Chưa có bài viết. Các chủ đề dưới đây là kế hoạch._")
        md.append("")
        md.append("# Chủ đề trong roadmap")
        md.append("| Chủ đề | IOAI | IAIO |")
        md.append("|---|---|---|")
        lab = {"T": "Theory", "P": "Practice", "B": "Both"}
        for t in p["tp"]:
            md.append("| %s | %s | %s |" % (t[0].replace("|", "/"), lab.get(t[1], "-"), ("#" + t[2]) if t[2] else "-"))
        pages[key + "/index"] = {"title": "Giai đoạn %d: %s" % (p["id"], p["t"]), "author": "", "reviewer": "", "level": "", "tags": [], "md": "\n".join(md)}
        nav.append({"title": "Giai đoạn %d: %s" % (p["id"], p["t"]), "path": key + "/index",
                    "children": [{"title": pages[a]["title"], "path": a} for a in arts]})
    with open(os.path.join(HERE, "data.js"), "w", encoding="utf-8") as f:
        f.write("window.WIKI=" + json.dumps({"nav": nav, "pages": pages}, ensure_ascii=False) + ";\n")
    print("Đã dựng %d trang" % len(pages))
    if "--check" in sys.argv:
        sys.exit(check(pages))

def check(pages):
    bad = 0
    for path, pg in sorted(pages.items()):
        blocks = re.findall(r"```python\n(.*?)```", pg["md"], re.S)
        if not blocks: continue
        with tempfile.TemporaryDirectory() as tmp:
            cwd = os.getcwd(); os.chdir(tmp); ns = {"__name__": "wiki"}
            try:
                for i, b in enumerate(blocks):
                    try:
                        exec(b, ns)
                    except Exception:
                        bad += 1; print("LỖI", path, "khối", i + 1); traceback.print_exc(limit=2)
            finally:
                os.chdir(cwd)
        print("OK  ", path, len(blocks), "khối")
    return 1 if bad else 0

if __name__ == "__main__":
    main()
