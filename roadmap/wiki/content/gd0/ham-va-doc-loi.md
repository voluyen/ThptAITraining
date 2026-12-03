---
title: Hàm và cách đọc lỗi trong Python
author: Nhóm biên soạn lớp AI
reviewer: Chưa có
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
- [Notebook buổi 1 (bản học sinh)](notebooks/hs/buoi01_python_nen_va_ham.ipynb): hàm, săn lỗi, phạm vi biến, Collatz, ƯCLN.
- Tự luyện: viết hàm `dem_chu_so(n)`, `la_so_hoan_hao(n)`, `dao_nguoc(n)`; mỗi hàm kèm ít nhất 3 `assert`.

# Tham khảo
- [Python for Everybody](https://www.py4e.com): chương về hàm.
- [Kaggle Learn: Python](https://www.kaggle.com/learn): bài Functions.
