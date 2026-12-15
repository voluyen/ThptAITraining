---
title: list, tuple, dict, set và list comprehension
author: Võ Luyện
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
Bài tập xếp theo mức độ từ dễ đến nâng cao. Hãy tự làm trước khi mở lời giải.

## Dễ

**Bài 1. Điểm cao thứ hai**

Cho list điểm, viết hàm `cao_thu_hai(ds)` trả về giá trị lớn thứ hai **khác giá trị lớn nhất** (list có ít nhất 2 giá trị khác nhau).

```python
print(cao_thu_hai([7, 9, 9, 5]), cao_thu_hai([3, 1]))
```
Kết quả mong đợi:
```text
7 1
```
:::spoiler Gợi ý và lời giải
`set` loại trùng, `sorted` xếp tăng dần, `[-2]` lấy phần tử áp chót.

```python
def cao_thu_hai(ds):
    return sorted(set(ds))[-2]
```
:::

## Trung bình

**Bài 2. Gom từ theo độ dài**

Viết hàm `gom_theo_do_dai(tu)` trả về dict `{độ dài: [các từ]}`, các từ giữ nguyên thứ tự xuất hiện.

```python
print(gom_theo_do_dai(['ai', 'ml', 'cnn', 'rnn', 'dl']))
```
Kết quả mong đợi:
```text
{2: ['ai', 'ml', 'dl'], 3: ['cnn', 'rnn']}
```
:::spoiler Gợi ý và lời giải
`d.setdefault(k, [])` trả về list của khóa `k`, tạo mới nếu chưa có. Cũng có thể dùng `collections.defaultdict(list)`.

```python
def gom_theo_do_dai(tu):
    kq = {}
    for t in tu:
        kq.setdefault(len(t), []).append(t)
    return kq
```
:::

## Khá

**Bài 3. Hai số có tổng bằng t**

Cho list `ds` và số `t`. Viết hàm `hai_so(ds, t)` trả về cặp chỉ số `(i, j)` với `i < j` và `ds[i] + ds[j] == t`; nếu không có trả về `None`. Yêu cầu duyệt list **một lần** (dùng dict).

```python
print(hai_so([2, 7, 11, 15], 9), hai_so([3, 2, 4], 6), hai_so([1, 2], 10))
```
Kết quả mong đợi:
```text
(0, 1) (1, 2) None
```
:::spoiler Gợi ý và lời giải
Với mỗi `x`, cần tìm xem `t - x` đã xuất hiện trước đó chưa. Tra dict mất O(1) nên cả bài O(n), thay vì hai vòng lặp lồng nhau O(n²).

```python
def hai_so(ds, t):
    da_thay = {}
    for j, x in enumerate(ds):
        if t - x in da_thay:
            return (da_thay[t - x], j)
        da_thay[x] = j
    return None
```
:::

## Khó

**Bài 4. Dấu ngoặc hợp lệ**

Viết hàm `ngoac_hop_le(s)` kiểm tra chuỗi chỉ gồm `()[]{}` có đóng mở đúng thứ tự không.

```python
print(ngoac_hop_le('([]{})'), ngoac_hop_le('([)]'), ngoac_hop_le('(('), ngoac_hop_le(''))
```
Kết quả mong đợi:
```text
True False False True
```
:::spoiler Gợi ý và lời giải
Dùng list như **ngăn xếp (stack)**: gặp ngoặc mở thì `append`, gặp ngoặc đóng thì `pop` và so với ngoặc mở tương ứng. Cuối cùng ngăn xếp phải rỗng.

```python
def ngoac_hop_le(s):
    cap = {')': '(', ']': '[', '}': '{'}
    ngan_xep = []
    for c in s:
        if c in '([{':
            ngan_xep.append(c)
        else:
            if not ngan_xep or ngan_xep.pop() != cap[c]:
                return False
    return not ngan_xep
```
:::

## Nâng cao

**Bài 5. Gộp các đoạn chồng nhau**

Cho list các đoạn `(a, b)` với `a <= b`. Viết hàm `gop_doan(ds)` gộp các đoạn chồng nhau hoặc chạm nhau, trả về list đã sắp theo đầu đoạn.

```python
print(gop_doan([(8, 10), (1, 3), (2, 6), (9, 12)]))
print(gop_doan([(1, 4), (4, 5)]))
print(gop_doan([]))
```
Kết quả mong đợi:
```text
[(1, 6), (8, 12)]
[(1, 5)]
[]
```
:::spoiler Gợi ý và lời giải
Sắp xếp theo đầu đoạn, rồi duyệt: nếu đầu đoạn hiện tại không vượt quá cuối của đoạn gộp cuối cùng thì kéo dài đoạn đó, nếu không thì mở đoạn mới. Lưu ý dùng `max` khi một đoạn nằm lọt trong đoạn khác.

```python
def gop_doan(ds):
    kq = []
    for a, b in sorted(ds):
        if kq and a <= kq[-1][1]:
            kq[-1] = (kq[-1][0], max(kq[-1][1], b))
        else:
            kq.append((a, b))
    return kq
```
:::


Làm thêm: [notebook buổi 2](notebooks/hs/buoi02_du_lieu_chuoi_file.ipynb).

# Tham khảo
- [Python for Everybody](https://www.py4e.com): chương Lists, Dictionaries, Tuples.
- [Kaggle Learn: Python](https://www.kaggle.com/learn): Lists, Dictionaries.
