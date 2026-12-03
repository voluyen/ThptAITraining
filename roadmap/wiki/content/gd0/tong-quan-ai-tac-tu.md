---
title: Tổng quan AI: tác tử, môi trường và PEAS
author: Nhóm biên soạn lớp AI
reviewer: Chưa có
level: Beginner
topics: Tổng quan AI; Định nghĩa tác tử; Hành vi thông minh; Phân loại môi trường; Bản chất tác tử
tags: ai, tác tử, peas, iaio
iaio: Introduction (#1-25)
ioai: Không có mục riêng
---
# Giới thiệu
Bài này tương ứng chương **Introduction** của syllabus IAIO (đơn vị #1–25): AI giải những loại bài toán nào, thế nào là hành vi thông minh, **tác tử (agent)**, các đặc điểm của **môi trường**, và vài ứng dụng cùng lịch sử của AI. Khái niệm tác tử xuất hiện lại ở các chương Search, Planning, Agents và học tăng cường, nên cần hiểu chắc ngay từ đầu.

Nguồn chính: sách *Artificial Intelligence: A Modern Approach* (Russell & Norvig), chương 1 và 2.

# Beginner
## AI là gì? Bốn cách nhìn
Sách AIMA phân loại theo hai trục: **nghĩ hay hành động** và **giống người hay hợp lý**.

| | Giống người | Hợp lý (làm điều tốt nhất) |
|---|---|---|
| **Suy nghĩ** | Mô hình hóa tư duy con người | Dùng logic, suy luận đúng |
| **Hành động** | Hành xử như người (phép thử Turing) | **Tác tử hợp lý**: hành động để đạt kết quả tốt nhất |

Giáo trình hiện đại chủ yếu dùng cách nhìn cuối: **xây dựng tác tử hợp lý**.

## Phép thử Turing và hạn chế
**Phép thử Turing:** nếu một người hỏi qua tin nhắn mà không phân biệt được đang nói với người hay máy, máy được coi là thông minh. Hạn chế:
- Đo khả năng **bắt chước**, không đo khả năng hiểu hay giải quyết bài toán.
- Bỏ qua các dạng thông minh khác: nhận thức hình ảnh, điều khiển robot.
- Máy có thể "qua" bằng mẹo (trả lời né, gõ sai chính tả có chủ ý) mà không thông minh.

## Tác tử và môi trường
**Tác tử** là thực thể **cảm nhận** môi trường qua **cảm biến** và **tác động** lên nó qua **cơ cấu chấp hành**.

Chu trình: môi trường → *cảm nhận* → tác tử quyết định → *hành động* → thay đổi môi trường → lặp lại.

Ví dụ: robot hút bụi (cảm biến: bụi, va chạm; hành động: di chuyển, hút), chatbot (cảm nhận: câu người dùng gõ; hành động: câu trả lời), xe tự lái.

## Khung PEAS
Để mô tả bài toán cho tác tử, chỉ rõ 4 phần:

| Chữ | Ý nghĩa | Ví dụ: xe tự lái |
|---|---|---|
| **P**erformance | Thước đo thế nào là tốt | An toàn, đúng giờ, tiết kiệm, thoải mái |
| **E**nvironment | Tác tử hoạt động ở đâu | Đường, xe khác, người đi bộ, thời tiết |
| **A**ctuators | Tác tử làm được gì | Lái, ga, phanh, còi |
| **S**ensors | Tác tử thấy gì | Camera, LIDAR, GPS, đồng hồ tốc độ |

> **Mẹo:** khi gặp một bài toán AI mới, việc đầu tiên nên làm là viết PEAS cho nó. Chỉ riêng việc đó thường làm bài toán rõ ra rất nhiều.

## Các trục phân loại môi trường
| Trục | Hai thái cực | Ví dụ |
|---|---|---|
| Quan sát | Đầy đủ / **một phần** | Cờ vua thấy cả bàn / xe tự lái không thấy hết |
| Số tác tử | **Một** / nhiều | Giải ô chữ / cờ vua, giao thông |
| Tính xác định | **Xác định** / ngẫu nhiên | Cờ vua / lái xe, đổ xúc xắc |
| Thay đổi | **Tĩnh** / động | Cờ vua (không đồng hồ) / lái xe |
| Giá trị | **Rời rạc** / liên tục | Cờ vua / lái xe |

Môi trường **khó nhất** là một phần, ngẫu nhiên, động, liên tục và nhiều tác tử, như lái xe ngoài đường.

# Intermediate
## Các loại tác tử
1. **Phản xạ đơn giản:** hành động chỉ phụ thuộc cảm nhận hiện tại (luật "nếu... thì...").
2. **Dựa trên mô hình:** nhớ trạng thái để suy ra phần không quan sát được.
3. **Hướng mục tiêu:** chọn hành động dẫn tới mục tiêu (cần search, planning).
4. **Hướng tiện ích:** chọn hành động tối đa hóa một độ đo "mức hài lòng", xử lý được đánh đổi và bất định.
5. **Có khả năng học:** cải thiện hành vi qua kinh nghiệm (học máy, học tăng cường).

## Ví dụ cài đặt: robot hút bụi hai ô
Môi trường gồm hai ô `A` và `B`, mỗi ô sạch hoặc bẩn; tác tử chỉ **thấy ô mình đang đứng**.

```python
def moi_truong_hut_bui(tac_tu, ban_dau=("Dirty", "Dirty"), vi_tri="A", so_buoc=10):
    o = {"A": ban_dau[0], "B": ban_dau[1]}
    diem = 0
    for _ in range(so_buoc):
        hanh_dong = tac_tu((vi_tri, o[vi_tri]))
        if hanh_dong == "Hut":
            o[vi_tri] = "Clean"
        elif hanh_dong == "Phai":
            vi_tri = "B"; diem -= 1
        elif hanh_dong == "Trai":
            vi_tri = "A"; diem -= 1
        diem += sum(1 for v in o.values() if v == "Clean")   # +1 mỗi ô sạch, mỗi bước
    return diem

def tac_tu_phan_xa(percept):
    vi_tri, tinh_trang = percept
    if tinh_trang == "Dirty":
        return "Hut"
    return "Phai" if vi_tri == "A" else "Trai"

print(moi_truong_hut_bui(tac_tu_phan_xa))
print(moi_truong_hut_bui(tac_tu_phan_xa, ban_dau=("Clean", "Clean")))
```

Với `("Clean", "Clean")`, tác tử phản xạ cứ đi qua đi lại vô ích và mất điểm. Một tác tử **có bộ nhớ** (nhớ đã thấy cả hai ô sạch rồi đứng yên) sẽ làm tốt hơn:

```python
def tao_tac_tu_bo_nho():
    da_sach = set()
    def tac_tu(percept):
        vi_tri, tinh_trang = percept
        if tinh_trang == "Dirty":
            return "Hut"
        da_sach.add(vi_tri)
        if len(da_sach) == 2:
            return "Dung"
        return "Phai" if vi_tri == "A" else "Trai"
    return tac_tu

print(moi_truong_hut_bui(tao_tac_tu_bo_nho(), ban_dau=("Clean", "Clean")))
```

## Lịch sử và ứng dụng (đọc thêm)
- 1950: Turing đề xuất phép thử. 1956: hội nghị Dartmouth, thuật ngữ "AI" ra đời.
- Hai giai đoạn "mùa đông AI" (cuối thập niên 1970 và cuối 1980) khi kỳ vọng vượt quá khả năng.
- Từ 2012: học sâu thành công với dữ liệu lớn và GPU; từ 2017 kiến trúc Transformer dẫn tới các mô hình ngôn ngữ lớn.

Hãy tự tìm 3 ứng dụng AI quanh bạn và viết PEAS cho từng cái.

## Câu hỏi triết học (thảo luận)
Máy "hiểu" hay chỉ "xử lý ký hiệu"? Một chatbot trả lời đúng có nhận thức không? Đây là những câu hỏi mở và đôi khi xuất hiện trong phần lý thuyết.

# Bài tập áp dụng
- [Notebook buổi 3 (bản học sinh)](notebooks/hs/buoi03_cong_cu_va_tong_quan_ai.ipynb): mô tả PEAS, cài tác tử phản xạ, tác tử có bộ nhớ, chatbot luật.
- **Thảo luận nhóm:** điền bảng 5 trục cho 5 môi trường (cờ vua, xe tự lái, robot hút bụi, phân loại thư rác, chatbot). Chỗ nào nhóm không thống nhất, ghi lý do.

# Tham khảo
- [AIMA (Russell & Norvig)](https://aima.cs.berkeley.edu/): chương 1 và 2.
- [CS188 UC Berkeley](https://ai.berkeley.edu/): bài giảng về tác tử.
- [IAIO](https://iaio-official.org/): syllabus và webinar.
