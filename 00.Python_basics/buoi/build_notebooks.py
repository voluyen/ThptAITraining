"""Sinh notebook bản học sinh (hs/) và bản giáo viên (gv/) cho giai đoạn 0.
Chạy: python3 build_notebooks.py          -> tạo notebook
      python3 build_notebooks.py --test   -> chạy bản gv để kiểm tra đáp án và chắc test của hs thất bại khi chưa làm
"""
import json, os, sys, re, tempfile, subprocess, textwrap, traceback

HERE = os.path.dirname(os.path.abspath(__file__))
S = []  # sessions

def md(t): return ("md", textwrap.dedent(t).strip("\n"))
def code(t, skip=False): return ("code", textwrap.dedent(t).strip("\n"), skip)
def ex(level, title, desc, stub, sol, tests, note=""):
    return ("ex", level, title, textwrap.dedent(desc).strip("\n"), textwrap.dedent(stub).strip("\n"),
            textwrap.dedent(sol).strip("\n"), textwrap.dedent(tests).strip("\n"), note)

# ---------------------------------------------------------------- Buổi 1
S.append(dict(file="buoi01_python_nen_va_ham", title="Buổi 1: Python nền và hàm", cells=[
md("""# Buổi 1: Python nền và hàm
**Mục tiêu:** viết được hàm Python 10–20 dòng có điều kiện và vòng lặp, đọc được thông báo lỗi và tự sửa.

**Cách làm:** chạy từng ô, **đoán kết quả trước khi chạy**. Ô có chữ `TODO` là phần bạn phải làm. Ô test in `✓ Đạt` khi đúng.

*Buổi này nối tiếp slide `week1.tex` (biến, toán tử, `if`, `for`, `while`, `try/except`) và bài thực hành `python_basic_huong_dan_thuc_hanh.ipynb`. Phần mới: **hàm** và **đọc lỗi**.*"""),
md("""## 1. Ôn nhanh: biến, kiểu, toán tử
Chia thường `/` cho số thực, chia nguyên `//`, phần dư `%`, lũy thừa `**`."""),
code("""
a, b = 7, 2
print(a / b, a // b, a % b, a ** b)
print(type(a), type(a / b), type("7"), type(True))
ten = "An"
print(f"Xin chào {ten}, {a} chia {b} bằng {a / b:.2f}")
print(int("3") + 2, str(3) + "2")
"""),
md("""### Đoán kết quả (ghi vào vở rồi mới chạy)
```python
print(10 // 3, 10 % 3, -7 // 2)
print("3" * 3)
print(bool(0), bool("0"), bool(""))
print(round(2.5), round(3.5))
```"""),
md("""## 2. Đọc thông báo lỗi (traceback)
Đọc từ **dưới lên**: dòng cuối là loại lỗi, các dòng trên chỉ ra nơi xảy ra. Bỏ dấu `#` từng dòng để xem lỗi."""),
code("""
# print(1 / 0)            # ZeroDivisionError
# print("a" + 1)          # TypeError
# print(biến_chưa_có)     # NameError
# int("abc")              # ValueError
# lst = [1, 2]; lst[5]    # IndexError
"""),
md("""## 3. Hàm
```python
def ten_ham(tham_so1, tham_so2=giá_trị_mặc_định):
    \"\"\"Mô tả ngắn.\"\"\"
    ...
    return kết_quả
```
- Hàm **nhận** tham số, **trả về** bằng `return` (khác `print`).
- Biến tạo trong hàm chỉ tồn tại trong hàm (phạm vi cục bộ).
- `assert điều_kiện` kiểm tra nhanh, sai sẽ báo lỗi."""),
code("""
def binh_phuong(x):
    return x * x

def chao(ten, loi="Xin chào"):
    return f"{loi}, {ten}!"

assert binh_phuong(5) == 25
print(chao("An"), chao("Bình", loi="Chào"))
"""),
ex("Cơ bản", "BMI", "Viết `bmi(can_nang_kg, chieu_cao_m)` trả về chỉ số BMI **làm tròn 1 chữ số thập phân**. BMI = cân nặng / chiều cao².",
   "def bmi(can_nang_kg, chieu_cao_m):\n    # TODO\n    pass",
   "def bmi(can_nang_kg, chieu_cao_m):\n    return round(can_nang_kg / chieu_cao_m ** 2, 1)",
   "assert bmi(60, 1.7) == 20.8\nassert bmi(50, 1.6) == 19.5\nassert bmi(80, 2) == 20.0"),
ex("Cơ bản", "Đổi độ C sang độ F", "Viết `c_sang_f(c)` trả về nhiệt độ Fahrenheit, **làm tròn 1 chữ số**. Công thức: F = C × 9/5 + 32.",
   "def c_sang_f(c):\n    # TODO\n    pass",
   "def c_sang_f(c):\n    return round(c * 9 / 5 + 32, 1)",
   "assert c_sang_f(0) == 32\nassert c_sang_f(100) == 212\nassert c_sang_f(-40) == -40\nassert c_sang_f(37) == 98.6"),
ex("Săn lỗi", "Hai hàm bị lỗi", "Hai hàm sau có lỗi logic. Hãy tìm và sửa (không viết lại từ đầu). Gợi ý: thứ tự thực hiện phép tính và khoảng trắng.",
   "def trung_binh(a, b, c):\n    return a + b + c / 3\n\ndef ten_day_du(ho, ten):\n    return ho + ten",
   "def trung_binh(a, b, c):\n    return (a + b + c) / 3\n\ndef ten_day_du(ho, ten):\n    return ho + ' ' + ten",
   "assert trung_binh(3, 6, 9) == 6\nassert trung_binh(1, 2, 3) == 2\nassert ten_day_du('Nguyễn', 'An') == 'Nguyễn An'",
   note="Lỗi 1: ưu tiên phép tính (a + b + c / 3). Lỗi 2: thiếu dấu cách khi nối chuỗi."),
ex("Cơ bản", "Xếp loại điểm", "Viết `xep_loai(diem)` trả về `'Giỏi'` nếu điểm ≥ 8, `'Khá'` nếu ≥ 6.5, `'Trung bình'` nếu ≥ 5, còn lại `'Yếu'`.",
   "def xep_loai(diem):\n    # TODO\n    pass",
   "def xep_loai(diem):\n    if diem >= 8:\n        return 'Giỏi'\n    if diem >= 6.5:\n        return 'Khá'\n    if diem >= 5:\n        return 'Trung bình'\n    return 'Yếu'",
   "assert xep_loai(9) == 'Giỏi'\nassert xep_loai(8) == 'Giỏi'\nassert xep_loai(7) == 'Khá'\nassert xep_loai(5) == 'Trung bình'\nassert xep_loai(4.9) == 'Yếu'"),
ex("Nâng cao", "Số nguyên tố", "Viết `la_nguyen_to(n)` trả về `True` nếu `n` là số nguyên tố. Chỉ cần thử các ước từ 2 đến √n.",
   "def la_nguyen_to(n):\n    # TODO\n    pass",
   "def la_nguyen_to(n):\n    if n < 2:\n        return False\n    i = 2\n    while i * i <= n:\n        if n % i == 0:\n            return False\n        i += 1\n    return True",
   "assert all(la_nguyen_to(x) for x in [2, 3, 17, 97])\nassert not any(la_nguyen_to(x) for x in [0, 1, 15, 91])"),
ex("Nâng cao", "Đọc số an toàn", "Viết `doc_so_an_toan(text)` chuyển chuỗi thành số nguyên. Nếu không chuyển được thì trả về `None` (dùng `try/except`). Chuỗi có thể có khoảng trắng hai đầu.",
   "def doc_so_an_toan(text):\n    # TODO\n    pass",
   "def doc_so_an_toan(text):\n    try:\n        return int(text.strip())\n    except ValueError:\n        return None",
   "assert doc_so_an_toan('42') == 42\nassert doc_so_an_toan(' 7 ') == 7\nassert doc_so_an_toan('abc') is None\nassert doc_so_an_toan('') is None\nassert doc_so_an_toan('3.5') is None"),
ex("Nâng cao", "Giá trị mặc định", "Viết `tinh_tien(don_gia, so_luong, giam_gia=0.0)` trả về `don_gia * so_luong * (1 - giam_gia)`, làm tròn 2 chữ số.",
   "def tinh_tien(don_gia, so_luong, giam_gia=0.0):\n    # TODO\n    pass",
   "def tinh_tien(don_gia, so_luong, giam_gia=0.0):\n    return round(don_gia * so_luong * (1 - giam_gia), 2)",
   "assert tinh_tien(10, 3) == 30\nassert tinh_tien(10, 3, 0.1) == 27\nassert tinh_tien(9.99, 2, giam_gia=0.5) == 9.99"),
ex("Săn lỗi", "Phạm vi biến", "Hàm dưới đây báo `UnboundLocalError`. Sửa để `tang(dem)` nhận số và **trả về** số lớn hơn 1, không dùng biến toàn cục.",
   "dem = 0\ndef tang():\n    dem = dem + 1\n    return dem",
   "def tang(dem):\n    return dem + 1",
   "assert tang(0) == 1\nassert tang(5) == 6",
   note="Trong hàm, gán `dem = ...` biến nó thành biến cục bộ. Cách sửa tốt: truyền vào làm tham số, trả kết quả ra."),
ex("Thử thách", "Dãy Collatz", "Viết `collatz(n)` trả về số bước để đưa `n` về 1: nếu `n` chẵn thì chia 2, lẻ thì nhân 3 cộng 1. Ví dụ `collatz(6) = 8` (6→3→10→5→16→8→4→2→1).",
   "def collatz(n):\n    # TODO\n    pass",
   "def collatz(n):\n    buoc = 0\n    while n != 1:\n        n = n // 2 if n % 2 == 0 else 3 * n + 1\n        buoc += 1\n    return buoc",
   "assert collatz(1) == 0\nassert collatz(6) == 8\nassert collatz(27) == 111"),
ex("Thử thách", "Ước chung lớn nhất", "Viết `ucln(a, b)` bằng thuật toán Euclid (`ucln(a, b) = ucln(b, a % b)`, dừng khi `b == 0`).",
   "def ucln(a, b):\n    # TODO\n    pass",
   "def ucln(a, b):\n    while b != 0:\n        a, b = b, a % b\n    return a",
   "assert ucln(12, 18) == 6\nassert ucln(17, 5) == 1\nassert ucln(0, 5) == 5"),
]))

