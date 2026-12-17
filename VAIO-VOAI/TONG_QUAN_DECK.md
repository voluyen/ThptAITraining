# Tổng quan các deck VAIO (dành cho giáo viên)

File này cho biết mỗi deck **đang có gì** và **đã đổi gì**. Đọc file này trước khi sửa hoặc rà soát, rồi chỉ mở các file `.tex` liên quan. Nếu lệch với slide, file `.tex` là bản đúng và file này cần sửa lại.

Các nguồn khác:

- Kế hoạch từng buổi: `../Khung_on_thuc_hanh_VAIO_chung_ket_-_6_buoi_online.md` (tên file còn ghi 6 buổi, nội dung là khung 7 buổi).
- Lịch dạy, số trang slide, link bài Nitro, nguồn số liệu: `BuoiNN/gv/Ghi_chu_giang_day_BuoiNN.md`.
- `Khung on thuc hanh VAIO chung ket - 4 buoi online-2.md` là khung cũ, chỉ để tham khảo.

## Tình trạng

| Buổi | Chủ đề | Deck | Số frame trong các phần |
| --- | --- | --- | --- |
| 1 | Dữ liệu bảng: từ dữ liệu thô đến file nộp | Đã dạy | 43 |
| 2 | Dữ liệu bảng: đặc trưng, boosting, ensemble | Đã chỉnh theo khung mới | 51 |
| 3 | Ảnh với PyTorch | Đã chỉnh theo khung mới | 49 |
| 4 | Văn bản và âm thanh | Đã chỉnh theo khung mới | 48 |
| 5 | Tìm kiếm, tác tử, suy luận xác suất | Chưa có deck, đã có phần để dành ở `Buoi04` | – |
| 6 | Hậu xử lý, chốt mô hình, chiến thuật 5 giờ | Chưa có deck, mới có 3 frame chiến thuật để dành ở `Buoi04` | – |
| 7 | Kỹ thuật nâng cao để tăng điểm | Chưa có deck | – |

Số frame không tính trang bìa, trang Hỏi đáp và trang mục lục tự sinh.

## Khái niệm nào dạy ở đâu

Dùng bảng này để tránh dạy trùng hoặc dùng một khái niệm trước khi giới thiệu.

| Khái niệm | Dạy lần đầu | Dùng lại hoặc mở rộng |
| --- | --- | --- |
| Quy trình 8 bước, bốn nhóm kỹ thuật | B1 `part2` | B2–B4 `part0` |
| `Pipeline`, `ColumnTransformer`, rò rỉ dữ liệu | B1 `part2`, `part4` | B2 `part3`, `part5` |
| Cross-validation; `TimeSeriesSplit`, `GroupKFold` | B1 `part2`, `part5` | B2 `part1` (CO₂), B3 `part1` (OJIA) |
| F1, ngưỡng, `class_weight`, chỉ số theo nhóm | B1 `part2`, `part5` | B2 `part1`; F1 nhiều lớp ở B4 `part4` |
| Log-target | B1 `part3` | |
| Target encoding, ghép bảng phụ | B2 `part3` | Đặc trưng theo khách hàng ở B3 `part1` |
| Thống kê theo nhóm (nhiều chỉ số), ghép cặp cột chữ, bảng gợi ý kỹ thuật nên thử | B2 `part3` | |
| Ngày và số nhiều định dạng, cột hằng, cột trùng, cột lộ đáp án | B2 `part2` | |
| Boosting, early stopping | B2 `part4` | |
| K-means, PCA | B2 `part5` | Phân cụm ảnh ở B3 `part7` |
| Dự đoán out-of-fold, trộn, stacking | B2 `part6` | Trộn mô hình văn bản ở B4 `part4`, `part9` |
| Log thí nghiệm | B1 `part2` | B2 `part7`, B3 `part1` và `part7`, B4 `part7` |
| Chiến lược nộp, phân tích lỗi | B2 `part8` | |
| `Dataset`, vòng lặp huấn luyện, checkpoint | B3 `part2`, `part3` | B4 `part5`, `part6` |
| Transfer learning, trích đặc trưng | B3 `part4` | MNIST ở B3 `part9` và B4 `part1`; vector câu ở B4 `part5` |
| AdamW, lịch learning rate, AMP, TTA | B3 `part5` | |
| TF-IDF | B2 `part7` (một frame, cho Code Blue Protocol) | Dạy đầy đủ ở B4 `part3` |
| Vector câu, Transformer | B4 `part5` | B4 `part7`, `part9` |
| Ảnh phổ mel | B4 `part6` | B4 `part9` |

## Buổi 1 – Dữ liệu bảng: từ dữ liệu thô đến file nộp

