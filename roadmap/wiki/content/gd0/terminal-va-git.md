---
title: Terminal, Linux cơ bản và Git
author: Võ Luyện
level: Beginner
topics: Linux; Git; SSH; Jupyter
tags: linux, terminal, git, ssh
iaio: Không có đơn vị riêng
ioai: Technical Fundamentals - Linux terminal, Jupyter, Git, SSH (Practice)
---
# Giới thiệu
Khi thi, và khi làm việc với AI thật, bạn thường phải dùng **máy chủ Linux có GPU** qua dòng lệnh, và lưu lại lịch sử làm bài bằng **Git**. Syllabus IOAI liệt kê rõ các lệnh `ls / cd / rm / mkdir / chmod / sudo / nvidia-smi / htop / ps / grep` và các lệnh Git `add / commit / push / reset / diff / status / restore`. Bài này giúp bạn làm quen với đúng những lệnh đó.

> **Mẹo:** trong Colab hoặc Jupyter, đặt dấu `!` đầu dòng để chạy lệnh terminal (`!ls`), và `%cd thư_mục` để đổi thư mục làm việc. Cách này an toàn để tập, vì Colab là máy ảo dùng một lần.

# Beginner
## Terminal là gì?
**Terminal** (dòng lệnh) là cách điều khiển máy tính bằng cách gõ lệnh thay vì bấm chuột. **Shell** là chương trình đọc và chạy các lệnh đó (thường là `bash`).

Mỗi lệnh có dạng: `lệnh  [tùy_chọn]  [đối_số]`, ví dụ `ls -la thu_muc`.

## Đường dẫn
- **Đường dẫn tuyệt đối** bắt đầu từ gốc: `/home/an/bai_tap`.
- **Đường dẫn tương đối** tính từ nơi đang đứng: `bai_tap/du_lieu`.
- `.` là thư mục hiện tại, `..` là thư mục cha, `~` là thư mục cá nhân.

## Các lệnh cần thuộc
| Lệnh | Việc làm | Ví dụ |
|---|---|---|
| `pwd` | Cho biết đang đứng ở đâu | `pwd` |
| `ls` | Liệt kê file | `ls -la` (kèm file ẩn và chi tiết) |
| `cd` | Đổi thư mục | `cd bai_tap`, `cd ..` |
| `mkdir` | Tạo thư mục | `mkdir -p a/b/c` |
| `rm` | **Xóa** (không có thùng rác!) | `rm file.txt`, `rm -r thu_muc` |
| `cp`, `mv` | Sao chép, di chuyển/đổi tên | `cp a.txt b.txt` |
| `cat`, `head`, `tail` | Xem nội dung file | `head -n 5 a.csv` |
| `grep` | Tìm chữ trong file | `grep "AI" ghi_chu.txt` |
| `wc -l` | Đếm số dòng | `wc -l a.csv` |
| `chmod` | Đổi quyền | `chmod +x chay.sh` |
| `sudo` | Chạy với quyền quản trị | `sudo apt install ...` |
| `ps`, `htop` | Xem tiến trình, CPU, RAM | `htop` (thoát bằng `q`) |
| `nvidia-smi` | Xem GPU, bộ nhớ GPU | `nvidia-smi` |

> **Cảnh báo:** `rm -r` xóa vĩnh viễn, không hỏi lại. Gõ `ls` kiểm tra trước, đặc biệt không bao giờ gõ `rm -r /` hoặc `rm -r *` khi chưa chắc mình đang ở đâu.

## Ghi ra file và nối lệnh
```bash
echo "học AI" > a.txt          # ghi đè vào a.txt
echo "học Python" >> a.txt     # ghi thêm vào cuối
cat a.txt
grep "AI" a.txt                # in các dòng chứa AI
cat a.txt | wc -l              # dấu | đưa kết quả lệnh trước sang lệnh sau
```

## Làm việc trên máy chủ từ xa với SSH
**SSH** cho phép gõ lệnh trên một máy khác qua mạng:

```bash
ssh ten_nguoi_dung@dia_chi_may_chu
```

Lần đầu bạn sẽ được hỏi tin cậy máy chủ; sau đó nhập mật khẩu hoặc dùng **khóa SSH**. Khi đã vào, bạn dùng đúng các lệnh ở bảng trên. Trước khi huấn luyện mô hình lớn, hãy gõ `nvidia-smi` xem GPU có đang bận không.

# Git
## Git giải quyết vấn đề gì?
Bạn đã bao giờ có `bai_tap_final.py`, `bai_tap_final_that.py`, `bai_tap_final_that_2.py`? **Git** thay việc đó: mỗi lần **commit** là một "ảnh chụp" của cả thư mục, quay lại được bất cứ lúc nào.

## Quy trình cơ bản
```bash
git init                           # biến thư mục thành kho Git (làm một lần)
git config user.name  "Ten Ban"    # khai báo tên (làm một lần)
git config user.email "ban@example.com"

echo "# Bai tap" > README.md
git status                         # xem file nào mới, file nào đã sửa
git add README.md                  # đưa file vào "vùng chờ"
git commit -m "Tao README"         # lưu ảnh chụp kèm lời nhắn
git log --oneline                  # xem lịch sử
```

Ba vùng cần nhớ: **thư mục làm việc** (file bạn sửa) → `git add` → **vùng chờ** → `git commit` → **lịch sử**.