# ---------------------------------------------------------------- Buổi 2
S.append(dict(file="buoi02_du_lieu_chuoi_file", title="Buổi 2: Cấu trúc dữ liệu, chuỗi và file", cells=[
md("""# Buổi 2: list, dict, chuỗi và file
**Mục tiêu:** biểu diễn dữ liệu bằng list/dict, xử lý chuỗi, đọc file CSV. Đây là nền cho NumPy/Pandas và tiền xử lý văn bản ở giai đoạn 1."""),
md("## 1. list, tuple, dict, set"),
code("""
ds = [3, 1, 4, 1, 5]
print(ds[0], ds[-1], ds[1:3], ds[::-1], len(ds))
ds.append(9); ds.sort(); print(ds)

diem = {"An": 8.5, "Bình": 7.0}
diem["Chi"] = 9.0
print(diem["An"], diem.get("Dũng", 0), list(diem.keys()))
for ten, d in diem.items():
    print(ten, d)

print(set(ds))                    # bỏ phần tử trùng
toa_do = (3, 4)                   # tuple không đổi được
x, y = toa_do
"""),
md("""### List comprehension: viết gọn vòng lặp tạo list
```python
[x * x for x in range(5)]            # [0, 1, 4, 9, 16]
[x for x in ds if x % 2 == 0]        # lọc
{t: len(t) for t in ["a", "bb"]}     # dict comprehension
```
### Đoán kết quả
```python
a = [1, 2, 3]; b = a; b.append(4); print(a)
c = a[:]; c.append(5); print(a)
```"""),
ex("Cơ bản", "Đếm tần suất", "Viết `dem_tan_suat(ds)` trả về dict `{phần_tử: số_lần}`.",
   "def dem_tan_suat(ds):\n    # TODO\n    pass",
   "def dem_tan_suat(ds):\n    kq = {}\n    for x in ds:\n        kq[x] = kq.get(x, 0) + 1\n    return kq",
   "assert dem_tan_suat(['a', 'b', 'a']) == {'a': 2, 'b': 1}\nassert dem_tan_suat([]) == {}"),
ex("Cơ bản", "Loại trùng giữ thứ tự", "Viết `loai_trung(ds)` trả về list đã bỏ phần tử trùng, **giữ nguyên thứ tự xuất hiện đầu tiên**. (`set` không giữ thứ tự.)",
   "def loai_trung(ds):\n    # TODO\n    pass",
   "def loai_trung(ds):\n    da_co, kq = set(), []\n    for x in ds:\n        if x not in da_co:\n            da_co.add(x)\n            kq.append(x)\n    return kq",
   "assert loai_trung([3, 1, 3, 2, 1]) == [3, 1, 2]\nassert loai_trung([]) == []"),
ex("Nâng cao", "Điểm trung bình theo học sinh", "`bang` là dict `{tên: [điểm...]}`. Viết `diem_tb(bang)` trả về dict `{tên: điểm trung bình}` (làm tròn 2 chữ số).",
   "def diem_tb(bang):\n    # TODO\n    pass",
   "def diem_tb(bang):\n    return {ten: round(sum(d) / len(d), 2) for ten, d in bang.items()}",
   "assert diem_tb({'An': [8, 9], 'Bình': [6, 7, 8]}) == {'An': 8.5, 'Bình': 7.0}"),
ex("Nâng cao", "Top k", "Viết `top_k(diem, k)` nhận dict `{tên: điểm}` và trả về list `k` cặp `(tên, điểm)` điểm cao nhất, **điểm bằng nhau thì xếp theo tên A→Z**. Gợi ý: `sorted(..., key=lambda ...)`.",
   "def top_k(diem, k):\n    # TODO\n    pass",
   "def top_k(diem, k):\n    return sorted(diem.items(), key=lambda p: (-p[1], p[0]))[:k]",
   "assert top_k({'An': 8, 'Bình': 9, 'Chi': 8}, 2) == [('Bình', 9), ('An', 8)]\nassert top_k({'B': 5, 'A': 5}, 2) == [('A', 5), ('B', 5)]"),
ex("Nâng cao", "Chuẩn hóa min–max", "Viết `min_max(ds)` đưa các số về đoạn [0, 1] bằng `(x - min) / (max - min)`, làm tròn 2 chữ số, dùng list comprehension. Nếu tất cả bằng nhau, trả về list toàn `0.0`. *(Đây chính là bước chuẩn hóa dữ liệu trong ML.)*",
   "def min_max(ds):\n    # TODO\n    pass",
   "def min_max(ds):\n    lo, hi = min(ds), max(ds)\n    if hi == lo:\n        return [0.0 for _ in ds]\n    return [round((x - lo) / (hi - lo), 2) for x in ds]",
   "assert min_max([0, 5, 10]) == [0.0, 0.5, 1.0]\nassert min_max([3, 3]) == [0.0, 0.0]\nassert min_max([2, 4, 3]) == [0.0, 1.0, 0.5]"),
md("""## 2. Chuỗi
```python
s = "  Xin chào, Thế giới!  "
s.strip(); s.lower(); s.split(); "a-b".split("-"); " ".join(["x", "y"])
s.replace("chào", "hi"); "chào" in s; s.startswith("Xin")
```
Chuỗi **không đổi được**: các hàm trả về chuỗi mới."""),
code("""
import string
print(string.punctuation)
van_ban = "Xin chào, Thế giới!"
sach = "".join(ch for ch in van_ban if ch not in string.punctuation)
print(sach.lower().split())
"""),
ex("Cơ bản", "Chuẩn hóa văn bản", "Viết `chuan_hoa(van_ban)`: đổi chữ thường, **bỏ dấu câu** (`string.punctuation`), tách thành list từ. *(Bước đầu tiên của mọi pipeline xử lý văn bản.)*",
   "import string\n\ndef chuan_hoa(van_ban):\n    # TODO\n    pass",
   "import string\n\ndef chuan_hoa(van_ban):\n    sach = ''.join(ch for ch in van_ban if ch not in string.punctuation)\n    return sach.lower().split()",
   "assert chuan_hoa('Xin chào, Thế giới!') == ['xin', 'chào', 'thế', 'giới']\nassert chuan_hoa('  A  b ') == ['a', 'b']"),
ex("Nâng cao", "Đếm từ", "Viết `dem_tu(van_ban)` trả về dict tần suất từ, dùng `chuan_hoa` và `dem_tan_suat` ở trên.",
   "def dem_tu(van_ban):\n    # TODO\n    pass",
   "def dem_tu(van_ban):\n    return dem_tan_suat(chuan_hoa(van_ban))",
   "assert dem_tu('Tôi yêu AI. Tôi học AI!') == {'tôi': 2, 'yêu': 1, 'ai': 2, 'học': 1}"),
md("""## 3. File và CSV
Dùng `with open(...)` để file tự đóng. Với CSV nên dùng module `csv`. Ô sau tạo file mẫu."""),
code("""
import csv
with open("hocsinh.csv", "w", encoding="utf-8") as f:
    f.write("ten,lop,toan,van,anh\\n")
    f.write("An,10A,8,7,9\\nBình,10A,6,5,7\\nChi,10B,9,9,8\\nDũng,10B,4,6,5\\n")

with open("hocsinh.csv", encoding="utf-8") as f:
    for dong in csv.DictReader(f):
        print(dong)
"""),
ex("Nâng cao", "Đọc CSV", "Viết `doc_csv(duong_dan)` trả về list các dict, **đổi các cột `toan`, `van`, `anh` sang số thực** (`float`).",
   "import csv\n\ndef doc_csv(duong_dan):\n    # TODO\n    pass",
   "import csv\n\ndef doc_csv(duong_dan):\n    kq = []\n    with open(duong_dan, encoding='utf-8') as f:\n        for dong in csv.DictReader(f):\n            for cot in ('toan', 'van', 'anh'):\n                dong[cot] = float(dong[cot])\n            kq.append(dong)\n    return kq",
   "rows = doc_csv('hocsinh.csv')\nassert len(rows) == 4\nassert rows[0]['ten'] == 'An' and rows[0]['toan'] == 8.0"),
ex("Nâng cao", "Học sinh giỏi", "Viết `loc_gioi(rows, nguong)` trả về list **tên** học sinh có trung bình ba môn `>= nguong`, giữ thứ tự trong file.",
   "def loc_gioi(rows, nguong):\n    # TODO\n    pass",
   "def loc_gioi(rows, nguong):\n    return [r['ten'] for r in rows if (r['toan'] + r['van'] + r['anh']) / 3 >= nguong]",
   "rows = doc_csv('hocsinh.csv')\nassert loc_gioi(rows, 8) == ['An', 'Chi']\nassert loc_gioi(rows, 9) == []"),
ex("Thử thách", "Xây từ vựng và mã hóa", "Viết `xay_vocab(cau_list)`: nhận list câu (đã chữ thường, các từ cách nhau bằng dấu cách), trả về dict từ→ID với `'<pad>': 0`, `'<unk>': 1`, rồi các từ xếp theo **tần suất giảm dần, bằng nhau thì A→Z**, ID tăng dần từ 2.\nViết `ma_hoa(cau, vocab, do_dai)`: đổi câu thành list ID (từ lạ → `<unk>`), **cắt** nếu dài hơn `do_dai`, **đệm** `<pad>` bên phải nếu ngắn hơn. *(Chính là tokenization, vocabulary và padding của giai đoạn 1.)*",
   "def xay_vocab(cau_list):\n    # TODO\n    pass\n\ndef ma_hoa(cau, vocab, do_dai):\n    # TODO\n    pass",
   "def xay_vocab(cau_list):\n    dem = {}\n    for cau in cau_list:\n        for tu in cau.split():\n            dem[tu] = dem.get(tu, 0) + 1\n    vocab = {'<pad>': 0, '<unk>': 1}\n    for tu in sorted(dem, key=lambda t: (-dem[t], t)):\n        vocab[tu] = len(vocab)\n    return vocab\n\ndef ma_hoa(cau, vocab, do_dai):\n    ids = [vocab.get(tu, vocab['<unk>']) for tu in cau.split()][:do_dai]\n    return ids + [vocab['<pad>']] * (do_dai - len(ids))",
   "v = xay_vocab(['tôi yêu ai', 'tôi học ai ai'])\nassert v == {'<pad>': 0, '<unk>': 1, 'ai': 2, 'tôi': 3, 'học': 4, 'yêu': 5}\nassert ma_hoa('tôi yêu python', v, 5) == [3, 5, 1, 0, 0]\nassert ma_hoa('ai ai ai ai', v, 2) == [2, 2]"),
]))

