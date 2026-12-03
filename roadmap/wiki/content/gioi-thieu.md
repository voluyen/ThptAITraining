---
title: Giới thiệu và quy ước
author: Nhóm biên soạn lớp AI
reviewer: 
level: 
tags: hướng dẫn
---
# Mục đích
Wiki này là nơi lưu **kiến thức nền** cho các buổi học: học sinh đọc trước hoặc đọc lại sau buổi học, giáo viên dùng làm tài liệu chuẩn. Kế hoạch từng buổi, ghi chú giảng dạy và tiến độ nằm ở [trang lộ trình](index.html).

# Cấu trúc một bài viết
Mỗi bài theo khuôn:
1. **Giới thiệu:** bài này giải quyết vấn đề gì, cần biết gì trước.
2. **Beginner:** khái niệm cốt lõi kèm ví dụ ngắn chạy được.
3. **Intermediate:** mở rộng, ví dụ tổng hợp, các lỗi thường gặp.
4. **Bài tập áp dụng:** link tới notebook và bài tự luyện.
5. **Tham khảo:** nguồn đọc thêm.

Đầu bài ghi **người viết** và **reviewer**, cùng **đối chiếu syllabus** (đơn vị IAIO và mục IOAI tương ứng).

# Quy ước
- **Mức độ:** *Beginner* (nền tảng), *Intermediate* (nâng cao hơn), *Advanced* (thi đấu, mở rộng).
- Khối code Python **chạy được**; ví dụ cố tình gây lỗi được ghi rõ.
- Công thức viết bằng LaTeX, ví dụ $\sqrt{n}$, hiển thị cần kết nối mạng để tải thư viện KaTeX.
- Khung **Mẹo**, **Lưu ý**, **Cảnh báo** nhấn mạnh điều quan trọng.
- Phần *Lời giải* nằm trong khung bấm để mở: hãy tự làm trước khi xem.

# Đóng góp và chỉnh sửa
Bài viết là các file Markdown trong thư mục `roadmap/wiki/content/`. Sau khi sửa, chạy `python3 roadmap/wiki/build_wiki.py` để cập nhật trang.
