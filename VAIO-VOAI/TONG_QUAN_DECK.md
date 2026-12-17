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
| 2 | Dữ liệu bảng: đặc trưng, boosting, ensemble | Đã chỉnh theo khung mới | 52 |
| 3 | Ảnh với PyTorch | Đã chỉnh theo khung mới | 54 |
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
| `Pipeline`, `ColumnTransformer`, rò rỉ dữ liệu | B1 `part2`, `part4` | B2 `part3` |
| Cross-validation; `TimeSeriesSplit`, `GroupKFold` | B1 `part2`, `part5` | B2 chữa miệng CO₂, B3 chữa miệng OJIA (ghi chú giáo viên) |
| F1, ngưỡng, `class_weight`, chỉ số theo nhóm | B1 `part2`, `part5` | B2 chữa miệng (ghi chú giáo viên); F1 nhiều lớp ở B4 `part4` |
| Log-target | B1 `part3` | |
| Target encoding, ghép bảng phụ | B2 `part3` | Đặc trưng theo khách hàng: B3 chữa miệng OJIA |
| Thống kê theo nhóm (nhiều chỉ số), ghép cặp cột chữ, bảng gợi ý kỹ thuật nên thử | B2 `part3` | |
| Ngày và số nhiều định dạng, cột hằng, cột trùng, cột lộ đáp án | B2 `part2` | |
| Boosting, early stopping | B2 `part4` | |
| K-means (phân cụm ảnh) | Học viên đã học trước khóa; dùng ở B3 `part7` | Bản giải thích K-means, PCA để dành ở `Buoi02/slides/de_danh/` |
| Dự đoán out-of-fold, voting, blending, stacking, meta-model (bagging, boosting ở `part4`) | B2 `part6` | Blending mô hình ảnh ở B3 `part6`, mô hình văn bản ở B4 `part4`, `part9` |
| Log thí nghiệm | B1 `part2` | B2 `part7`, B3 `part7`, B4 `part7` |
| Chiến lược nộp, phân tích lỗi | B2 `part8` | Xem ảnh sai ở B3 `part8` |
| `Dataset`, vòng lặp huấn luyện, checkpoint | B3 `part2`, `part3` | B4 `part5`, `part6` |
| Transfer learning, trích đặc trưng | B3 `part4` | MNIST ở B3 `part9` và B4 `part1`; vector câu ở B4 `part5` |
| AdamW, lịch learning rate, AMP | B3 `part5` | |
| TTA | B3 `part6` | |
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
| `part2_bo_sung_buoi1.tex` | 4 | Sửa dữ liệu bẩn; ngày và số nhiều định dạng; cột hằng, cột trùng, cột đáng ngờ; giá trị chỉ có ở test, giá trị hiếm |
| `part3_dac_trung.tex` | 12 | Bảng ví dụ tỷ lệ và so với nhóm, hình so sánh one-hot, ordinal, target encoding; tỷ lệ, tương tác, tần suất (tính từ một bảng nguồn chung); thống kê theo nhóm nhiều chỉ số; tách số, ngày tháng, danh sách; ghép bảng phụ; target encoding trong fold; ghép cặp cột chữ; số ô thiếu, thứ hạng, làm tròn, chia khoảng; bảng gợi ý kỹ thuật nên thử |
| `part4_boosting.tex` | 8 | So với Random Forest, hình boosting qua từng cây, bốn thư viện, cột phân loại gốc, early stopping, thứ tự chỉnh tham số, permutation importance |
| `part6_ensemble.tex` | 12 | Hình bốn cách kết hợp (bagging, boosting, voting/blending, stacking), voting hard và soft, hình dữ liệu qua hai tầng stacking; OOF, chọn mô hình khác loại (có ExtraTrees), khi nào blending có lợi (hình phần sai bù trừ, không công thức), trọng số, OOF nhiều lớp, stacking và meta-model; ví dụ bốn bài giải nhất (IEEE-CIS, RecSys 2020, hai cuộc Kaggle Playground 2025) và hình vẽ hai ý tưởng |
| `part7_luyen_tap.tex` | 7 | Cổng Nitro, ba bài luyện tập, cột văn bản trong bảng, log thí nghiệm |
| `part8_chien_luoc_nop.tex` | 3 | Bảng xếp hạng công khai, trình tự nộp, xem dòng sai nhiều nhất |
| `part9_tu_hoc.tex` | 4 | `run_cv`, lag và rolling, OJIA; tổng kết |