## Xem và hoàn tác thay đổi
```bash
echo "Dòng mới" >> README.md
git diff                           # xem thay đổi CHƯA add
git restore README.md              # bỏ thay đổi, quay về bản đã commit gần nhất
```

| Lệnh | Việc làm |
|---|---|
| `git status` | Trạng thái hiện tại |
| `git diff` | So sánh thay đổi chưa lưu |
| `git add <file>` | Chọn file đưa vào lần commit tới |
| `git commit -m "..."` | Lưu lại |
| `git restore <file>` | Bỏ thay đổi chưa lưu của file |
| `git reset` | Bỏ file khỏi vùng chờ (xem thêm mục Intermediate) |
| `git log --oneline` | Lịch sử ngắn gọn |
| `git push` | Đẩy lên GitHub |

> **Mẹo:** lời nhắn commit nên nói **việc đã làm**: "Sửa lỗi chia cho 0", không phải "sửa".

# Intermediate
## Đưa code lên GitHub
1. Tạo kho mới trên GitHub (không tick tạo README).
2. Trong máy: `git remote add origin <địa_chỉ_kho>`.
3. `git push -u origin main` (lần đầu), sau đó chỉ cần `git push`.

## Bỏ qua file không cần theo dõi
Tạo file `.gitignore` liệt kê những thứ không nên đưa vào Git: dữ liệu lớn, file tạm, mật khẩu.

```text
__pycache__/
.ipynb_checkpoints/
*.pt
data/
.env
```

> **Cảnh báo:** **không bao giờ** commit mật khẩu, khóa API hay khóa SSH riêng. Một khi đã lên GitHub, coi như đã lộ, kể cả khi xóa sau đó.

## `git reset` khác `git restore` thế nào?
- `git restore <file>`: bỏ thay đổi **trong file** (mất nội dung bạn vừa sửa).
- `git reset <file>`: chỉ **rút file ra khỏi vùng chờ**, nội dung file giữ nguyên.
- `git reset --hard <commit>`: quay cả thư mục về commit đó và **mất mọi thay đổi chưa commit**. Dùng thận trọng.

# Bài tập áp dụng
Bài tập xếp theo mức độ từ dễ đến nâng cao. Hãy tự làm trước khi mở lời giải.

## Dễ

**Bài 1. Tạo và vào thư mục**

Viết **một dòng lệnh** tạo thư mục `bai_tap`, đi vào trong đó và in ra đường dẫn hiện tại.

:::spoiler Đáp án tham khảo
```bash
mkdir bai_tap && cd bai_tap && pwd
```
`&&` chỉ chạy lệnh sau nếu lệnh trước thành công.
:::

**Bài 2. Đọc nhanh file log**

File `train.log` rất dài. Viết lệnh xem **5 dòng cuối** và lệnh đếm **số dòng chứa chữ `ERROR`**.

:::spoiler Đáp án tham khảo
```bash
tail -n 5 train.log
grep -c ERROR train.log
```
`tail` xem cuối file, `grep -c` đếm số dòng khớp (không phải số lần khớp).
:::

## Trung bình

**Bài 3. Đếm file Python**

Viết lệnh đếm có bao nhiêu file `.py` trong thư mục hiện tại và mọi thư mục con.

:::spoiler Đáp án tham khảo
```bash
find . -name "*.py" | wc -l
```
`find` liệt kê file, `|` chuyển kết quả sang `wc -l` để đếm dòng. Đặt `"*.py"` trong ngoặc kép để shell không tự mở rộng dấu `*`.
:::

## Khá

**Bài 4. Lỡ tay `git add`**

Bạn sửa `a.py` rồi lỡ chạy `git add a.py`. (a) Bỏ file khỏi vùng staging nhưng **giữ nguyên thay đổi**. (b) Sau đó bỏ hẳn thay đổi, đưa `a.py` về bản commit gần nhất. Nêu lệnh và nói bước nào không thể hoàn tác.

:::spoiler Đáp án tham khảo
```bash
git restore --staged a.py   # (a) giữ thay đổi, chỉ bỏ khỏi staging
git restore a.py            # (b) bỏ hẳn thay đổi
```
Bước **(b) không thể hoàn tác** vì thay đổi chưa từng được commit nên Git không còn bản nào để khôi phục. Hãy chạy `git diff` để xem lại trước khi bỏ.
:::

## Nâng cao

**Bài 5. Từ xuất hiện nhiều nhất**

File `words.txt` mỗi dòng có một từ. Viết **một dòng lệnh** in 3 từ xuất hiện nhiều nhất kèm số lần.

:::spoiler Đáp án tham khảo
```bash
sort words.txt | uniq -c | sort -nr | head -3
```
`uniq` chỉ gộp các dòng **liền nhau**, nên phải `sort` trước; `sort -nr` xếp theo số lần giảm dần. Đây chính là bài đếm tần suất (`Counter`) trong Python, làm bằng pipeline.
:::


Làm thêm: tạo repo riêng cho bài tập, commit tối thiểu 3 lần với lời nhắn có nghĩa và đẩy lên GitHub; [notebook buổi 3](notebooks/hs/buoi03_cong_cu_va_tong_quan_ai.ipynb).

# Tham khảo
- [The Missing Semester (MIT)](https://missing.csail.mit.edu/): bài Shell và Version Control.
- [Pro Git](https://git-scm.com/book): sách tra cứu Git.