Mục tiêu: đi từ CSV thô đến file nộp hợp lệ, ước lượng điểm test ẩn bằng cross-validation, kiểm tra file trước khi nộp.

PDF trong repo: `Buoi01/slides/Buoi01_ML_Du_lieu_bang.pdf`. `build.sh` xuất ra `main.pdf`, nên khi build lại cần chép sang tên này.

| File | Frame | Nội dung |
| --- | --- | --- |
| `part0_mo_dau.tex` | 1 | Mục tiêu |
| `part1_moi_truong.tex` | 3 | Thư mục, seed; tra cứu offline; đọc docstring |
| `part2_livecode.tex` | 20 | Financial Inclusion: quy trình 8 bước, kiểm tra dữ liệu, `sample_submission`, baseline và F1; bảy việc tiền xử lý; tạo đặc trưng; CV, so mô hình; hậu xử lý, ghép theo ID |
| `part3_yield.tex` | 4 | Yield Estimation: đề, dữ liệu, nhãn lệch phải, log-target |
| `part4_chua_loi.tex` | 5 | Kết quả tham khảo, bốn lỗi hay gặp, checklist nộp |
| `part5_tong_ket.tex` | 10 | Chọn cách chia validation, so train với test, hold-out hay K lần, `TimeSeriesSplit`, `GroupKFold`, `cross_val_predict`, ngưỡng và `class_weight`; giao bài, tổng kết |

- **Luyện tập:** Financial Inclusion (làm theo giáo viên), Yield Estimation (tự làm).
- **Tự học:** CO₂ Prediction, sai số theo nhóm trên Financial Inclusion.
- **Tài liệu khác trong `Buoi01/`:** phiếu hướng dẫn, tài liệu tự học, notebook `hs/` và `gv/`, `cham_diem.py`. Đổi số liệu hoặc code trên slide thì kiểm tra cả các file này.

## Buổi 2 – Dữ liệu bảng: đặc trưng, boosting, ensemble

Mục tiêu: sửa dữ liệu bẩn, tạo đặc trưng (kể cả từ bảng phụ), huấn luyện boosting có early stopping, ghép mô hình khác loại bằng OOF, chọn bản nộp theo CV.

| File | Frame | Nội dung |
| --- | --- | --- |
| `part0_mo_dau.tex` | 2 | Mục tiêu, các kỹ thuật mới |
| `part1_chua_bai.tex` | 2 | CO₂: ba cách chia; đọc bảng sai số theo nhóm |
| `part2_bo_sung_buoi1.tex` | 4 | Sửa dữ liệu bẩn; ngày và số nhiều định dạng; cột hằng, cột trùng, cột đáng ngờ; giá trị chỉ có ở test, giá trị hiếm |
| `part3_dac_trung.tex` | 10 | Tỷ lệ, tương tác, tần suất (tính từ một bảng nguồn chung); thống kê theo nhóm nhiều chỉ số; tách số, ngày tháng, danh sách; ghép bảng phụ; target encoding trong fold; ghép cặp cột chữ; số ô thiếu, thứ hạng, làm tròn, chia khoảng; bảng gợi ý kỹ thuật nên thử |
| `part4_boosting.tex` | 6 | So với Random Forest, bốn thư viện, cột phân loại gốc, early stopping, thứ tự chỉnh tham số |
| `part5_cum_pca.tex` | 4 | Khoảng cách tới tâm cụm, PCA, đặt vào Pipeline, permutation importance |
| `part6_ensemble.tex` | 7 | OOF, chọn mô hình khác loại (có ExtraTrees), khi nào trộn có lợi, trọng số, OOF nhiều lớp, stacking |
| `part7_luyen_tap.tex` | 7 | Cổng Nitro, ba bài luyện tập, cột văn bản trong bảng, log thí nghiệm |
| `part8_chien_luoc_nop.tex` | 3 | Bảng xếp hạng công khai, trình tự nộp, xem dòng sai nhiều nhất |
| `part9_tu_hoc.tex` | 6 | `run_cv`, lag và rolling, OJIA, adversarial validation; giao bài, tổng kết |

- **Luyện tập (Nitro):** AutoValue (bài chính), Code Blue Protocol, The Golden Card of the Codru.
- **Tự học:** `run_cv`, lag/rolling cho CO₂, OJIA Credit Score, adversarial validation.
- **Để dành (`slides/de_danh/`):** `van_ban_cho_buoi4.tex` (9 frame, nguồn để soạn Buổi 4), `phan_cum_doc_them.tex` (4 frame, đọc thêm: elbow, silhouette, GMM, DBSCAN), `chuan_hoa_so_cv_cum_pca.tex` (2 frame rút khỏi `part5`: ví dụ chuẩn hóa, bảng so CV).

