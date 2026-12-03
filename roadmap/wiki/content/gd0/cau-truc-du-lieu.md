---
title: list, tuple, dict, set và list comprehension
author: Nhóm biên soạn lớp AI
reviewer: Chưa có
level: Beginner
topics: Python cơ bản
tags: python, cấu trúc dữ liệu
iaio: Không có đơn vị riêng
ioai: Programming Fundamentals - Python Basics, NumPy and Pandas (Practice)
---
# Giới thiệu
Dữ liệu AI luôn là **tập hợp nhiều giá trị**: điểm của cả lớp, các từ trong câu, các điểm ảnh. Python có 4 cấu trúc dựng sẵn để chứa chúng. Hiểu rõ chúng giúp học NumPy và Pandas dễ hơn nhiều.

# Beginner
## list
**list** là dãy có thứ tự, **sửa được**, chỉ số bắt đầu từ `0`.

```python
ds = [3, 1, 4, 1, 5]
print(ds[0], ds[-1])      # 3 5  (-1 là phần tử cuối)
print(ds[1:3])            # [1, 4]  cắt lát: từ chỉ số 1 đến 2
print(ds[::-1])           # [5, 1, 4, 1, 3]  đảo ngược
print(len(ds), sum(ds), max(ds))

ds.append(9)
ds.sort()
print(ds)                 # [1, 1, 3, 4, 5, 9]
```

### Tham chiếu và sao chép
`b = a` **không** tạo bản sao; hai tên cùng trỏ vào một list.

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)       # [1, 2, 3, 4]  a cũng đổi!

c = a[:]       # hoặc a.copy()
c.append(5)
print(a)       # [1, 2, 3, 4]  a không đổi
```

## tuple
Giống list nhưng **không sửa được**, hay dùng để trả về nhiều giá trị hoặc làm khóa của dict.

```python
toa_do = (3, 4)
x, y = toa_do          # tách giá trị
print(x, y)
```

## dict
**dict** lưu cặp **khóa → giá trị**, tra cứu rất nhanh.

```python
diem = {"An": 8.5, "Bình": 7.0}
diem["Chi"] = 9.0
print(diem["An"])
print(diem.get("Dũng", 0))      # không có khóa thì trả 0, không báo lỗi
for ten, d in diem.items():
    print(ten, d)
```

Mẫu rất hay gặp: **đếm tần suất**.

```python
tu = ["ai", "học", "ai", "máy"]
dem = {}
for t in tu:
    dem[t] = dem.get(t, 0) + 1
print(dem)    # {'ai': 2, 'học': 1, 'máy': 1}
```

## set
**set** là tập hợp **không có phần tử trùng** và không có thứ tự; kiểm tra `x in s` rất nhanh.

```python
print(set([3, 1, 3, 2]))        # {1, 2, 3}
da_co = set()
da_co.add("a")
print("a" in da_co, "b" in da_co)
```

# Intermediate
## List comprehension
Cách viết gọn để **tạo list mới** từ list cũ:

```python
ds = [1, 2, 3, 4, 5, 6]
print([x * x for x in ds])                 # [1, 4, 9, 16, 25, 36]
print([x for x in ds if x % 2 == 0])       # lọc: [2, 4, 6]
print({x: x * x for x in range(4)})        # dict comprehension
```

## Chuẩn hóa min–max: một ví dụ nối sang ML
Học máy thường đưa dữ liệu về đoạn $[0, 1]$ bằng công thức
$$x' = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$$

```python
def min_max(ds):
    lo, hi = min(ds), max(ds)
    if hi == lo:
        return [0.0 for _ in ds]
    return [round((x - lo) / (hi - lo), 2) for x in ds]

print(min_max([2, 4, 3]))    # [0.0, 1.0, 0.5]
```

## sorted, zip, enumerate
```python
ten = ["An", "Bình", "Chi"]
diem = [8, 9, 7]
for i, (t, d) in enumerate(zip(ten, diem), start=1):
    print(i, t, d)

cap = dict(zip(ten, diem))
print(sorted(cap.items(), key=lambda p: -p[1]))   # điểm giảm dần
```

## Ma trận bằng list lồng nhau
```python
m = [[1, 2, 3],
     [4, 5, 6]]
print(m[1][2])                         # 6
chuyen_vi = [list(c) for c in zip(*m)]
print(chuyen_vi)                       # [[1, 4], [2, 5], [3, 6]]
```

NumPy sẽ làm các việc này nhanh hơn rất nhiều (xem giai đoạn 1).

## Chọn cấu trúc nào?
| Cần | Dùng |
|---|---|
| Dãy có thứ tự, sửa được | `list` |
| Dãy cố định, làm khóa | `tuple` |
| Tra cứu theo tên/khóa, đếm | `dict` |
| Bỏ trùng, kiểm tra có mặt | `set` |

# Bài tập áp dụng
- [Notebook buổi 2 (bản học sinh)](notebooks/hs/buoi02_du_lieu_chuoi_file.ipynb): đếm tần suất, loại trùng giữ thứ tự, điểm trung bình, top k, min–max.
- Tự luyện: cho list điểm, tìm điểm cao thứ hai; ghép hai list thành dict; gom các từ cùng độ dài.

# Tham khảo
- [Python for Everybody](https://www.py4e.com): chương Lists, Dictionaries, Tuples.
- [Kaggle Learn: Python](https://www.kaggle.com/learn): Lists, Dictionaries.