- **Luyện tập (Nitro):** AutoValue (2 sao), Code Blue Protocol (3), The Golden Card of the Codru (4).
- **Tự học:** `run_cv`, lag/rolling cho CO₂, OJIA Credit Score.
- **Để dành (`slides/de_danh/`):** `van_ban_cho_buoi4.tex` (9 frame, nguồn để soạn Buổi 4), `phan_cum_doc_them.tex` (4 frame, đọc thêm: elbow, silhouette, GMM, DBSCAN), `chuan_hoa_so_cv_cum_pca.tex` (2 frame: ví dụ chuẩn hóa, bảng so CV), `kmeans_pca_lam_dac_trung.tex` (3 frame: khoảng cách tới tâm cụm, PCA, đặt vào Pipeline), `chua_bai_co2_sai_so_nhom.tex` (2 frame: kết quả ba cách chia CO₂, đọc bảng sai số theo nhóm), `adversarial_validation.tex` (1 frame: mô hình phân biệt train với test), `bai_tu_hoc.tex` (1 frame: danh sách bài tự học).

## Buổi 3 – Ảnh với PyTorch

Mục tiêu: viết vòng lặp huấn luyện từ file ảnh đến file nộp, dùng mạng pretrained, chọn learning rate, bật mixed precision, phát hiện lỗi sớm, có phương án khi không có GPU.

| File | Frame | Nội dung |
| --- | --- | --- |
| `part0_mo_dau.tex` | 3 | Mục tiêu, các kỹ thuật mới, từ vựng học sâu |
| `part1_lam_sach_anh.tex` | 3 | Ảnh là mảng số, ảnh không đồng nhất, ảnh trùng và nhãn mâu thuẫn |
| `part2_bien_doi_anh.tex` | 5 | `Dataset`, transforms, hình vẽ các phép tăng cường, augmentation, chia validation và batch |
| `part3_cnn_vong_lap.tex` | 9 | Vòng lặp, CNN, ví dụ số một bộ lọc tích chập, thiết bị và seed, logits và loss, huấn luyện một epoch, checkpoint, file nộp |
| `part4_transfer.tex` | 5 | Transfer learning, chọn mạng, nạp trọng số offline, đóng băng rồi mở dần, trích đặc trưng |
| `part5_cai_dat.tex` | 9 | AdamW, lịch learning rate, AMP, khi không có trọng số pretrained; trình tự kiểm tra, overfit một batch, dò learning rate, đường cong loss; bảng gợi ý kỹ thuật nên thử |
| `part6_ensemble.tex` | 4 | TTA, blending các mô hình ảnh, năm bài giải nhất trên Kaggle, hình vẽ hai ý tưởng |
| `part7_luyen_tap.tex` | 7 | Đọc đề, ba bài luyện tập, phân cụm bằng vector đặc trưng, log thí nghiệm |
| `part8_phan_tich_loi.tex` | 3 | Lỗi có và không có thông báo, xem ảnh sai nhiều nhất |
| `part9_tu_hoc.tex` | 6 | Digit Recognizer, MNIST qua mạng pretrained, đo thời gian epoch, tra cứu PyTorch offline; giao bài, tổng kết |