# ---------------------------------------------------------------- Buổi 3
S.append(dict(file="buoi03_cong_cu_va_tong_quan_ai", title="Buổi 3: Công cụ và tổng quan AI", cells=[
md("""# Buổi 3: Terminal, Git và tổng quan AI (IAIO #1–25)
**Mục tiêu:** dùng được vài lệnh terminal và Git cơ bản, rồi mô tả một bài toán AI bằng khái niệm **tác tử – môi trường** và cài một tác tử đơn giản.

Phần 1–2 chạy trên Colab/Linux (lệnh bắt đầu bằng `!`). Phần 3 là Python thuần."""),
md("""## 1. Terminal: vài lệnh sống còn
| Lệnh | Việc làm |
|---|---|
| `pwd`, `ls -la`, `cd thư_mục` | Biết mình đang ở đâu, xem file |
| `mkdir -p a/b`, `rm file`, `rm -r thư_mục` | Tạo, xóa (xóa không có thùng rác) |
| `cat`, `head -n 3`, `grep chữ file`, `wc -l` | Xem và tìm trong file |
| `chmod +x file` | Cấp quyền chạy |
| `nvidia-smi`, `htop`, `ps` | Xem GPU, CPU, tiến trình trên máy chủ |

Trong notebook, `!lệnh` chạy một lệnh, `%cd` đổi thư mục làm việc."""),
code("""
!pwd
!mkdir -p thuc_hanh
%cd thuc_hanh
!echo "học AI" > a.txt
!ls -la
!cat a.txt
""", skip=True),
ex("Cơ bản", "Thực hành terminal", "Trong ô dưới, viết các lệnh (mỗi dòng bắt đầu bằng `!`) để: (1) tạo thư mục `bai_tap/du_lieu`, (2) tạo file `bai_tap/du_lieu/ghi_chu.txt` có **3 dòng**, trong đó ít nhất **2 dòng chứa chữ `AI`**. Gợi ý: dùng `echo \"...\" >` rồi `>>` để thêm dòng.",
   "# Viết các lệnh ở đây, ví dụ: !mkdir -p ...\n",
   "!mkdir -p bai_tap/du_lieu\n!echo \"hoc AI\" > bai_tap/du_lieu/ghi_chu.txt\n!echo \"hoc Python\" >> bai_tap/du_lieu/ghi_chu.txt\n!echo \"thi AI\" >> bai_tap/du_lieu/ghi_chu.txt",
   "import os\np = 'bai_tap/du_lieu/ghi_chu.txt'\nassert os.path.exists(p), 'Chưa có file ghi_chu.txt'\ndong = open(p, encoding='utf-8').read().splitlines()\nassert len(dong) == 3, 'File phải có đúng 3 dòng'\nassert sum('AI' in d for d in dong) >= 2, 'Cần ít nhất 2 dòng chứa AI'"),
md("""## 2. Git: lưu lịch sử làm bài
Ý tưởng: mỗi lần `commit` là một ảnh chụp có thể quay lại. Quy trình: sửa file → `git add` → `git commit`.

| Lệnh | Việc làm |
|---|---|
| `git init` | Tạo kho mới |
| `git status` | Xem trạng thái |
| `git add file` | Đưa vào vùng chờ |
| `git commit -m "lời nhắn"` | Lưu ảnh chụp |
| `git diff` | Xem thay đổi chưa lưu |
| `git restore file` | Bỏ thay đổi, quay về lần commit gần nhất |
| `git log --oneline` | Xem lịch sử |
| `git push` | Đẩy lên GitHub (cần tài khoản) |"""),
ex("Nâng cao", "Hai commit", "Trong thư mục `bai_tap/repo`: `git init`, tạo `README.md` rồi commit lần 1; sửa `README.md` (thêm 1 dòng) rồi commit lần 2. Đặt tên và email cục bộ bằng `git config user.name ...` và `git config user.email ...` trước khi commit.",
   "# Viết các lệnh ở đây (nhớ đứng đúng thư mục)\n",
   "!mkdir -p bai_tap/repo\n%cd bai_tap/repo\n!git init\n!git config user.name \"Hoc Sinh\"\n!git config user.email \"hs@example.com\"\n!echo \"# Bai tap\" > README.md\n!git add README.md\n!git commit -m \"Lan 1\"\n!echo \"Them dong\" >> README.md\n!git add README.md\n!git commit -m \"Lan 2\"\n%cd ../..",
   "import subprocess, os\nassert os.path.isdir('bai_tap/repo/.git'), 'Chưa git init'\nlog = subprocess.run(['git', 'log', '--oneline'], cwd='bai_tap/repo', capture_output=True, text=True).stdout.strip().splitlines()\nassert len(log) >= 2, 'Cần ít nhất 2 commit'\nst = subprocess.run(['git', 'status', '--porcelain'], cwd='bai_tap/repo', capture_output=True, text=True).stdout.strip()\nassert st == '', 'Còn thay đổi chưa commit'"),
ex("Nâng cao", "Cứu file bị sửa nhầm", "Sửa `README.md` thành `HONG` (ghi đè), kiểm tra bằng `git diff`, rồi dùng `git restore README.md` để khôi phục. Sau cùng file phải là bản đã commit.",
   "# Viết các lệnh ở đây\n",
   "!echo \"HONG\" > bai_tap/repo/README.md\n!git -C bai_tap/repo diff\n!git -C bai_tap/repo restore README.md",
   "txt = open('bai_tap/repo/README.md', encoding='utf-8').read()\nassert 'HONG' not in txt, 'File vẫn chứa HONG'\nassert 'Them dong' in txt, 'File không về bản commit gần nhất'"),
md("""## 3. Tổng quan AI: tác tử và môi trường
**Tác tử (agent)** nhận **cảm nhận (percept)** từ **môi trường** qua **cảm biến**, rồi chọn **hành động** tác động lên môi trường qua **cơ cấu chấp hành**. Mô tả bài toán bằng **PEAS**:

| | Ý nghĩa | Ví dụ: xe tự lái |
|---|---|---|
| **P**erformance | Đo thế nào là tốt | An toàn, đúng giờ, tiết kiệm |
| **E**nvironment | Tác tử sống ở đâu | Đường, xe khác, người đi bộ |
| **A**ctuators | Tác tử làm được gì | Lái, ga, phanh |
| **S**ensors | Tác tử thấy gì | Camera, LIDAR, GPS |

**Các trục phân loại môi trường:** quan sát đầy đủ hay một phần · một hay nhiều tác tử · xác định hay ngẫu nhiên · tĩnh hay động · rời rạc hay liên tục.

**Các loại tác tử:** phản xạ đơn giản → có bộ nhớ/mô hình thế giới → hướng mục tiêu → hướng tiện ích → có khả năng học.

### Thảo luận (làm trên giấy, nhóm 3 người, 10 phút)
Với mỗi môi trường: **cờ vua, xe tự lái, robot hút bụi, phân loại thư rác, chatbot** hãy điền 5 trục phân loại. Chỗ nào nhóm không thống nhất, ghi lại lý do: đó thường là chỗ hay bị hỏi."""),
code("""
# Môi trường robot hút bụi hai ô A, B (gần với ví dụ trong sách AIMA)
def moi_truong_hut_bui(tac_tu, ban_dau=("Dirty", "Dirty"), vi_tri="A", so_buoc=10):
    o = {"A": ban_dau[0], "B": ban_dau[1]}
    diem, nhat_ky = 0, []
    for _ in range(so_buoc):
        hanh_dong = tac_tu((vi_tri, o[vi_tri]))   # tác tử chỉ thấy ô hiện tại
        if hanh_dong == "Hut":
            o[vi_tri] = "Clean"
        elif hanh_dong == "Phai":
            vi_tri = "B"; diem -= 1
        elif hanh_dong == "Trai":
            vi_tri = "A"; diem -= 1
        diem += sum(1 for v in o.values() if v == "Clean")   # +1 mỗi ô sạch sau mỗi bước
        nhat_ky.append((hanh_dong, dict(o), vi_tri))
    return diem, nhat_ky
"""),
ex("Cơ bản", "Mô tả PEAS", "Hoàn thành hàm `peas_robot_hut_bui()` trả về dict có 4 khóa `'P'`, `'E'`, `'A'`, `'S'`, mỗi khóa là **list ít nhất 2 chuỗi** mô tả cho robot hút bụi.",
   "def peas_robot_hut_bui():\n    # TODO\n    pass",
   "def peas_robot_hut_bui():\n    return {\n        'P': ['sàn sạch', 'ít tốn điện'],\n        'E': ['các phòng', 'đồ đạc', 'người và thú nuôi'],\n        'A': ['bánh xe', 'chổi và máy hút'],\n        'S': ['cảm biến bụi', 'cảm biến va chạm', 'camera'],\n    }",
   "r = peas_robot_hut_bui()\nassert set(r) == {'P', 'E', 'A', 'S'}\nassert all(isinstance(v, list) and len(v) >= 2 and all(isinstance(x, str) and x for x in v) for v in r.values())"),
ex("Cơ bản", "Tác tử phản xạ", "Viết `tac_tu_phan_xa(percept)`, với `percept = (vị_trí, tình_trạng)`. Nếu ô đang `'Dirty'` trả về `'Hut'`; ngược lại, ở `'A'` trả về `'Phai'`, ở `'B'` trả về `'Trai'`.",
   "def tac_tu_phan_xa(percept):\n    # TODO\n    pass",
   "def tac_tu_phan_xa(percept):\n    vi_tri, tinh_trang = percept\n    if tinh_trang == 'Dirty':\n        return 'Hut'\n    return 'Phai' if vi_tri == 'A' else 'Trai'",
   "assert tac_tu_phan_xa(('A', 'Dirty')) == 'Hut'\nassert tac_tu_phan_xa(('A', 'Clean')) == 'Phai'\nassert tac_tu_phan_xa(('B', 'Clean')) == 'Trai'\ndiem, _ = moi_truong_hut_bui(tac_tu_phan_xa)\nassert diem > 0"),
ex("Nâng cao", "Tác tử có bộ nhớ", "Tác tử phản xạ cứ đi qua đi lại dù cả hai ô đã sạch, mất điểm vô ích. Viết `tao_tac_tu_bo_nho()` trả về một hàm tác tử **nhớ các ô đã thấy sạch**; khi đã thấy cả hai ô sạch thì trả về `'Dung'` (đứng yên). Với `ban_dau=('Clean','Clean')` điểm phải **cao hơn** tác tử phản xạ.",
   "def tao_tac_tu_bo_nho():\n    # TODO: dùng một set để nhớ\n    pass",
   "def tao_tac_tu_bo_nho():\n    da_sach = set()\n    def tac_tu(percept):\n        vi_tri, tinh_trang = percept\n        if tinh_trang == 'Dirty':\n            return 'Hut'\n        da_sach.add(vi_tri)\n        if len(da_sach) == 2:\n            return 'Dung'\n        return 'Phai' if vi_tri == 'A' else 'Trai'\n    return tac_tu",
   "d_pxa, _ = moi_truong_hut_bui(tac_tu_phan_xa, ban_dau=('Clean', 'Clean'))\nd_nho, _ = moi_truong_hut_bui(tao_tac_tu_bo_nho(), ban_dau=('Clean', 'Clean'))\nassert d_nho > d_pxa, f'Điểm bộ nhớ {d_nho} chưa hơn phản xạ {d_pxa}'\nd2, log = moi_truong_hut_bui(tao_tac_tu_bo_nho(), ban_dau=('Dirty', 'Dirty'))\nassert all(v == 'Clean' for v in log[-1][1].values())"),
ex("Thử thách", "Chatbot luật", "Viết `chatbot(cau)` trả về câu trả lời theo luật (không phân biệt hoa thường): chứa `'xin chào'` → `'Chào bạn!'`; chứa `'tên'` → `'Tôi là một chatbot đơn giản.'`; chứa `'cảm ơn'` → `'Không có gì!'`; còn lại → `'Tôi chưa hiểu.'`. Sau đó **viết 2–3 câu** (ghi vào ô Markdown): chatbot này thuộc loại tác tử nào, và nó thiếu gì để được gọi là thông minh?",
   "def chatbot(cau):\n    # TODO\n    pass",
   "def chatbot(cau):\n    c = cau.lower()\n    if 'xin chào' in c:\n        return 'Chào bạn!'\n    if 'tên' in c:\n        return 'Tôi là một chatbot đơn giản.'\n    if 'cảm ơn' in c:\n        return 'Không có gì!'\n    return 'Tôi chưa hiểu.'",
   "assert chatbot('Xin chào!') == 'Chào bạn!'\nassert chatbot('Bạn tên gì?') == 'Tôi là một chatbot đơn giản.'\nassert chatbot('Cảm ơn nhé') == 'Không có gì!'\nassert chatbot('abc') == 'Tôi chưa hiểu.'",
   note="Đây là tác tử phản xạ đơn giản (luật điều kiện–hành động): không có trạng thái, không học, không mục tiêu."),
]))

