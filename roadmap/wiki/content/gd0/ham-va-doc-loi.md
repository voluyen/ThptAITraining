---
title: Hàm và cách đọc lỗi trong Python
author: Võ Luyện
level: Beginner
topics: Python cơ bản
tags: python, hàm, debug
iaio: Không có đơn vị riêng
ioai: Programming Fundamentals - Python Basics (Practice)
---
# Giới thiệu
**Hàm** gom một đoạn code có tên để dùng lại nhiều lần. Mọi thư viện AI bạn sẽ gặp (NumPy, scikit-learn, PyTorch) đều là tập hợp các hàm và lớp. Bài này cũng dạy kỹ năng quan trọng không kém: **đọc thông báo lỗi** để tự sửa code.

Bạn nên đọc xong [Python nền tảng](#/gd0/python-nen-tang) trước.

# Beginner
## Định nghĩa và gọi hàm
```python
def binh_phuong(x):
    return x * x

print(binh_phuong(5))       # 25
print(binh_phuong(2) + 1)   # 5
```

- `def` bắt đầu định nghĩa, `x` là **tham số**, `return` trả kết quả về cho nơi gọi.
- **`return` khác `print`:** `print` chỉ hiện chữ lên màn hình, còn `return` đưa giá trị ra để tiếp tục tính toán.

```python
def sai(x):
    print(x * x)        # chỉ in, không trả gì

kq = sai(5)
print(kq)               # None  (hàm không có return trả về None)
```

## Nhiều tham số và giá trị mặc định
```python
def tinh_tien(don_gia, so_luong, giam_gia=0.0):
    return don_gia * so_luong * (1 - giam_gia)

print(tinh_tien(10, 3))                    # 30.0
print(tinh_tien(10, 3, 0.1))               # 27.0
print(tinh_tien(10, 3, giam_gia=0.5))      # 15.0  (gọi theo tên)
```

Tham số có giá trị mặc định phải đứng **sau** các tham số không có.

## Trả về nhiều giá trị
```python
def min_max(ds):
    return min(ds), max(ds)      # trả về một tuple

nho, lon = min_max([4, 1, 7])
print(nho, lon)                  # 1 7
```

## Phạm vi biến
Biến tạo **bên trong hàm** chỉ tồn tại trong hàm đó.

```python
def f():
    bien_cuc_bo = 1
    return bien_cuc_bo

f()
# print(bien_cuc_bo)   # NameError: name 'bien_cuc_bo' is not defined
```

> **Cảnh báo:** nếu trong hàm bạn *gán* cho một tên (ví dụ `dem = dem + 1`), Python coi `dem` là biến cục bộ và báo `UnboundLocalError`. Cách tốt: truyền giá trị vào bằng tham số và `return` kết quả ra.

```python
def tang(dem):
    return dem + 1

print(tang(5))   # 6
```

## Kiểm tra nhanh với assert
`assert điều_kiện` không làm gì nếu đúng, báo lỗi `AssertionError` nếu sai. Hãy viết vài `assert` ngay sau khi viết hàm:

```python
def la_chan(n):
    return n % 2 == 0

assert la_chan(4)
assert not la_chan(7)
assert la_chan(0)
print("Đạt")
```

# Đọc thông báo lỗi
Khi lỗi xảy ra, Python in **traceback**. **Đọc từ dưới lên:** dòng cuối cho biết *loại lỗi* và *lý do*; các dòng phía trên chỉ ra *nơi* xảy ra.

```python-error
def chia(a, b):
    return a / b

print(chia(1, 0))
```

Kết quả (rút gọn):

```text
Traceback (most recent call last):
  File "<cell>", line 4, in <module>
    print(chia(1, 0))
  File "<cell>", line 2, in chia
    return a / b
ZeroDivisionError: division by zero
```

Đọc từ dưới lên: `ZeroDivisionError` (loại lỗi) → xảy ra ở dòng `return a / b` bên trong hàm `chia` → được gọi từ dòng `print(chia(1, 0))`.

| Lỗi | Nghĩa thường gặp |
|---|---|
| `SyntaxError` | Sai cú pháp: thiếu `:`, thiếu ngoặc, sai thụt lề |
| `NameError` | Dùng tên chưa được tạo (gõ sai tên biến, quên chạy ô trước) |
| `TypeError` | Phép toán sai kiểu, ví dụ `"a" + 1` |
| `ValueError` | Đúng kiểu nhưng giá trị không hợp lệ, ví dụ `int("abc")` |
| `IndexError` | Chỉ số vượt phạm vi list |
| `KeyError` | Khóa không có trong dict |
| `ZeroDivisionError` | Chia cho 0 |

## Quy trình sửa lỗi
1. Đọc dòng cuối của traceback, hiểu **loại lỗi**.
2. Tìm dòng xảy ra lỗi (dòng của **code bạn viết**, không phải của thư viện).
3. In giá trị các biến liên quan bằng `print` để xem có đúng như bạn nghĩ không.
4. Thu nhỏ vấn đề: chạy riêng từng phần nhỏ của code.
5. Sửa **một chỗ** rồi chạy lại, đừng sửa nhiều chỗ cùng lúc.

# Intermediate
## Đệ quy
Hàm có thể tự gọi chính nó. Cần có **trường hợp cơ sở** để dừng.

```python
def giai_thua(n):
    if n == 0:          # trường hợp cơ sở
        return 1
    return n * giai_thua(n - 1)

print(giai_thua(5))     # 120
```

Đệ quy nhìn đẹp nhưng chậm và tốn bộ nhớ khi $n$ lớn; thường có thể viết lại bằng vòng lặp.

## Hàm lambda và key
`lambda` là hàm một dòng, hay dùng làm khóa sắp xếp:

```python
hs = [("An", 8), ("Bình", 9), ("Chi", 8)]
print(sorted(hs, key=lambda p: (-p[1], p[0])))   # điểm giảm dần, tên A→Z
```

## Thuật toán Euclid: một ví dụ hàm đẹp
Ước chung lớn nhất thỏa $\gcd(a, b) = \gcd(b,\ a \bmod b)$ và $\gcd(a, 0) = a$.

```python
def ucln(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(ucln(12, 18))   # 6
```

# Bài tập áp dụng
Bài tập xếp theo mức độ từ dễ đến nâng cao. Hãy tự làm trước khi mở lời giải.

## Dễ

**Bài 1. Đọc thông báo lỗi**

Chương trình sau báo lỗi gì, và sửa thế nào?
```python
ds = [10, 20, 30]
print(ds[3])
```

:::spoiler Đáp án tham khảo
`IndexError: list index out of range`. List có 3 phần tử với chỉ số 0, 1, 2 nên `ds[3]` không tồn tại. Sửa: `ds[2]` hoặc `ds[-1]` để lấy phần tử cuối.
:::

**Bài 2. Đếm chữ số**

Viết hàm `dem_chu_so(n)` trả về số chữ số của số nguyên `n >= 0` (`0` có 1 chữ số).

```python
print(dem_chu_so(0), dem_chu_so(2024), dem_chu_so(10**9))
```
Kết quả mong đợi:
```text
1 4 10
```
:::spoiler Gợi ý và lời giải
Đổi sang chuỗi rồi lấy độ dài. Hãy thử viết thêm một phiên bản chỉ dùng `while` và `//`.

```python
def dem_chu_so(n):
    return len(str(n))
```
:::

## Trung bình

**Bài 3. Đảo ngược số**

Viết hàm `dao_nguoc(n)` trả về số nguyên đảo ngược các chữ số của `n`.

```python
print(dao_nguoc(1234), dao_nguoc(1200), dao_nguoc(7))
```
Kết quả mong đợi:
```text
4321 21 7
```
:::spoiler Gợi ý và lời giải
Mỗi vòng: nhân kết quả với 10 rồi cộng chữ số cuối của `n`. Số `1200` cho `21` vì các số 0 đứng đầu bị mất.

```python
def dao_nguoc(n):
    kq = 0
    while n > 0:
        kq = kq * 10 + n % 10
        n //= 10
    return kq
```
:::

## Khá

**Bài 4. BCNN của một list**

Viết hàm `ucln(a, b)` bằng thuật toán Euclid, rồi `bcnn_list(ds)` trả về bội chung nhỏ nhất của cả list (dùng `bcnn(a, b) = a * b // ucln(a, b)`).

```python
print(bcnn_list([4, 6]), bcnn_list([2, 3, 4, 5]), bcnn_list([7]))
```
Kết quả mong đợi:
```text
12 60 7
```
:::spoiler Gợi ý và lời giải
Gộp dần: BCNN của cả list bằng BCNN(BCNN(a, b), c)... Bắt đầu từ `kq = 1`.

```python
def ucln(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def bcnn_list(ds):
    kq = 1
    for x in ds:
        kq = kq * x // ucln(kq, x)
    return kq
```
:::

## Khó

**Bài 5. Tổ hợp bằng đệ quy có nhớ**

Viết hàm `to_hop(n, k)` tính C(n, k) bằng công thức C(n, k) = C(n-1, k-1) + C(n-1, k), với C(n, 0) = C(n, n) = 1. Dùng một dict để **nhớ** kết quả đã tính, vì nếu không `to_hop(30, 15)` sẽ chạy rất lâu.

```python
print(to_hop(5, 2), to_hop(30, 15))
```
Kết quả mong đợi:
```text
10 155117520
```
:::spoiler Gợi ý và lời giải
Truyền `nho` qua các lần gọi đệ quy. Chú ý: đặt mặc định `nho=None` rồi tạo dict mới trong hàm, **không** viết `nho={}` ở tham số vì dính bẫy giá trị mặc định có thể thay đổi.

```python
def to_hop(n, k, nho=None):
    if nho is None:
        nho = {}
    if k == 0 or k == n:
        return 1
    if (n, k) not in nho:
        nho[(n, k)] = to_hop(n - 1, k - 1, nho) + to_hop(n - 1, k, nho)
    return nho[(n, k)]
```
:::

## Nâng cao

**Bài 6. Đổi cơ số**

Viết hàm `doi_co_so(n, b)` đổi số nguyên `n >= 0` sang cơ số `b` (2 đến 16), trả về chuỗi dùng chữ `0-9A-F`. Không dùng `bin`, `hex`, `format`.

```python
print(doi_co_so(255, 16), doi_co_so(10, 2), doi_co_so(0, 8), doi_co_so(100, 7))
```
Kết quả mong đợi:
```text
FF 1010 0 202
```
:::spoiler Gợi ý và lời giải
Chia liên tiếp cho `b`, phần dư chính là chữ số từ phải sang trái. Nhớ xét riêng `n = 0`. Hãy tự kiểm tra bằng `int(chuoi, b)`.

```python
def doi_co_so(n, b):
    ch = '0123456789ABCDEF'
    if n == 0:
        return '0'
    s = ''
    while n > 0:
        s = ch[n % b] + s
        n //= b
    return s
```
:::


Làm thêm: [notebook buổi 1](notebooks/hs/buoi01_python_nen_va_ham.ipynb) (săn lỗi, phạm vi biến).

# Tham khảo
- [Python for Everybody](https://www.py4e.com): chương về hàm.
- [Kaggle Learn: Python](https://www.kaggle.com/learn): bài Functions.