- **Luyện tập (Nitro):** Brain Anomaly Detection (1 sao), Down the Rabbit Hole (2), Gabi's coloring book (4).
- **Tự học:** Digit Recognizer (MNIST) bằng hai phương án, viết lại vòng lặp huấn luyện từ trí nhớ.
- **Để dành (`slides/de_danh/`):** `van_ban_transformer_cho_buoi4.tex` (8 frame) và `am_thanh_cho_buoi4.tex` (6 frame), nguồn để soạn Buổi 4; `thi_giac_doc_them.tex` (3 frame, đọc thêm: Faster R-CNN, DeepLabV3, IoU); `chua_bai_ojia.tex` (3 frame: chia theo khách hàng, đặc trưng tổng hợp, đọc log).

## Buổi 4 – Văn bản và âm thanh

Mục tiêu: làm sạch văn bản tiếng Việt, dựng baseline TF-IDF trên CPU, blending, biết khi nào đáng fine-tune Transformer, đổi âm thanh thành ảnh phổ mel để dùng lại CNN.

| File | Frame | Nội dung |
| --- | --- | --- |
| `part0_mo_dau.tex` | 3 | Mục tiêu, các kỹ thuật mới, từ vựng |
| `part1_chua_bai.tex` | 2 | MNIST: so hai phương án theo điểm và thời gian |
| `part2_lam_sach.tex` | 4 | Xem dữ liệu, chuẩn hóa Unicode, link, emoji, teencode, mức làm sạch |
| `part3_tfidf.tex` | 5 | TF-IDF, tách theo từ và ký tự, tham số, văn bản cùng cột số |
| `part4_mo_hinh.tex` | 5 | Naive Bayes, ba mô hình đầu tiên, F1 nhiều lớp, blending, file nộp |
| `part5_transformer.tex` | 9 | Khi nào fine-tune, mô hình cho tiếng Việt, chạy offline, tokenizer, văn bản dài, fine-tune, ước lượng thời gian, vector câu trên CPU |
| `part6_am_thanh.tex` | 4 | Tần số lấy mẫu, cùng độ dài và âm lượng, ảnh phổ, đưa vào CNN |
| `part7_luyen_tap.tex` | 8 | Đọc đề, bốn bài luyện tập, tìm câu gần nghĩa, log thí nghiệm |
| `part8_loi.tex` | 3 | Lỗi có và không có thông báo, đo tác dụng của NFC |
| `part9_tu_hoc.tex` | 5 | Blend TF-IDF với vector câu hoặc Transformer, file dài nhiều sự kiện, augmentation âm thanh; giao bài, tổng kết |