# ---------------------------------------------------------------- Buổi 4 (luyện tập thêm)
S.append(dict(file="buoi04_luyen_tap_them", title="Buổi 4: Luyện tập thêm kiểu VOAI", cells=[
md("""# Buổi 4: Luyện tập thêm (kiểu vòng loại VOAI)
**Mục tiêu:** củng cố Python, xử lý dữ liệu nhỏ và tư duy tác tử bằng các bài **không dùng thư viện**, rồi nối sang ML (softmax, KNN, gradient descent).

**Cách làm:** mỗi bài có đề, ô code `TODO` và ô test in `✓ Đạt`. Làm theo thứ tự tầng: **Cơ bản → Nâng cao → Thử thách**. Bài ở tầng Thử thách là phần gần nhất với đề thực hành của vòng chung kết.

**Mẹo thi:** đọc kỹ ví dụ vào/ra, tự viết thêm 2 test biên (rỗng, một phần tử, số âm) trước khi nộp.

*Trắc nghiệm đi kèm: mở `quiz.html` (bộ câu hỏi Giai đoạn 0, có chế độ thi thử).*"""),
md("## Tầng 1: Cơ bản"),
ex("Cơ bản", "Đếm nguyên âm", "Viết `dem_nguyen_am(s)` đếm số nguyên âm `a e i o u` (không phân biệt hoa thường) trong chuỗi `s`. Chỉ xét chữ cái tiếng Anh, không xét chữ có dấu.",
   "def dem_nguyen_am(s):\n    # TODO\n    pass",
   "def dem_nguyen_am(s):\n    return sum(1 for c in s.lower() if c in 'aeiou')",
   "assert dem_nguyen_am('Hello World') == 3\nassert dem_nguyen_am('') == 0\nassert dem_nguyen_am('AEIOU') == 5\nassert dem_nguyen_am('xyz') == 0"),
ex("Cơ bản", "Chuỗi đối xứng", "Viết `la_doi_xung(s)` trả về `True` nếu `s` đọc xuôi ngược như nhau, **bỏ qua khoảng trắng và hoa/thường**.",
   "def la_doi_xung(s):\n    # TODO\n    pass",
   "def la_doi_xung(s):\n    t = s.replace(' ', '').lower()\n    return t == t[::-1]",
   "assert la_doi_xung('Madam') is True\nassert la_doi_xung('A man a plan a canal Panama') is True\nassert la_doi_xung('hello') is False\nassert la_doi_xung('') is True"),
ex("Cơ bản", "Chuẩn hóa tên", "Viết `chuan_hoa_ten(s)`: bỏ khoảng trắng thừa ở đầu, cuối và giữa các từ, rồi viết hoa chữ cái đầu mỗi từ, còn lại viết thường.",
   "def chuan_hoa_ten(s):\n    # TODO\n    pass",
   "def chuan_hoa_ten(s):\n    return ' '.join(w.capitalize() for w in s.split())",
   "assert chuan_hoa_ten('  nGuyEn   vAn  a ') == 'Nguyen Van A'\nassert chuan_hoa_ten('an') == 'An'\nassert chuan_hoa_ten('') == ''"),
ex("Cơ bản", "Số hoàn hảo", "Viết `la_so_hoan_hao(n)`: `True` nếu `n` bằng tổng các ước **dương nhỏ hơn n** (ví dụ 6 = 1 + 2 + 3). Với `n < 2` trả về `False`.",
   "def la_so_hoan_hao(n):\n    # TODO\n    pass",
   "def la_so_hoan_hao(n):\n    if n < 2:\n        return False\n    return sum(d for d in range(1, n) if n % d == 0) == n",
   "assert la_so_hoan_hao(6) and la_so_hoan_hao(28) and la_so_hoan_hao(496)\nassert not la_so_hoan_hao(12)\nassert not la_so_hoan_hao(1)\nassert not la_so_hoan_hao(0)"),
md("## Tầng 2: Nâng cao"),
ex("Nâng cao", "Thống kê mô tả", "Viết `thong_ke(ds)` trả về dict `{'tb': ..., 'min': ..., 'max': ..., 'std': ...}` cho danh sách số `ds` (không rỗng). `std` là **độ lệch chuẩn tổng thể** (chia cho n). Làm tròn `tb` và `std` đến 2 chữ số.",
   "def thong_ke(ds):\n    # TODO\n    pass",
   "def thong_ke(ds):\n    n = len(ds)\n    tb = sum(ds) / n\n    var = sum((x - tb) ** 2 for x in ds) / n\n    return {'tb': round(tb, 2), 'min': min(ds), 'max': max(ds), 'std': round(var ** 0.5, 2)}",
   "r = thong_ke([2, 4, 4, 4, 5, 5, 7, 9])\nassert r == {'tb': 5.0, 'min': 2, 'max': 9, 'std': 2.0}\nassert thong_ke([3]) == {'tb': 3.0, 'min': 3, 'max': 3, 'std': 0.0}"),
ex("Nâng cao", "Chuẩn hóa z-score", "Viết `zscore(ds)` trả về danh sách `(x - tb) / std` (std tổng thể), mỗi giá trị làm tròn 3 chữ số. Nếu `std == 0` trả về danh sách toàn `0.0`.",
   "def zscore(ds):\n    # TODO\n    pass",
   "def zscore(ds):\n    n = len(ds)\n    tb = sum(ds) / n\n    std = (sum((x - tb) ** 2 for x in ds) / n) ** 0.5\n    if std == 0:\n        return [0.0] * n\n    return [round((x - tb) / std, 3) for x in ds]",
   "assert zscore([2, 4, 4, 4, 5, 5, 7, 9]) == [-1.5, -0.5, -0.5, -0.5, 0.0, 0.0, 1.0, 2.0]\nassert zscore([5, 5, 5]) == [0.0, 0.0, 0.0]"),
ex("Nâng cao", "Thống kê log", "Cho nhiều dòng log dạng `\"[ERROR] mô tả\"`, `\"[INFO] ...\"`, `\"[WARN] ...\"`. Viết `dem_log(text)` trả về dict đếm số dòng theo mức (`ERROR`, `INFO`, `WARN`). Bỏ qua dòng rỗng và dòng không có `[...]` ở đầu. *(giống `grep -c` ở terminal)*",
   "def dem_log(text):\n    # TODO\n    pass",
   "def dem_log(text):\n    kq = {}\n    for dong in text.splitlines():\n        dong = dong.strip()\n        if dong.startswith('[') and ']' in dong:\n            muc = dong[1:dong.index(']')]\n            kq[muc] = kq.get(muc, 0) + 1\n    return kq",
   "log = '[INFO] start\\n[ERROR] gpu not found\\n\\n[INFO] load data\\nrandom line\\n[ERROR] oom\\n[WARN] slow'\nassert dem_log(log) == {'INFO': 2, 'ERROR': 2, 'WARN': 1}\nassert dem_log('') == {}"),
ex("Nâng cao", "Túi từ (bag of words)", "Cho `vocab` (list từ, thứ tự cố định) và câu `s`. Viết `bag_of_words(s, vocab)` trả về list đếm số lần mỗi từ của `vocab` xuất hiện trong `s` (tách theo khoảng trắng, đưa về chữ thường, bỏ dấu `.,!?` ở hai đầu từ).",
   "def bag_of_words(s, vocab):\n    # TODO\n    pass",
   "def bag_of_words(s, vocab):\n    tu = [w.strip('.,!?') for w in s.lower().split()]\n    return [tu.count(v) for v in vocab]",
   "vocab = ['toi', 'thich', 'ai', 'hoc']\nassert bag_of_words('Toi thich AI. Toi thich hoc!', vocab) == [2, 2, 1, 1]\nassert bag_of_words('', vocab) == [0, 0, 0, 0]\nassert bag_of_words('xin chao', vocab) == [0, 0, 0, 0]"),
ex("Nâng cao", "Độ chính xác và ma trận nhầm lẫn", "Cho hai list nhãn `y_true`, `y_pred` gồm 0/1. Viết `danh_gia(y_true, y_pred)` trả về dict `{'tp','fp','fn','tn','acc','precision','recall'}`. `acc`, `precision`, `recall` làm tròn 3 chữ số; nếu mẫu số bằng 0 thì trả về `0.0`.",
   "def danh_gia(y_true, y_pred):\n    # TODO\n    pass",
   "def danh_gia(y_true, y_pred):\n    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)\n    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)\n    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)\n    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)\n    def chia(a, b):\n        return round(a / b, 3) if b else 0.0\n    return {'tp': tp, 'fp': fp, 'fn': fn, 'tn': tn, 'acc': chia(tp + tn, len(y_true)), 'precision': chia(tp, tp + fp), 'recall': chia(tp, tp + fn)}",
   "r = danh_gia([1, 1, 0, 0, 1, 0], [1, 0, 0, 1, 1, 0])\nassert (r['tp'], r['fp'], r['fn'], r['tn']) == (2, 1, 1, 2)\nassert r['acc'] == 0.667 and r['precision'] == 0.667 and r['recall'] == 0.667\nr2 = danh_gia([0, 0], [0, 0])\nassert r2['precision'] == 0.0 and r2['recall'] == 0.0 and r2['acc'] == 1.0",
   note="Bẫy: nếu 95% mẫu là lớp 0 thì mô hình luôn đoán 0 đã có acc 0.95 nhưng recall bằng 0. Đây là câu trắc nghiệm rất hay gặp."),
ex("Nâng cao", "Tác tử dựa trên tiện ích", "Một tác tử chọn hành động có **giá trị kỳ vọng** lớn nhất. `hanh_dong` là dict `{tên: [(xác_suất, lợi_ích), ...]}`. Viết `chon_hanh_dong(hanh_dong)` trả về tên hành động tốt nhất. Nếu hòa, chọn tên đứng đầu theo thứ tự bảng chữ cái.",
   "def chon_hanh_dong(hanh_dong):\n    # TODO\n    pass",
   "def chon_hanh_dong(hanh_dong):\n    def ev(k):\n        return sum(p * u for p, u in hanh_dong[k])\n    return sorted(hanh_dong, key=lambda k: (-ev(k), k))[0]",
   "h = {'di_bo': [(1.0, 5)], 'taxi': [(0.8, 10), (0.2, -20)], 'xe_buyt': [(0.5, 9), (0.5, 3)]}\nassert chon_hanh_dong(h) == 'xe_buyt'\nassert chon_hanh_dong({'b': [(1, 1)], 'a': [(1, 1)]}) == 'a'",
   note="Giá trị kỳ vọng: đi bộ 5, taxi 0.8*10+0.2*(-20)=4, xe buýt 6. Đây là ý tưởng của tác tử dựa trên tiện ích (utility-based agent)."),
md("## Tầng 3: Thử thách (nối sang ML)"),
ex("Thử thách", "Softmax ổn định", "Viết `softmax(xs)` bằng Python thuần, trả về list xác suất làm tròn 4 chữ số. Phải **trừ đi `max(xs)`** trước khi lấy mũ để không bị tràn số khi `xs` lớn (ví dụ 1000).",
   "import math\n\ndef softmax(xs):\n    # TODO\n    pass",
   "import math\n\ndef softmax(xs):\n    m = max(xs)\n    e = [math.exp(x - m) for x in xs]\n    s = sum(e)\n    return [round(v / s, 4) for v in e]",
   "assert softmax([1, 1]) == [0.5, 0.5]\nassert softmax([2, 1, 0.1]) == [0.6590, 0.2424, 0.0986]\nassert softmax([1000, 1000]) == [0.5, 0.5]\nassert abs(sum(softmax([3, 1, 2])) - 1) < 1e-3"),
ex("Thử thách", "KNN tự cài đặt", "Viết `knn(X, y, x_moi, k)`: `X` là list điểm (list số), `y` là nhãn, trả về nhãn **xuất hiện nhiều nhất** trong `k` điểm gần `x_moi` nhất (khoảng cách Euclid). Nếu hòa phiếu, chọn nhãn của điểm gần nhất trong các nhãn hòa.",
   "def knn(X, y, x_moi, k):\n    # TODO\n    pass",
   "def knn(X, y, x_moi, k):\n    d = sorted((sum((a - b) ** 2 for a, b in zip(p, x_moi)), i) for i, p in enumerate(X))[:k]\n    dem = {}\n    for _, i in d:\n        dem[y[i]] = dem.get(y[i], 0) + 1\n    tot = max(dem.values())\n    for _, i in d:\n        if dem[y[i]] == tot:\n            return y[i]",
   "X = [[0, 0], [0, 1], [1, 0], [5, 5], [5, 6], [6, 5]]\ny = ['A', 'A', 'A', 'B', 'B', 'B']\nassert knn(X, y, [0.5, 0.5], 3) == 'A'\nassert knn(X, y, [5.5, 5.5], 3) == 'B'\nassert knn(X, y, [3, 3], 1) in ('A', 'B')\nassert knn([[0], [10], [11]], ['A', 'B', 'B'], [4], 3) == 'B'\nassert knn([[0], [2]], ['A', 'B'], [1.2], 2) == 'B'"),
ex("Thử thách", "Gradient descent 1 chiều", "Cho `f(x) = (x - 3)² + 1`. Viết `gd(x0, lr, so_buoc)` thực hiện `so_buoc` lần cập nhật `x ← x - lr * f'(x)` rồi trả về `x` cuối. Tự tính đạo hàm `f'(x)`.",
   "def gd(x0, lr, so_buoc):\n    # TODO\n    pass",
   "def gd(x0, lr, so_buoc):\n    x = x0\n    for _ in range(so_buoc):\n        x = x - lr * 2 * (x - 3)\n    return x",
   "assert abs(gd(0, 0.1, 100) - 3) < 1e-6\nassert gd(0, 0.1, 0) == 0\nassert abs(gd(0, 0.25, 1) - 1.5) < 1e-9\nassert abs(gd(10, 1.0, 1) - (-4)) < 1e-9",
   note="Với lr = 1.0, x dao động quanh 3 mà không hội tụ (10 → -4 → 10 ...). Lr = 1.1 thì phân kỳ. Đây là minh họa tốt cho câu hỏi 'learning rate quá lớn thì sao?'."),
ex("Thử thách", "Chia train/test có hạt giống", "Viết `chia_train_test(n, ti_le_test, seed)` trả về `(train_idx, test_idx)`: xáo trộn các chỉ số `0..n-1` bằng `random.Random(seed)`, lấy `round(n * ti_le_test)` chỉ số cuối làm test. Cùng `seed` phải cho cùng kết quả; hai tập không giao nhau và hợp lại đủ `n` chỉ số.",
   "import random\n\ndef chia_train_test(n, ti_le_test, seed):\n    # TODO\n    pass",
   "import random\n\ndef chia_train_test(n, ti_le_test, seed):\n    idx = list(range(n))\n    random.Random(seed).shuffle(idx)\n    k = round(n * ti_le_test)\n    return idx[:n - k], idx[n - k:]",
   "a = chia_train_test(10, 0.2, 42)\nb = chia_train_test(10, 0.2, 42)\nassert a == b\ntr, te = a\nassert len(te) == 2 and len(tr) == 8\nassert set(tr).isdisjoint(te) and sorted(tr + te) == list(range(10))\nassert chia_train_test(10, 0.2, 1) != chia_train_test(10, 0.2, 2)\nassert chia_train_test(5, 0, 0)[1] == []",
   note="Điểm cần nhấn: hạt giống cố định để kết quả tái lập được; tập test không được lọt vào lúc huấn luyện (rò rỉ dữ liệu)."),
]))