## Buổi 3 – Ảnh với PyTorch

Mục tiêu: viết vòng lặp huấn luyện từ file ảnh đến file nộp, dùng mạng pretrained, chọn learning rate, bật mixed precision, phát hiện lỗi sớm, có phương án khi không có GPU.

| File | Frame | Nội dung |
| --- | --- | --- |
| `part0_mo_dau.tex` | 3 | Mục tiêu, các kỹ thuật mới, từ vựng học sâu |
| `part1_chua_bai.tex` | 3 | OJIA: chia theo khách hàng, đặc trưng tổng hợp; đọc log |
| `part2_du_lieu_anh.tex` | 6 | Ảnh là mảng số, ảnh không đồng nhất, `Dataset`, transforms, augmentation, chia validation và batch |
| `part3_cnn_vong_lap.tex` | 8 | Vòng lặp, CNN, thiết bị và seed, logits và loss, huấn luyện một epoch, checkpoint, file nộp |
| `part4_transfer.tex` | 5 | Transfer learning, chọn mạng, nạp trọng số offline, đóng băng rồi mở dần, trích đặc trưng |
| `part5_cai_dat.tex` | 5 | AdamW, lịch learning rate, AMP, TTA, khi không có trọng số pretrained |
| `part6_kiem_tra.tex` | 4 | Trình tự kiểm tra, overfit một batch, dò learning rate, đường cong loss |
| `part7_luyen_tap.tex` | 7 | Đọc đề, ba bài luyện tập, phân cụm bằng vector đặc trưng, log thí nghiệm |
| `part8_loi.tex` | 2 | Lỗi có và không có thông báo |
| `part9_tu_hoc.tex` | 6 | Digit Recognizer, MNIST qua mạng pretrained, đo thời gian epoch, tra cứu PyTorch offline; giao bài, tổng kết |

- **Luyện tập (Nitro):** Brain Anomaly Detection (bài chính), Down the Rabbit Hole, Gabi's coloring book (học viên khá).
- **Tự học:** Digit Recognizer (MNIST) bằng hai phương án, viết lại vòng lặp huấn luyện từ trí nhớ.
- **Để dành (`slides/de_danh/`):** `van_ban_transformer_cho_buoi4.tex` (8 frame) và `am_thanh_cho_buoi4.tex` (6 frame), nguồn để soạn Buổi 4; `thi_giac_doc_them.tex` (3 frame, đọc thêm: Faster R-CNN, DeepLabV3, IoU).

## Buổi 4 – Văn bản và âm thanh

Mục tiêu: làm sạch văn bản tiếng Việt, dựng baseline TF-IDF trên CPU, trộn mô hình, biết khi nào đáng fine-tune Transformer, đổi âm thanh thành ảnh phổ mel để dùng lại CNN.

| File | Frame | Nội dung |
| --- | --- | --- |
| `part0_mo_dau.tex` | 3 | Mục tiêu, các kỹ thuật mới, từ vựng |
| `part1_chua_bai.tex` | 2 | MNIST: so hai phương án theo điểm và thời gian |
| `part2_lam_sach.tex` | 4 | Xem dữ liệu, chuẩn hóa Unicode, link, emoji, teencode, mức làm sạch |
| `part3_tfidf.tex` | 5 | TF-IDF, tách theo từ và ký tự, tham số, văn bản cùng cột số |
| `part4_mo_hinh.tex` | 5 | Naive Bayes, ba mô hình đầu tiên, F1 nhiều lớp, trộn, file nộp |
| `part5_transformer.tex` | 9 | Khi nào fine-tune, mô hình cho tiếng Việt, chạy offline, tokenizer, văn bản dài, fine-tune, ước lượng thời gian, vector câu trên CPU |
| `part6_am_thanh.tex` | 4 | Tần số lấy mẫu, cùng độ dài và âm lượng, ảnh phổ, đưa vào CNN |
| `part7_luyen_tap.tex` | 8 | Đọc đề, bốn bài luyện tập, tìm câu gần nghĩa, log thí nghiệm |
| `part8_loi.tex` | 3 | Lỗi có và không có thông báo, đo tác dụng của NFC |
| `part9_tu_hoc.tex` | 5 | Trộn TF-IDF với vector câu hoặc Transformer, file dài nhiều sự kiện, augmentation âm thanh; giao bài, tổng kết |

- **Luyện tập (Nitro):** Gigel & LLMs (bài chính), COVID-19, The Hieroglyph Hunter và Digit Tags (học viên khá).
- **Tự học:** viết lại baseline TF-IDF từ trí nhớ, trộn TF-IDF với vector câu hoặc Transformer.
- **Để dành:** xem bảng ở mục Buổi 5–7.

## Buổi 5–7 – Chưa có deck