- **Luyện tập (Nitro):** Gigel & LLMs (1 sao), COVID-19 (2), The Hieroglyph Hunter (3), Digit Tags (5).
- **Tự học:** viết lại baseline TF-IDF từ trí nhớ, blend TF-IDF với vector câu hoặc Transformer.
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
| 17/12/2026 | 2 | Bỏ slide 54 (danh sách bài tự học), chuyển vào `de_danh/`; deck còn 55 slide. Khung không đổi, giáo viên giao bài theo khung | Theo yêu cầu người dùng |
| 17/12/2026 | 2 | Slide 11: bỏ gợi ý gộp test vào bảng nguồn khi tính thống kê nhóm; ghi rõ chỉ tính từ train | Gộp test thì không còn đánh giá đúng khả năng tổng quát hóa, và trái với lỗi rò rỉ đã dạy ở Buổi 1 |
| 17/12/2026 | 2 | Slide 7: bỏ đoạn chạy cây tính R² cho từng cột, thay bằng câu hỏi suy luận "lúc dự đoán đã biết giá trị này chưa?" và so cột đó ở train với test. Slide 8: nói rõ cách đổi hãng hiếm thành "khác". Slide 9, 13: ví dụ tách số dễ hiểu hơn. Slide 10: thay hai hình bằng hai bảng số nhỏ. Số trang không đổi | Khi thi, tự suy luận nhanh hơn chạy mô hình từng cột; ví dụ và hình cũ khó hiểu |
| 17/12/2026 | 2 | Bỏ frame adversarial validation (slide 54) và bài tự học đi kèm, chuyển vào `de_danh/`; deck còn 56 slide. Khung 7 buổi sửa theo | Không cần thiết: lọc kỹ rò rỉ và so CV với điểm công khai là đủ cho đa số bài |
| 17/12/2026 | 2 | Thêm glyph (biểu tượng nhỏ trong ô) vào các sơ đồ ở slide 4, 17, 21, 28–31, 37, 40, 48; slide 21 thêm cột phần sai nhỏ dần, slide 30 thêm thanh xác suất. Bộ glyph chung: `slides/diagrams/glyph.py`, sinh ra `slides/glyphs.tex`. `xuat_pdf.py` chạy được cả trên Linux | Ô sơ đồ chỉ có chữ, khó nhận ra nhanh ô nào là dữ liệu, mô hình hay cách kết hợp |
| 17/12/2026 | 2, 3, 4 | Buổi 2 thêm 3 frame hình ensemble (slide 29, 30, 37). Cả ba buổi: link đề bài Nitro bấm được (`\linkde`, `\baitap`, `\nitro`), kể cả tên bài ở slide mục tiêu và danh sách bài | Cần hình cho voting, stacking, meta-model; link cũ chỉ là chữ |
| 17/12/2026 | 2, 3, 4 | Buổi 2: vẽ lại hình early stopping (slide 25); slide 32 bỏ công thức MSE, thay bằng hình phần sai bù trừ; slide 35 thêm meta-model, base model; slide 21 gắn tên bagging, boosting. Cả ba buổi: "trộn" đổi thành blend/blending | Chú thích che đường validation; không cần chi tiết toán; giữ thuật ngữ tiếng Anh |
| 17/12/2026 | 3 | Xếp lại deck theo luồng Buổi 2: làm sạch → nạp và tăng cường → mô hình → cài đặt và kiểm tra, bảng gợi ý → ensemble, ví dụ giải nhất → luyện tập → phân tích lỗi → tự học. Chuyển 3 frame chữa OJIA sang `de_danh/` (chữa miệng). Thêm 8 frame: ảnh trùng, hình các phép tăng cường, ví dụ số tích chập, bảng gợi ý, trộn mô hình ảnh, các đội giải nhất, hai ý tưởng, xem ảnh sai. Thêm 9 dòng `\thucte`. Sửa cả khung | Người dùng muốn hai buổi cùng một luồng |
| 17/12/2026 | 2, 3, 4 | Bài luyện tập Nitro ghi độ khó 1–5 sao (`\dokho`) và xếp tăng dần, ở slide mục tiêu và slide danh sách bài. Bỏ các nhãn "bài chính", "làm thêm", "học viên khá" (sửa cả khung) | Học viên cần biết độ khó của từng bài, không cần bị xếp loại |
| 17/12/2026 | 2 | Bỏ K-means và PCA: chuyển 3 frame của `part5` sang `de_danh/`, dời permutation importance về cuối `part4`, sửa sơ đồ tổng quan và các chỗ nhắc lại. Lịch: đặc trưng và boosting 60 phút, luyện tập 60 phút (sửa cả khung) | Trên dữ liệu bảng với boosting, hai kỹ thuật này ít khi tăng điểm rõ; dành giờ cho luyện tập |
| 17/12/2026 | 2 | Slide 34: phân biệt ensemble, trộn, stacking; slide 23 dùng từ ensemble. Thêm ví dụ giải nhất cho K-means (Otto 2015, slide 28) và PCA (IEEE-CIS, slide 29) | "Trộn" chưa được nối với "ensemble"; K-means và PCA chưa có ví dụ thực tế |
| 17/12/2026 | 2 | Slide 14 (ghép bảng phụ): thay ví dụ số bằng bảng mô tả các cột của `train`, `test`, `gd`, `tk` và `train` sau khi ghép | Trước đó chỉ có bảng kết quả, khó thấy đề cho nhiều bảng |
| 17/12/2026 | 2 | Chuyển `part1_chua_bai.tex` (2 frame: ba cách chia CO₂, sai số theo nhóm) sang `de_danh/`; chữa miệng 5 phút theo ghi chú giáo viên. Lịch: chữa bài và bổ sung còn 20 phút, đặc trưng và boosting 55 phút (sửa cả khung) | Lý thuyết đã có ở Buổi 1 (slide 36–42); phần đặc trưng và boosting đang thiếu giờ |
| 17/12/2026 | 2 | Thêm 3 frame hình minh họa (tỷ lệ và so với nhóm, ba cách mã hóa cột chữ, boosting qua từng cây). Chèn hình vào 6 frame: cột phân loại gốc, permutation importance, khi nào trộn có lợi (thay bảng), public/private, lag và rolling, adversarial validation | Học viên hiểu ý tưởng kỹ thuật nhanh hơn khi có hình |
| 17/12/2026 | 2 | Thêm 2 frame cuối `part6`: hình vẽ hai ý tưởng (nhận ra chủ thẻ, stacking ba tầng) và bảng các đội giải nhất đã dùng target encoding, thống kê theo nhóm, ghép cột, trộn, stacking; có link đề, bài giải và code. Thêm một dòng ví dụ kèm link (`\thucte`) ngay tại 7 slide dạy kỹ thuật ở `part3`, `part4`, `part6`. Số trang trong ghi chú giáo viên đã đổi theo | Cho học viên thấy kỹ thuật trong deck được dùng ở bài giải thật |
| 17/12/2026 | 2 | Thêm 7 frame: ngày và số nhiều định dạng, cột thừa, thống kê theo nhóm, ghép cặp cột chữ, số ô thiếu và thứ hạng, bảng gợi ý, OOF nhiều lớp. Sửa hàm mẫu để train và test dùng chung thống kê nhóm. Rút K-means/PCA từ 6 còn 4 frame | Học viên có thêm kỹ thuật để tự thử theo từng bài; cách cũ cho cùng một nhóm hai giá trị khác nhau |
| 17/12/2026 | 2, 3, 4 | Ghi chú giáo viên: đổi "khung 6 buổi" thành "khung 7 buổi". Slide không đổi | Khung đã thêm Buổi 7 |
| 17/12/2026 | Chung | Cập nhật tình trạng Buổi 3–4 trong khung, đường dẫn trong `Buoi01/README.md`, dòng chú thích đầu các file `de_danh/`. Slide không đổi | Các chỗ này còn theo bản cũ |
| 17/12/2026 | Chung | Tạo file tổng quan này | Sửa và rà soát không phải đọc lại mọi deck |
| 17/12/2026 | 7 | Thêm Buổi 7 vào khung, chuyển thi thử 5 giờ sang sau Buổi 7. Chưa có deck | Thêm kỹ thuật nâng cao để tăng điểm |
| 17/12/2026 | 4 | Soạn lại deck thành văn bản và âm thanh (làm sạch, TF-IDF, mô hình, Transformer, âm thanh). Chuyển tìm kiếm, tác tử, xác suất, đối kháng, chiến thuật sang `de_danh/` | Theo khung 6 buổi; phần chuyển đi dùng cho Buổi 5 và 6 |
| 16/12/2026 | 3 | Deck chỉ còn dạy ảnh; tách riêng phần cài đặt huấn luyện và kiểm tra trước khi chạy dài. Chuyển văn bản, Transformer, âm thanh, thị giác mở rộng sang `de_danh/` | Theo khung 6 buổi |
| 16/12/2026 | 2 | Deck chỉ còn dạy dữ liệu bảng; thêm làm sạch dữ liệu, ghép bảng, ensemble đa dạng, stacking. Chuyển văn bản, phân cụm sang `de_danh/` | Theo khung 6 buổi |
| 15/12/2026 | 1–4 | Đưa bản đầu tiên vào repo | Khung 4 buổi |
