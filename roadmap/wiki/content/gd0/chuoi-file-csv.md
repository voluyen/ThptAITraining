---
title: Chuỗi, đọc ghi file và CSV
author: Nhóm biên soạn lớp AI
reviewer: Chưa có
level: Beginner
topics: Python cơ bản; Tokenization; Xây từ vựng; Chuẩn hóa văn bản
tags: python, chuỗi, file, csv
iaio: Không có đơn vị riêng
ioai: Data Processing - Tokenization (Practice)
---
# Giới thiệu
Dữ liệu thật nằm trong **file** và **văn bản**. Bài này dạy cách xử lý chuỗi, đọc file CSV, và làm các bước đầu tiên của tiền xử lý văn bản (chuẩn hóa, tách từ, xây từ vựng) mà bạn sẽ dùng lại ở giai đoạn 1.

Bạn nên biết trước: [list, dict, set](#/gd0/cau-truc-du-lieu).

# Beginner
## Chuỗi
Chuỗi **không sửa được**: các hàm trả về một chuỗi mới.

```python
s = "  Xin chào, Thế giới!  "
print(s.strip())              # bỏ khoảng trắng hai đầu
print(s.lower())              # chữ thường
print(s.split())              # tách theo khoảng trắng
print("a-b-c".split("-"))     # ['a', 'b', 'c']
print(" ".join(["x", "y"]))   # 'x y'
print("chào" in s, s.startswith("  X"))
print(s.replace("Thế giới", "AI"))
```

Chuỗi cũng cắt lát như list: `"python"[0:3]` là `"pyt"`.

## Chuẩn hóa văn bản
Bước đầu của hầu hết pipeline xử lý văn bản: đưa về chữ thường, bỏ dấu câu, tách từ.

```python
import string

def chuan_hoa(van_ban):
    sach = "".join(ch for ch in van_ban if ch not in string.punctuation)
    return sach.lower().split()

print(chuan_hoa("Xin chào, Thế giới!"))   # ['xin', 'chào', 'thế', 'giới']
```

## Đọc và ghi file
Luôn dùng `with open(...)` để file được đóng tự động, và nhớ `encoding="utf-8"` với tiếng Việt.

```python
with open("ghi_chu.txt", "w", encoding="utf-8") as f:
    f.write("Dòng 1\n")
    f.write("Dòng 2\n")

with open("ghi_chu.txt", encoding="utf-8") as f:
    for dong in f:
        print(dong.strip())
```

Chế độ mở: `"r"` đọc (mặc định), `"w"` ghi đè, `"a"` ghi thêm vào cuối.

## File CSV
**CSV** là bảng dữ liệu dạng chữ, mỗi dòng một bản ghi, các cột cách nhau bằng dấu phẩy.

```python
import csv

with open("hocsinh.csv", "w", encoding="utf-8") as f:
    f.write("ten,lop,toan,van\n")
    f.write("An,10A,8,7\nBình,10A,6,5\nChi,10B,9,9\n")

with open("hocsinh.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(rows[0])                    # {'ten': 'An', 'lop': '10A', 'toan': '8', 'van': '7'}
print(type(rows[0]["toan"]))      # <class 'str'>  giá trị vẫn là chuỗi!
```

> **Lưu ý:** mọi giá trị đọc từ CSV đều là **chuỗi**. Muốn tính toán phải đổi sang số bằng `float(...)`.

```python
for r in rows:
    r["toan"], r["van"] = float(r["toan"]), float(r["van"])

tb = {r["ten"]: (r["toan"] + r["van"]) / 2 for r in rows}
print(tb)        # {'An': 7.5, 'Bình': 5.5, 'Chi': 9.0}
```

# Intermediate
## Xây từ vựng và mã hóa văn bản
Mô hình chỉ hiểu **số**. Quy trình chuẩn: tách từ (token) → lập **từ vựng** (vocabulary) ánh xạ từ sang ID → đổi câu thành dãy ID → **đệm** (padding) về cùng độ dài.

```python
def xay_vocab(cau_list):
    dem = {}
    for cau in cau_list:
        for tu in cau.split():
            dem[tu] = dem.get(tu, 0) + 1
    vocab = {"<pad>": 0, "<unk>": 1}          # <pad>: đệm, <unk>: từ lạ
    for tu in sorted(dem, key=lambda t: (-dem[t], t)):
        vocab[tu] = len(vocab)
    return vocab

def ma_hoa(cau, vocab, do_dai):
    ids = [vocab.get(tu, vocab["<unk>"]) for tu in cau.split()][:do_dai]
    return ids + [vocab["<pad>"]] * (do_dai - len(ids))

v = xay_vocab(["tôi yêu ai", "tôi học ai ai"])
print(v)
print(ma_hoa("tôi yêu python", v, 5))   # [3, 5, 1, 0, 0]
```

Ở giai đoạn 1 bạn sẽ gặp lại đúng các bước này trong tiền xử lý văn bản, kèm Bag-of-Words và TF-IDF.

> **Cảnh báo:** từ vựng chỉ được xây từ **tập huấn luyện**. Xây từ cả tập kiểm tra là *rò rỉ dữ liệu* (data leakage).

## Đếm nhanh với Counter
```python
from collections import Counter
print(Counter(chuan_hoa("Tôi yêu AI. Tôi học AI!")).most_common(2))
```

## JSON
```python
import json
data = {"ten": "An", "diem": [8, 9]}
chuoi = json.dumps(data, ensure_ascii=False)
print(chuoi)
print(json.loads(chuoi)["diem"])
```

# Bài tập áp dụng
- [Notebook buổi 2 (bản học sinh)](notebooks/hs/buoi02_du_lieu_chuoi_file.ipynb): chuẩn hóa văn bản, đếm từ, đọc CSV, lọc học sinh giỏi, xây vocabulary và mã hóa.
- Tự luyện: đọc `02. Libraries for AI (2)/data/student-por.csv` (dấu phân cách là `;`), tính điểm cuối kỳ trung bình theo trường.

# Tham khảo
- [Automate the Boring Stuff](https://automatetheboringstuff.com): chương về chuỗi và file.
- [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/): chương về tokenization (để đọc tiếp ở giai đoạn 1).