# ---------------------------------------------------------------- Sinh notebook
def cell(kind, src):
    base = {"cell_type": kind, "metadata": {}, "source": src.splitlines(True)}
    if kind == "code":
        base.update(execution_count=None, outputs=[])
    return base

def build(s, teacher):
    cells = []
    for c in s["cells"]:
        if c[0] == "md":
            cells.append(cell("markdown", c[1]))
        elif c[0] == "code":
            cells.append(cell("code", c[1]))
        else:
            _, level, title, desc, stub, sol, tests, note = c
            cells.append(cell("markdown", f"### Bài tập · {level} · {title}\n{desc}"))
            cells.append(cell("code", sol if teacher else stub))
            cells.append(cell("code", tests + "\nprint('✓ Đạt: " + title.replace("'", "") + "')"))
            if teacher and note:
                cells.append(cell("markdown", f"> **Ghi chú cho giáo viên:** {note}"))
    meta = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"}, "colab": {"provenance": []}}
    return {"cells": cells, "metadata": meta, "nbformat": 4, "nbformat_minor": 5}

def write_all():
    for sub in ("hs", "gv"):
        os.makedirs(os.path.join(HERE, sub), exist_ok=True)
    for s in S:
        for sub, teacher in (("hs", False), ("gv", True)):
            nb = build(s, teacher)
            for i, c in enumerate(nb["cells"]):
                c["id"] = f"c{i:03d}"
            with open(os.path.join(HERE, sub, s["file"] + ".ipynb"), "w", encoding="utf-8") as f:
                json.dump(nb, f, ensure_ascii=False, indent=1)
    print("Đã tạo", len(S), "buổi x 2 bản")

