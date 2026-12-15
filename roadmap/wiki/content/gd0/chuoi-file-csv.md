---
title: Chuỗi, đọc ghi file và CSV
author: Võ Luyện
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
Bài tập xếp theo mức độ từ dễ đến nâng cao. Hãy tự làm trước khi mở lời giải.

## Dễ

**Bài 1. Đếm từ**

Viết hàm `dem_tu(s)` trả về số từ trong câu `s` (các từ cách nhau bởi một hoặc nhiều khoảng trắng).

```python
print(dem_tu('  tri  tue nhan tao '), dem_tu(''))
```
Kết quả mong đợi:
```text
4 0
```
:::spoiler Gợi ý và lời giải
`split()` không đối số tự bỏ khoảng trắng thừa. `split(' ')` thì **không** (nó sinh ra chuỗi rỗng).

```python
def dem_tu(s):
    return len(s.split())
```
:::

## Trung bình

**Bài 2. Anagram**

Hai chuỗi là anagram nếu cùng gồm các chữ cái như nhau (bỏ qua khoảng trắng và hoa/thường). Viết `la_anagram(a, b)`.

```python
print(la_anagram('Listen', 'Silent'), la_anagram('a gentleman', 'elegant man'), la_anagram('abc', 'abd'))
```
Kết quả mong đợi:
```text
True True False
```
:::spoiler Gợi ý và lời giải
Chuẩn hóa rồi sắp xếp các ký tự; hai chuỗi là anagram khi hai list đã sắp xếp bằng nhau.

```python
def la_anagram(a, b):
    chuan = lambda s: sorted(s.replace(' ', '').lower())
    return chuan(a) == chuan(b)
```
:::

## Khá

**Bài 3. Nén chuỗi**

Viết hàm `nen(s)` nén các ký tự giống nhau liên tiếp theo dạng `ký tự + số lần`: `"aaabcc"` thành `"a3b1c2"`. Chuỗi rỗng trả về chuỗi rỗng.

```python
print(nen('aaabcc'), nen('a'), repr(nen('')))
```
Kết quả mong đợi:
```text
a3b1c2 a1 ''
```
:::spoiler Gợi ý và lời giải
Với mỗi vị trí `i`, tìm `j` là điểm kết thúc của dãy ký tự giống nhau rồi nhảy `i = j`. Đây là ý tưởng của run-length encoding.

```python
def nen(s):
    kq = ''
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        kq += s[i] + str(j - i)
        i = j
    return kq
```
:::

## Khó

**Bài 4. Học sinh điểm trung bình cao nhất**

Cho nội dung CSV (chuỗi) có dòng đầu là tiêu đề `ten,toan,van,anh`. Viết hàm `top_hoc_sinh(text)` trả về tên học sinh có điểm trung bình ba môn cao nhất (nếu hòa, lấy người đứng trước). Dùng module `csv`.

```python
data = 'ten,toan,van,anh\nAn,8,7,9\nBình,6,5,7\nChi,9,9,8\nDũng,9,9,8'
print(top_hoc_sinh(data))
```
Kết quả mong đợi:
```text
Chi
```
:::spoiler Gợi ý và lời giải
`csv.DictReader` trả về mỗi dòng là một dict nhưng **giá trị là chuỗi**, phải `float(...)` trước khi tính. Dùng `>` (không phải `>=`) để giữ người đứng trước khi hòa. Khi đọc file thật, mở bằng `open(..., encoding='utf-8', newline='')`.

```python
import csv, io

def top_hoc_sinh(text):
    tot, ten_tot = -1, None
    for r in csv.DictReader(io.StringIO(text)):
        tb = (float(r['toan']) + float(r['van']) + float(r['anh'])) / 3
        if tb > tot:
            tot, ten_tot = tb, r['ten']
    return ten_tot
```
:::

## Nâng cao

**Bài 5. Cặp từ (bigram) phổ biến nhất**

Viết hàm `bigram_pho_bien(text)`: tách văn bản thành từ (chữ thường, chỉ giữ chữ và số), đếm các cặp từ liền kề, trả về cặp xuất hiện nhiều nhất dưới dạng chuỗi `"tu1 tu2"`. Nếu hòa, chọn cặp nhỏ nhất theo thứ tự từ điển.

```python
print(bigram_pho_bien('Hoc may la hoc. Hoc may va hoc sau, hoc sau la hay'))
```
Kết quả mong đợi:
```text
hoc may
```
:::spoiler Gợi ý và lời giải
Dãy cặp liền kề là `zip(tu, tu[1:])`. Sắp xếp theo khóa `(-số_lần, cặp)` để xử lý luôn quy tắc hòa. Bước này là nền tảng của mô hình n-gram ở giai đoạn NLP.

```python
import re
from collections import Counter

def bigram_pho_bien(text):
    tu = re.findall(r'\w+', text.lower())
    dem = Counter(zip(tu, tu[1:]))
    a, b = sorted(dem, key=lambda p: (-dem[p], p))[0]
    return a + ' ' + b
```
:::


Làm thêm: đọc `02. Libraries for AI (2)/data/student-por.csv` (phân cách `;`) và tính điểm cuối kỳ trung bình theo trường; [notebook buổi 2](notebooks/hs/buoi02_du_lieu_chuoi_file.ipynb).

# Tham khảo
- [Automate the Boring Stuff](https://automatetheboringstuff.com): chương về chuỗi và file.
- [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/): chương về tokenization (để đọc tiếp ở giai đoạn 1).
