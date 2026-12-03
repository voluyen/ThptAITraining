---
title: Python nền tảng: biến, điều kiện và vòng lặp
author: Nhóm biên soạn lớp AI
reviewer: Chưa có
level: Beginner
topics: Python cơ bản
tags: python, cơ bản
iaio: Không có đơn vị riêng
ioai: Programming Fundamentals - Python Basics (Practice)
---
# Giới thiệu
**Python** là ngôn ngữ chính của cả IOAI lẫn IAIO: hầu hết thư viện AI (NumPy, Pandas, scikit-learn, PyTorch) đều viết cho Python. Bài viết này giúp bạn viết được những chương trình 10–30 dòng với **biến, điều kiện và vòng lặp**. Phần **hàm** nằm ở bài [Hàm và cách đọc lỗi](#/gd0/ham-va-doc-loi).

> **Mẹo:** Đừng chỉ đọc. Mở [Google Colab](https://colab.research.google.com) hoặc Jupyter, gõ lại từng ví dụ và **đoán kết quả trước khi chạy**. Đoán sai chính là lúc bạn học được nhiều nhất.

# Beginner
## Chạy chương trình đầu tiên
Trong một ô code của Colab hoặc Jupyter, gõ rồi nhấn `Shift + Enter`:

```python
print("Xin chào, AI!")
```

`print` in giá trị ra màn hình. Dòng bắt đầu bằng `#` là **chú thích**, Python bỏ qua.

## Biến và kiểu dữ liệu
**Biến** là cái nhãn dán vào một giá trị. Lệnh `=` gán giá trị cho nhãn (không phải so sánh bằng).

```python
tuoi = 16
chieu_cao = 1.65
ten = "An"
dang_hoc = True
print(tuoi, chieu_cao, ten, dang_hoc)
print(type(tuoi), type(chieu_cao), type(ten), type(dang_hoc))
```

| Kiểu | Tên Python | Ví dụ |
|---|---|---|
| Số nguyên | `int` | `16`, `-3` |
| Số thực | `float` | `1.65`, `3.0` |
| Chuỗi | `str` | `"An"`, `'AI'` |
| Logic | `bool` | `True`, `False` |

**Ép kiểu** bằng `int()`, `float()`, `str()`:

```python
print(int("3") + 2)     # 5
print(str(3) + "2")     # "32"
print(int(3.9))         # 3 (cắt phần thập phân, không làm tròn)
```

## Toán tử
```python
a, b = 7, 2
print(a + b, a - b, a * b)
print(a / b)     # 3.5  chia thường luôn ra số thực
print(a // b)    # 3    chia lấy phần nguyên
print(a % b)     # 1    phần dư
print(a ** b)    # 49   lũy thừa
```

**Toán tử so sánh** cho kết quả `True`/`False`: `==`, `!=`, `<`, `<=`, `>`, `>=`. **Toán tử logic**: `and`, `or`, `not`.

> **Lưu ý:** `=` là gán, `==` là so sánh. Nhầm hai dấu này là lỗi người mới gặp nhiều nhất.

## Xuất dữ liệu với f-string
Đặt chữ `f` trước chuỗi, đưa biểu thức vào `{}`:

```python
ten, diem = "An", 8.256
print(f"{ten} được {diem:.1f} điểm")   # :.1f làm tròn 1 chữ số thập phân
print(f"Số thứ tự: {7:03d}")             # 007
```

Nhập dữ liệu từ bàn phím dùng `input()`; kết quả luôn là **chuỗi**, nên cần ép kiểu: `n = int(input("Nhập n: "))`.

## Điều kiện if / elif / else
**Thụt lề** (4 dấu cách) cho Python biết dòng nào thuộc khối nào.

```python
diem = 7.2
if diem >= 8:
    xep_loai = "Giỏi"
elif diem >= 6.5:
    xep_loai = "Khá"
elif diem >= 5:
    xep_loai = "Trung bình"
else:
    xep_loai = "Yếu"
print(xep_loai)    # Khá
```

Python kiểm tra từ trên xuống và dừng ở **nhánh đúng đầu tiên**, nên thứ tự các điều kiện rất quan trọng.

## Vòng lặp for
`for` lặp qua từng phần tử. `range(n)` cho các số `0, 1, ..., n-1`.

```python
for i in range(5):
    print(i, end=" ")      # 0 1 2 3 4
print()

tong = 0
for i in range(1, 101):    # range(a, b) lấy a..b-1
    tong += i
print(tong)                # 5050
```

## Vòng lặp while
Lặp **khi điều kiện còn đúng**. Phải có việc làm cho điều kiện cuối cùng sai, nếu không chương trình chạy mãi.

```python
n = 1234
tong_chu_so = 0
while n > 0:
    tong_chu_so += n % 10   # lấy chữ số cuối
    n //= 10                # bỏ chữ số cuối
print(tong_chu_so)          # 10
```

`break` thoát vòng lặp ngay, `continue` bỏ qua phần còn lại của lượt hiện tại.

```python
for i in range(1, 20):
    if i % 3 == 0:
        continue
    if i > 10:
        break
    print(i, end=" ")      # 1 2 4 5 7 8 10
print()
```

# Intermediate
## Bắt lỗi với try / except
Khi gặp lỗi, Python dừng chương trình. Nếu lỗi có thể xảy ra (ví dụ người dùng gõ chữ thay vì số), hãy bắt nó:

```python
def doc_so(text):
    try:
        return int(text)
    except ValueError:
        return None

print(doc_so("42"), doc_so("abc"))   # 42 None
```

Chỉ bắt đúng loại lỗi bạn dự đoán (`ValueError`). Bắt mọi lỗi bằng `except:` sẽ giấu cả những lỗi bạn chưa biết.

## Ví dụ tổng hợp: kiểm tra số nguyên tố
Số nguyên tố là số $n \ge 2$ chỉ chia hết cho $1$ và chính nó. Ta chỉ cần thử các ước từ $2$ đến $\sqrt{n}$, vì nếu $n = a \times b$ thì một trong hai thừa số không vượt quá $\sqrt{n}$.

```python
n = 97
la_nguyen_to = n >= 2
i = 2
while i * i <= n:
    if n % i == 0:
        la_nguyen_to = False
        break
    i += 1
print(n, "là số nguyên tố" if la_nguyen_to else "không là số nguyên tố")
```

:::spoiler Vì sao chỉ cần thử đến căn n?
Giả sử $n = a \times b$ với $a \le b$. Khi đó $a^2 \le a \times b = n$ nên $a \le \sqrt{n}$. Vậy nếu $n$ có ước nào khác $1$ và $n$, nhất định có một ước không vượt quá $\sqrt{n}$. Thử đến $\sqrt{n}$ là đủ, giúp giảm số bước từ $n$ xuống khoảng $\sqrt{n}$.
:::

## Lỗi thường gặp
- Quên dấu `:` sau `if`, `for`, `while`, `def`.
- Thụt lề lộn xộn (`IndentationError`).
- Dùng `=` thay cho `==` trong điều kiện.
- Vòng `while` không bao giờ dừng (quên cập nhật biến điều kiện).
- `input()` trả chuỗi nên `"3" + "4"` ra `"34"`, không phải `7`.

# Bài tập áp dụng
- [Notebook buổi 1 (bản học sinh)](notebooks/hs/buoi01_python_nen_va_ham.ipynb): BMI, đổi độ C sang F, xếp loại, số nguyên tố, Collatz.
- Bài có sẵn: [python_basic_huong_dan_thuc_hanh.ipynb](notebooks/python_basic_huong_dan_thuc_hanh.ipynb) (kiểm tra số nguyên tố, đoán số, tổng chữ số, tiền điện bậc thang…).
- [Kaggle Learn: Python](https://www.kaggle.com/learn): các bài đầu về cú pháp, điều kiện, vòng lặp.

# Tham khảo
- [Python for Everybody](https://www.py4e.com): chương 1–5.
- [Automate the Boring Stuff](https://automatetheboringstuff.com): chương 1–2.
- Slide trong repo: `00.Python_basics/week1.tex`.