Phần để dành nằm ở `Buoi04/slides/de_danh/`. Ghi chú đi kèm là `Buoi04/gv/Ghi_chu_de_danh_cho_buoi5_buoi6.md`, trong đó số trang và lịch là của bản cũ.

| Dùng cho | File | Frame | Nội dung |
| --- | --- | --- | --- |
| Buổi 5 | `mo_dau_cho_buoi5.tex` | 3 | Mục tiêu, bốn họ thuật toán |
| Buổi 5 | `tim_kiem_cho_buoi5.tex` | 9 | BFS, truy vết, UCS, A*, lập lại kế hoạch, trạng thái trừu tượng |
| Buổi 5 | `tac_tu_cho_buoi5.tex` | 8 | Bandit, MDP, Bellman, value iteration, Q-learning, ước lượng mô hình |
| Buổi 5 | `doi_khang_cho_buoi5.tex` | 4 | Minimax, ghi nhớ trạng thái, alpha-beta |
| Buổi 5 | `xac_suat_cho_buoi5.tex` | 6 | Bayes, mạng Bayes, liệt kê, Monte Carlo, HMM forward |
| Buổi 5 | `luyen_tap_cho_buoi5.tex` | 8 | Năm bài Nitro: Grid-Based Pathfinding, ANPC, Markov Maze, Vector War, The Stochastic Rift |
| Buổi 5 | `tu_hoc_cho_buoi5.tex` | 6 | Quay lui, simulated annealing, suy diễn tiến; giao bài, tổng kết |
| Buổi 6 | `chien_thuat_cho_buoi6.tex` | 3 | Phân bổ 5 giờ, chọn việc theo điểm trên thời gian, kiểm tra file nộp |

Còn phải soạn: bài Bayes/HMM có test case (Buổi 5); hậu xử lý, chốt mô hình cuối, đề thi rút gọn (Buổi 6); toàn bộ deck và ghi chú Buổi 7.

## Nhật ký thay đổi

Dòng mới nhất ở trên. Mỗi dòng ghi đổi gì và vì sao. Chi tiết từng dòng code xem bằng `git log -p -- VAIO-VOAI/BuoiNN`. Các dòng trước 17/12/2026 dựng lại từ lịch sử git.

| Ngày | Buổi | Thay đổi | Lý do |
| --- | --- | --- | --- |
| 17/12/2026 | 2 | Thêm 7 frame: ngày và số nhiều định dạng, cột thừa, thống kê theo nhóm, ghép cặp cột chữ, số ô thiếu và thứ hạng, bảng gợi ý, OOF nhiều lớp. Sửa hàm mẫu để train và test dùng chung thống kê nhóm. Rút K-means/PCA từ 6 còn 4 frame | Học viên có thêm kỹ thuật để tự thử theo từng bài; cách cũ cho cùng một nhóm hai giá trị khác nhau |
| 17/12/2026 | 2, 3, 4 | Ghi chú giáo viên: đổi "khung 6 buổi" thành "khung 7 buổi". Slide không đổi | Khung đã thêm Buổi 7 |
| 17/12/2026 | Chung | Cập nhật tình trạng Buổi 3–4 trong khung, đường dẫn trong `Buoi01/README.md`, dòng chú thích đầu các file `de_danh/`. Slide không đổi | Các chỗ này còn theo bản cũ |
| 17/12/2026 | Chung | Tạo file tổng quan này | Sửa và rà soát không phải đọc lại mọi deck |
| 17/12/2026 | 7 | Thêm Buổi 7 vào khung, chuyển thi thử 5 giờ sang sau Buổi 7. Chưa có deck | Thêm kỹ thuật nâng cao để tăng điểm |
| 17/12/2026 | 4 | Soạn lại deck thành văn bản và âm thanh (làm sạch, TF-IDF, mô hình, Transformer, âm thanh). Chuyển tìm kiếm, tác tử, xác suất, đối kháng, chiến thuật sang `de_danh/` | Theo khung 6 buổi; phần chuyển đi dùng cho Buổi 5 và 6 |
| 16/12/2026 | 3 | Deck chỉ còn dạy ảnh; tách riêng phần cài đặt huấn luyện và kiểm tra trước khi chạy dài. Chuyển văn bản, Transformer, âm thanh, thị giác mở rộng sang `de_danh/` | Theo khung 6 buổi |
| 16/12/2026 | 2 | Deck chỉ còn dạy dữ liệu bảng; thêm làm sạch dữ liệu, ghép bảng, ensemble đa dạng, stacking. Chuyển văn bản, phân cụm sang `de_danh/` | Theo khung 6 buổi |
| 15/12/2026 | 1–4 | Đưa bản đầu tiên vào repo | Khung 4 buổi |
