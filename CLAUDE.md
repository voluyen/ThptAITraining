# Hướng dẫn làm việc trong repo

## Deck VAIO (`VAIO-VOAI/BuoiNN/slides/`)

**Trước khi sửa hoặc rà soát:**

1. Đọc `VAIO-VOAI/TONG_QUAN_DECK.md` để biết deck đang có gì, khái niệm nào dạy ở đâu và đã đổi gì.
2. Đọc mục của buổi đó trong `Khung_on_thuc_hanh_VAIO_chung_ket_-_6_buoi_online.md` (khung 7 buổi). Khi khung và deck lệch nhau, khung là bản đúng, trừ khi người dùng nói khác.
3. Chỉ mở các file `part*.tex` liên quan. Khi rà soát kỹ (số liệu, thuật ngữ, code, trình bày), phải đọc trực tiếp `.tex` và PDF, không dựa vào bản tóm tắt.

**Sau khi sửa, trong cùng lượt làm việc:**

1. Build lại: `BUILD_NO_OPEN=1 ./build.sh` trong thư mục `slides/`, rồi xem các trang đã đổi trong PDF. Riêng Buổi 1, chép `main.pdf` sang `Buoi01_ML_Du_lieu_bang.pdf`.
2. Cập nhật `gv/Ghi_chu_giang_day_BuoiNN.md` nếu số trang, lịch, bài luyện tập hoặc số liệu đổi. Thêm hay bớt một frame làm lệch các số trang phía sau.
3. Cập nhật `TONG_QUAN_DECK.md`: bảng nội dung của buổi, bảng khái niệm nếu cần, và thêm một dòng ở đầu Nhật ký thay đổi (ngày, buổi, đổi gì, vì sao). Sửa lỗi chính tả hoặc căn chỉnh nhỏ thì không cần ghi.

Không xóa phần slide bị bỏ khỏi một buổi mà còn dùng được: chuyển vào `slides/de_danh/` và ghi vào file tổng quan.