# ---------------------------------------------------------------- Kiểm tra
def run_code(src, ns, cwd):
    out = []
    for line in src.splitlines():
        if line.startswith("!"):
            subprocess.run(line[1:], shell=True, cwd=os.getcwd(), check=True, capture_output=True)
        elif line.startswith("%cd"):
            os.chdir(line[3:].strip())
        else:
            out.append(line)
    exec("\n".join(out), ns)

def test_all():
    bad = 0
    for s in S:
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp); ns = {"__name__": "t"}
            try:
                for c in s["cells"]:
                    if c[0] == "code" and not c[2]:
                        run_code(c[1], ns, tmp)
                    elif c[0] == "ex":
                        run_code(c[5], ns, tmp); run_code(c[6], ns, tmp)
                print("OK  GV  ", s["file"])
            except Exception:
                bad += 1; print("LỖI GV", s["file"]); traceback.print_exc()
        # bản hs: mỗi bài chưa làm phải THẤT BẠI
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp); ns = {"__name__": "t"}
            for c in s["cells"]:
                if c[0] == "code" and not c[2]:
                    try: run_code(c[1], ns, tmp)
                    except Exception: pass
                elif c[0] == "ex":
                    ns2 = dict(ns)
                    try:
                        run_code(c[4], ns2, tmp); run_code(c[6], ns2, tmp)
                    except Exception:
                        continue
                    bad += 1; print("TEST QUÁ DỄ (bản hs vẫn qua):", s["file"], c[2])
    os.chdir(HERE)
    print("Tổng lỗi:", bad)
    return bad

if __name__ == "__main__":
    if "--test" in sys.argv: sys.exit(1 if test_all() else 0)
    write_all()
