# Khung ôn thực hành VAIO chung kết – 7 buổi online

Dec 13, 2026 · cập nhật 17/12/2026 · @Luyện

## Mục tiêu và cách tổ chức

Sau 7 buổi online (mỗi buổi 3 giờ) và khoảng 5 giờ tự học giữa các buổi, học viên tự viết được trọn quy trình từ dữ liệu thô đến file nộp cho dữ liệu bảng, ảnh, văn bản và âm thanh, cài được các thuật toán tìm kiếm, tác tử và suy luận xác suất, rồi làm một bài thi thử 5 giờ đúng điều kiện chung kết. Trên lớp, từ Buổi 2 giáo viên giới thiệu lý thuyết và kỹ thuật bằng slide, không chạy notebook; học viên tự viết code khi làm bài luyện tập và bài tự học.

**Đã có trong repo:** slides, ghi chú giáo viên (`gv/Ghi_chu_giang_day_BuoiXX.md`) và dữ liệu cho Buổi 1–4 trong `VAIO-VOAI/Buoi01…Buoi04`; nội dung từng deck và nhật ký thay đổi trong `VAIO-VOAI/TONG_QUAN_DECK.md`; notebook học viên/giáo viên và công cụ chấm cho Buổi 1; bài baseline OJIA trong `VAIO-VOAI/OJIA`. Buổi 1 (đã dạy) khớp với ghi chú giáo viên. Từ Buổi 2, khung chuyển sang 7 buổi (6 buổi chính và Buổi 7 về kỹ thuật nâng cao). Slides Buổi 2–4 đã sửa theo khung mới, trong đó Buổi 2 là mẫu trình bày cho các buổi sau; Buổi 5–7 cần soạn theo bảng sau. Nếu hai nơi lệch nhau thì khung này là bản đúng cho tới khi ghi chú được cập nhật.

| Buổi mới | Lấy tài liệu từ | Cần soạn thêm |
| --- | --- | --- |
| 2 – Dữ liệu bảng nâng cao | `Buoi02` (phần dữ liệu bảng), `OJIA` | Đã xong: thêm phần làm sạch dữ liệu, ghép bảng, ensemble đa dạng, stacking |
| 3 – Ảnh | `Buoi03` (phần ảnh) | Đã xong: thêm AdamW, lịch learning rate, AMP, kiểm tra trước khi chạy dài |
| 4 – Văn bản và âm thanh | `Buoi02/slides/de_danh/van_ban_cho_buoi4.tex`, `Buoi03` (phần Transformer, âm thanh) | Đã xong: thêm chuẩn hóa Unicode tiếng Việt, Naive Bayes |
| 5 – Tìm kiếm, tác tử, suy luận | `Buoi04/slides/de_danh/*_cho_buoi5.tex`, `Buoi04/gv/Ghi_chu_de_danh_cho_buoi5_buoi6.md` | Bài Bayes/HMM có test case tự tạo |
| 6 – Hậu xử lý, chốt mô hình, chiến thuật | `Buoi04/slides/de_danh/chien_thuat_cho_buoi6.tex` | Toàn bộ phần hậu xử lý, chốt mô hình cuối, đề thi rút gọn |
| 7 – Kỹ thuật nâng cao tăng điểm | Nối tiếp slide augmentation, loss, TTA của `Buoi03`; boosting, ensemble của `Buoi02` | Toàn bộ slides và ghi chú giáo viên |

**Phạm vi:** 7 buổi chỉ gồm các nội dung thực hành quan trọng nhất cho bài thi 5 giờ. Buổi 1–4 luyện quy trình nộp dự đoán trên dữ liệu bảng, ảnh, văn bản và âm thanh. Buổi 5 luyện cài đặt thuật toán tìm kiếm, tác tử và suy luận xác suất, vì syllabus IAIO (29/10/2026) cho phép bài Thực hành dùng phương pháp từ cả 12 chương. Buổi 6 luyện hậu xử lý, chốt mô hình và chiến thuật 5 giờ. Buổi 7 giới thiệu các kỹ thuật nâng cao để tăng điểm khi baseline đã ổn. Các nội dung còn lại của syllabus nằm ở mục Đọc thêm.

**Điều kiện thi giả định** (theo [bài tổng hợp của CodeLab](https://codelab.pro.vn/blog/vaio-iaio-olympic-tri-tue-nhan-tao), chưa phải văn bản thể lệ gốc): thi 5 giờ trên máy cá nhân, không internet trừ cổng nộp bài, cấm công cụ AI sinh mã, chấm dự đoán trên tập test ẩn. Vòng thực hành IAIO 2024 cũng kéo dài 5 giờ, dùng Python và cho [tối đa 20 lần nộp](https://iaio-official.org/competition/).

**Lịch:** Buổi 1 đã dạy. Buổi 2–7 học 2 buổi mỗi tuần, vì từ giữa tháng 12 đến ngày thi 10/01/2027 chỉ còn khoảng 3,5 tuần. Buổi 7 nên xong chậm nhất ngày 03/01/2027, để thi thử trong khoảng 04–07/01. Nếu trễ lịch, thi thử ngay sau Buổi 6 và chuyển Buổi 7 thành tài liệu tự đọc.

**Khung một buổi 3 giờ:**

| Thời lượng | Hoạt động |
| --- | --- |
| 5–15 phút | Mục tiêu buổi học; chữa bài tự học, so điểm validation |
| 60–110 phút | Giáo viên giới thiệu lý thuyết và kỹ thuật bằng slide |
| 45–70 phút | Học viên làm bài có bấm giờ, tắt AI và internet |
| 15–20 phút | Chữa lỗi, giới thiệu kiến thức cho bài tự học, giao bài |

Riêng Buổi 7 dành toàn bộ thời gian cho lý thuyết và code mẫu, không có bài bấm giờ.

Buổi 1 đã dạy theo cách cũ, có live-code trên notebook. Từ Buổi 2, slide trình bày giống deck Buổi 2:

- Mỗi kỹ thuật gồm ý tưởng, đoạn code mẫu ngắn, khi nào dùng và lỗi hay gặp. Ví dụ tính bằng số nhỏ hoặc số minh họa.
- Không chạy notebook trên lớp, không đưa kết quả thí nghiệm của bài luyện tập lên slide. Bảng so điểm để trống cho học viên tự điền.
- Trang bài luyện tập chỉ có hai phần "Đề" và "Lý thuyết và kỹ thuật liên quan", không gợi sẵn lời giải.

**Bài luyện trên lớp:** Buổi 1 dùng dữ liệu của IAIO (Yield Estimation). Buổi 2–5 dùng bài trên [Nitro AI Judge](https://judge.nitro-ai.org) (cuộc thi đã kết thúc, chế độ "Solve Tasks"). Các bài đã chọn cho khung cũ được chia lại theo loại dữ liệu: bài dữ liệu bảng ở Buổi 2, bài ảnh ở Buổi 3, bài văn bản và âm thanh ở Buổi 4, bài thuật toán ở Buổi 5; đường dẫn nằm trong ghi chú giáo viên. Học viên cần tự đăng ký tài khoản trước Buổi 2 vì nút tải dữ liệu yêu cầu đăng nhập. Khi học viên hỏi cách giải, giáo viên gợi ý bằng câu hỏi.

**Quy tắc chung:** tắt Copilot và mọi trợ lý AI trong cả giờ học lẫn giờ tự học. Mỗi học viên tự xây dần một bộ template cá nhân (dữ liệu bảng, ảnh, văn bản, âm thanh, tìm kiếm, hậu xử lý, xuất file nộp). Nếu ban tổ chức không cho mang code chuẩn bị sẵn, học viên phải gõ lại được mỗi template trong 15–25 phút.

## Buổi 1 – Dữ liệu bảng: từ dữ liệu thô đến file nộp (đã dạy)

Mục tiêu: trong 45 phút đi từ file CSV thô đến một file nộp hợp lệ có điểm cross-validation.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu buổi học |
| 10 phút | Môi trường và tra cứu offline | Jupyter hoặc VS Code chạy offline, cấu trúc thư mục bài làm, cố định seed, nhật ký lỗi, `?` / `help()` |
| 60 phút | Live-code: Financial Inclusion (phân loại) | Đọc dữ liệu; kiểm tra nhanh shape, kiểu cột, giá trị thiếu, phân phối nhãn; điền thiếu kèm cột cờ; one-hot / ordinal encoding; `ColumnTransformer` + `Pipeline`; baseline LogisticRegression và RandomForest; `StratifiedKFold`; xuất file theo đúng `sample_submission` |
| 70 phút | Học viên làm: Yield Estimation (hồi quy) | Tự dựng pipeline, đo RMSE bằng cross-validation, thử log-target khi nhãn lệch, nộp file; mốc 0:30 xong `ColumnTransformer`, 0:58 xong log-target; kẹt quá 5 phút thì bỏ cột khó. Đạt: file hợp lệ và RMSE CV dưới 500 |
| 20 phút | Chữa lỗi | Fit scaler/encoder trên cả train lẫn test (rò rỉ dữ liệu); sai thứ tự hoặc thiếu cột id; nộp xác suất thay vì nhãn; quên đảo log khi xuất kết quả; chấm thử bằng `cham_diem.py` |
| 15 phút | Giao bài tự học | Giới thiệu kỹ thuật cho phần tự học (chia validation, đặc trưng, sai số theo nhóm) |

**Tự học (khoảng 5 giờ)**

- [ ] Viết lại pipeline Buổi 1 từ đầu, không mở ghi chép, bấm giờ; mục tiêu dưới 20 phút.
- [ ] Làm trọn bài CO₂ Prediction (hồi quy). So ba cách chia (`KFold` ngẫu nhiên, `TimeSeriesSplit`, `GroupKFold` theo địa điểm), rồi chọn cách chia giống cách đề tách test (ở bài này là theo thời gian: test là năm 2021, cùng các địa điểm đã có trong train). `GroupKFold` theo địa điểm đo một bài toán khác nên điểm cao hơn nhiều lần, không dùng để so phương án. Thử thêm và bỏ nhóm cột vệ tinh, kiểm xem cách chia nào xếp hạng đúng như test.
- [ ] Làm notebook sai số theo nhóm (`03_tu_hoc_sai_so_theo_nhom`). Trên Financial Inclusion, tính recall và F1 riêng theo từng nhóm (giới tính, nông thôn/thành thị). Ghi nhóm nào bị dự đoán kém hơn, giải thích vì sao và thử một cách giảm chênh lệch (ngưỡng riêng theo nhóm, cân bằng mẫu).
- [ ] Luyện tra cứu không cần internet: `help()`, `?` trong Jupyter, docstring của `Pipeline`, `ColumnTransformer`, `cross_val_score`.
- [ ] Mở sổ "nhật ký lỗi" cá nhân: mỗi lỗi một dòng, ghi cách sửa.

Nộp trước Buổi 2: notebook CO₂ kèm điểm validation của hai cách chia, và bảng recall, F1, số mẫu theo từng nhóm trên Financial Inclusion. Học viên đọc `Tai_lieu_tu_hoc_Buoi01.md` và làm theo `Huong_dan_thuc_hanh_Buoi01.md`.

## Buổi 2 – Dữ liệu bảng: tăng điểm bằng đặc trưng, boosting và ensemble

Mục tiêu: bù các kỹ thuật dữ liệu bẩn chưa dạy ở Buổi 1; cải thiện rõ so với baseline nhờ đặc trưng tốt, boosting và ensemble đa dạng; chọn bản nộp theo validation, không theo bảng xếp hạng.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu, các kỹ thuật mới trong quy trình bốn bước |
| 20 phút | Chữa bài và bổ sung Buổi 1 | Chữa miệng khoảng 5 phút, không có slide vì lý thuyết đã dạy ở Buổi 1: vì sao chọn cách chia theo cách đề tách test; đọc bảng recall/F1 và số mẫu từng nhóm. Giới thiệu phần chưa có ở Buổi 1: sửa dữ liệu bẩn (số lưu dạng chuỗi, nhãn không thống nhất như "Nam"/"nam", dòng trùng, giá trị vô lý, ngày và số nhiều định dạng); cột hằng, cột trùng, cột lộ đáp án; `handle_unknown` cho giá trị chỉ có ở test; gộp giá trị hiếm thành "khác" |
| 60 phút | Giới thiệu: tạo đặc trưng và boosting | Đặc trưng tỷ lệ, tương tác, thống kê theo nhóm (trung bình, độ lệch chuẩn, min, max, phân vị), ghép cặp cột chữ, số ô thiếu mỗi dòng, thứ hạng trong nhóm, ngày tháng; bảng gợi ý dấu hiệu nào thì thử kỹ thuật nào; ghép bảng phụ bằng `merge` + `groupby().agg()`; target encoding trong từng fold; LightGBM / XGBoost / CatBoost (tùy môi trường), dự phòng `HistGradientBoosting`; cột phân loại gốc (CatBoost, `categorical_feature`); early stopping; chỉnh tham số theo thứ tự learning rate → điều chuẩn → kích thước cây; permutation importance |
| 20 phút | Giới thiệu: ensemble đa dạng | Dự đoán out-of-fold; khi nào trộn có lợi; trộn boosting với mô hình khác loại: Ridge/Lasso hoặc LogisticRegression, SVM (khi dữ liệu nhỏ), MLP (ba loại này cần chuẩn hóa trong `Pipeline`), ExtraTrees; OOF cho bài nhiều lớp; trung bình có trọng số theo dự đoán out-of-fold; stacking bằng Ridge/LogisticRegression |
| 60 phút | Học viên làm: bài Nitro dữ liệu bảng | Theo độ khó tăng dần: AutoValue (2/5 sao, metric R²), Code Blue Protocol (3/5), The Golden Card of the Codru (4/5). Mỗi thay đổi một dòng trong log thí nghiệm; chỉ giữ thay đổi làm điểm CV tốt lên; nộp bản ensemble |
| 15 phút | Chiến lược nộp, phân tích lỗi, giao bài | Nộp baseline sớm; giới hạn số lần nộp (IAIO 2024: tối đa 20); tin CV hơn bảng xếp hạng; xem các dòng dự đoán sai nhiều nhất để chọn bước tiếp theo; giới thiệu kiến thức tự học: hàm `run_cv`, lag và rolling |

**Tự học (khoảng 5 giờ)**

- [ ] Viết hàm dùng chung `run_cv(model, X, y, X_test, folds)` trả về dự đoán out-of-fold, dự đoán test trung bình và điểm từng fold; lưu cả hai loại dự đoán ra file (dùng lại ở Buổi 6).
- [ ] Bổ sung bài CO₂: thêm đặc trưng lag và rolling theo từng địa điểm, luôn `shift` trước `rolling` để không dùng thông tin tương lai; so điểm CV theo thời gian trước và sau.
- [ ] Làm bài baseline OJIA (`VAIO-VOAI/OJIA/baseline_credit_score.ipynb`, Nitro "Simulare OJIA 1: Credit Score"): subtask thống kê trên dữ liệu thô, rồi phân loại 3 lớp trên dữ liệu bẩn; chia validation theo `Customer_ID` vì một khách hàng xuất hiện nhiều tháng. Cải thiện bằng đặc trưng tổng hợp theo khách hàng (`groupby().agg()`), LightGBM/CatBoost, ensemble.
- [ ] Kiểm tra thư viện boosting nào chạy được khi đã ngắt mạng; luyện cả phương án chỉ dùng sklearn.
- [ ] Làm tiếp các bài Nitro dữ liệu bảng chưa xong.
- [ ] Bổ sung template: làm sạch dữ liệu, ghép bảng, tạo đặc trưng, boosting, ensemble, stacking.

Nộp trước Buổi 3: notebook OJIA kèm log thí nghiệm, bản nộp đã chọn và lý do, cùng dự đoán out-of-fold và test đã lưu.

## Buổi 3 – Ảnh với PyTorch: huấn luyện an toàn và nhanh

Mục tiêu: tự viết vòng lặp huấn luyện phân loại ảnh có transfer learning, ra file nộp trong 60 phút, phát hiện lỗi trước khi chạy dài, có phương án khi không có GPU.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu, bốn nhóm kỹ thuật, từ vựng học sâu |
| 15 phút | Chữa bài và làm sạch ảnh | Chữa miệng khoảng 5 phút, không có slide: log thí nghiệm OJIA, cách chia theo khách hàng, đặc trưng tổng hợp. Ảnh là mảng số; xử lý ảnh không đồng nhất (đưa về RGB hoặc xám thống nhất, bỏ file hỏng, cùng kích thước); ảnh trùng và nhãn mâu thuẫn |
| 45 phút | Giới thiệu: pipeline ảnh | `Dataset` / `DataLoader`; transforms (resize, normalize, augmentation cơ bản); CNN nhỏ; vòng lặp train/val viết tay; checkpoint tốt nhất lưu cả optimizer; dự đoán test; xuất file nộp |
| 35 phút | Giới thiệu: transfer learning, cài đặt và kiểm tra huấn luyện | Mô hình pretrained của torchvision (resnet18, efficientnet\_b0), đóng băng rồi mở dần; AdamW + weight decay; lịch cosine hoặc OneCycle có warmup; mixed precision (AMP); trích đặc trưng + LogisticRegression; dự phòng CNN nhỏ khi không có trọng số. Kiểm tra trước khi chạy dài: overfit một batch (loss phải về gần 0), dò learning rate, vẽ loss train/val mỗi epoch để thấy overfit/underfit, thử trên tập con trước; bảng gợi ý dấu hiệu nào thì thử kỹ thuật nào |
| 10 phút | Giới thiệu: TTA và ensemble | TTA; trộn mạng fine-tune với mô hình trên đặc trưng; ví dụ từ các bài giải nhất về ảnh |
| 55 phút | Học viên làm: bài Nitro ảnh có bấm giờ | Theo độ khó tăng dần: Brain Anomaly Detection (1/5 sao, ảnh xám nhị phân), Down the Rabbit Hole (2/5, 53 lớp), Gabi's coloring book (4/5, phân cụm ảnh). Bài chưa xong thì tự học. Nếu mạng lớp yếu, dùng bộ CIFAR-10 cắt nhỏ giáo viên chuẩn bị |
| 15 phút | Phân tích lỗi, giao bài | Xem các ảnh đoán sai mà mô hình chắc chắn nhất để chọn bước tiếp theo; sai shape, quên chuyển `device`; quên `model.eval()` và `torch.no_grad()`; normalize khác nhau giữa train và test |

**Tự học (khoảng 5 giờ)**

- [ ] Viết lại vòng lặp huấn luyện có AMP, scheduler và checkpoint từ trí nhớ; mục tiêu dưới 25 phút.
- [ ] Làm trọn bài Digit Recognizer (MNIST) trên Kaggle tới file nộp.
- [ ] Làm các bài Nitro ảnh chưa xong.
- [ ] Luyện phương án không cần GPU: trích đặc trưng bằng CNN pretrained một lần, lưu lại, rồi huấn luyện LogisticRegression hoặc SVM trên đặc trưng đó.
- [ ] Đo thời gian một epoch trên máy sẽ mang đi thi; thử `num_workers`, `pin_memory`; kiểm tra nạp được trọng số resnet18 khi đã ngắt mạng.
- [ ] Bổ sung template ảnh.

Nộp trước Buổi 4: notebook MNIST kèm điểm và thời gian chạy của hai phương án (fine-tune và trích đặc trưng).

## Buổi 4 – Văn bản và âm thanh

Mục tiêu: có baseline phân loại văn bản tiếng Việt chạy trên CPU trong 30 phút, biết khi nào đáng fine-tune Transformer, và đưa được bài âm thanh về dạng phân loại ảnh.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu, ba nhóm kỹ thuật |
| 10 phút | Chữa MNIST | So điểm và thời gian giữa fine-tune và trích đặc trưng |
| 45 phút | Giới thiệu: baseline văn bản | Chuẩn hóa Unicode `unicodedata.normalize("NFC", s)`; xử lý teencode, URL, emoji; `TfidfVectorizer` theo từ và theo ký tự (char n-gram, hữu ích khi không có công cụ tách từ); MultinomialNB, LogisticRegression, LinearSVC; cross-validation; trộn các mô hình; xuất file nộp |
| 30 phút | Giới thiệu: Transformer và vector câu | Fine-tune Transformer khi máy có sẵn mô hình và được phép: tokenizer, độ dài tối đa (văn bản dài thì giữ phần đầu và phần cuối), vài epoch với learning rate nhỏ, loss có trọng số khi lệch lớp; phương án CPU: vector câu + LogisticRegression; ước lượng thời gian trước khi chạy |
| 15 phút | Giới thiệu: âm thanh | Đưa về cùng tần số lấy mẫu, cắt hoặc đệm cùng độ dài, chuẩn hóa âm lượng; chuyển thành ảnh phổ mel bằng torchaudio rồi dùng lại pipeline CNN của Buổi 3 |
| 55 phút | Học viên làm: bài Nitro văn bản có bấm giờ | Theo độ khó tăng dần: Gigel & LLMs (1/5 sao, phân loại văn bản), COVID-19 (2/5, tweet nhiễu nhiều lớp), Hieroglyph Hunter (3/5, vector câu), Digit Tags (5/5, âm thanh). Bài chưa xong thì tự học |
| 20 phút | Chữa lỗi, giao bài | Tokenizer không khớp mô hình; cắt mất nội dung; quên chuẩn hóa test giống train; so điểm trước và sau chuẩn hóa NFC |

**Tự học (khoảng 5 giờ)**

- [ ] Viết lại baseline TF-IDF có chuẩn hóa NFC từ trí nhớ; mục tiêu dưới 15 phút.
- [ ] Làm các bài Nitro văn bản và âm thanh chưa xong (Hieroglyph Hunter, Digit Tags).
- [ ] Trộn TF-IDF tuyến tính với Transformer hoặc vector câu trên bài Gigel & LLMs hoặc COVID-19, so điểm CV.
- [ ] Bổ sung template văn bản và âm thanh.

Nộp trước Buổi 5: notebook bài văn bản kèm điểm CV của từng mô hình và bản trộn.

## Buổi 5 – Tìm kiếm, tác tử và suy luận xác suất

Mục tiêu: chỉ với Python và numpy, học viên tự cài và qua test case ba bài: A\* có lập lại kế hoạch, value iteration ra bảng giá trị và chính sách trên lưới nhỏ, suy luận Bayes/HMM ra xác suất đúng. Giáo viên giới thiệu thuật toán khoảng 95 phút, học viên tự cài 65 phút.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu, bốn họ thuật toán, khác biệt bài thuật toán và bài dự đoán |
| 10 phút | Chữa bài văn bản | So các mô hình, tác dụng của chuẩn hóa NFC |
| 30 phút | Giới thiệu: tìm đường trên lưới | Biểu diễn trạng thái, hành động, chi phí; BFS, truy vết, UCS, A\* với heuristic Manhattan; vật cản mới xuất hiện → lập lại kế hoạch từ vị trí hiện tại; trạng thái trừu tượng (bài đong nước) |
| 20 phút | Học viên làm: Nitro bài 1 Grid-Based Pathfinding | BFS (30 điểm) rồi Dijkstra + truy vết (70 điểm). Gợi ý: ô chi phí 0 làm Manhattan không còn chấp nhận được |
| 25 phút | Giới thiệu: tác tử và học tăng cường | Bandit ε-greedy và UCB; MDP, Bellman, value iteration trên lưới 4×4 biết mô hình; Q-learning trên cùng lưới để so với value iteration; ước lượng mô hình từ log |
| 20 phút | Học viên làm: Nitro bài 3 Markov Maze | MDP 6×6 có trượt; nộp bảng V (chấm MSE) và chính sách (chấm accuracy). Có thể thay bằng bài tự tạo: lưới 4×4 cho sẵn, test sai số V ≤ 0,01 và chính sách trùng đáp án |
| 20 phút | Giới thiệu: đối kháng | Minimax, ghi nhớ, negamax, alpha-beta trên Nim; cần cho Nitro bài 4 và bài tự học tic-tac-toe |
| 20 phút | Giới thiệu: suy luận xác suất | Mạng Bayes nhỏ: suy luận bằng liệt kê và lấy mẫu Monte Carlo; HMM với thuật toán forward cho bài định vị robot trên hành lang |
| 25 phút | Học viên làm: Bayes/HMM có test case tự tạo | Không có bài Bayes/HMM nào trên Nitro (đã đọc 87 đề), nên giáo viên chuẩn bị: so P(truy vấn \| bằng chứng) với đáp án (liệt kê sai số ≤ 0,001, Monte Carlo ≤ 0,02), phân phối vị trí HMM sau mỗi bước |
| 5 phút | Giao bài | Giới thiệu bài Nitro tự học (bài 2 trạng thái trừu tượng, bài 4 Vector War, bài 5 The Stochastic Rift) |

**Tự học (khoảng 5 giờ)**

- [ ] Viết lại A\* từ trí nhớ; mục tiêu dưới 15 phút.
- [ ] Làm Nitro bài 2 (ANPC) và bài 3 (Markov Maze) nếu chưa xong, rồi làm tiếp theo độ khó tăng dần: bài 4 (Vector War), bài 5 (The Stochastic Rift).
- [ ] Tìm kiếm ràng buộc và đối kháng: Sudoku bằng backtracking, N-hậu bằng simulated annealing; minimax có alpha-beta cho tic-tac-toe.
- [ ] Suy diễn theo luật: tự viết forward chaining cho một tập luật nhỏ (ví dụ hệ chẩn đoán lỗi máy tính), in chuỗi suy diễn dẫn tới kết luận.
- [ ] Bổ sung template tìm kiếm, value iteration, Bayes/HMM, minimax.

Nộp trước Buổi 6: code ba bài A\*, value iteration, Bayes/HMM đã qua toàn bộ test case, kèm điểm các bài Nitro đã làm.

## Buổi 6 – Hậu xử lý, chốt mô hình và chiến thuật 5 giờ

Mục tiêu: áp dụng được các kỹ thuật hậu xử lý phổ biến trên dự đoán out-of-fold, chốt cách làm mô hình cuối, và có kế hoạch phân bổ thời gian cho bài 5 giờ.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu buổi học |
| 10 phút | Chữa bài Buổi 5 | Các test case chưa qua |
| 40 phút | Giới thiệu: các kỹ thuật hậu xử lý phổ biến | Đi qua bảng bên dưới; mỗi kỹ thuật nêu ý tưởng, code mẫu ngắn, khi nào dùng và lưu ý; cách so điểm CV trước và sau trên dự đoán out-of-fold |
| 30 phút | Học viên làm: hậu xử lý trên bài Buổi 2 | Dùng dự đoán out-of-fold và test đã lưu của OJIA hoặc AutoValue; áp từng kỹ thuật phù hợp, chỉ giữ kỹ thuật làm CV tốt lên |
| 25 phút | Giới thiệu: chốt mô hình cuối và dùng máy hiệu quả | Trung bình các mô hình theo fold (K-fold cho CNN ở Buổi 7), hoặc huấn luyện lại trên toàn bộ dữ liệu với số vòng lặp lấy từ CV; boosting bản cuối giảm learning rate, tăng số cây; trung bình theo seed; chạy script ở nền; boosting chạy CPU trong lúc GPU huấn luyện CNN |
| 25 phút | Giới thiệu: chiến thuật 5 giờ | Phân bổ thời gian bên dưới; ngân sách thời gian cho mỗi thí nghiệm; khi nào dừng tối ưu; đọc kỹ metric và định dạng file nộp trước khi viết code; nếu được chọn 2 bản cuối: một bản CV tốt nhất, một bản ensemble |
| 45 phút | Thi rút gọn, giao bài | 35 phút làm một bài dự đoán nhỏ từ đầu đến file nộp, 10 phút chữa và giao bài |

### Các kỹ thuật hậu xử lý phổ biến

Nguyên tắc chung: mọi tham số hậu xử lý (ngưỡng, hệ số, mô hình hiệu chỉnh) đều chọn trên dự đoán out-of-fold, không chọn theo bảng xếp hạng.

| Kỹ thuật | Cách làm | Dùng khi | Lưu ý |
| --- | --- | --- | --- |
| Đảo biến đổi nhãn | Áp lại `expm1`, nhân lại hệ số chuẩn hóa | Đã huấn luyện trên nhãn biến đổi (log, chuẩn hóa) | Lỗi hay gặp nhất, kiểm tra trước mọi lần nộp |
| Cắt về miền hợp lệ | `np.clip` theo miền của đề hoặc min–max của train | Hồi quy có giới hạn (không âm, phần trăm), xác suất | Với log loss, cắt xác suất về [1e-6, 1 − 1e-6] |
| Làm tròn, đưa về mức gần nhất | Làm tròn số nguyên, hoặc gán về giá trị gần nhất trong tập nhãn của train | Nhãn là số đếm hoặc thang điểm | Chỉ làm khi metric có lợi; với RMSE, làm tròn có thể giảm điểm |
| Chọn ngưỡng nhị phân | Quét ngưỡng 0,05–0,95 trên out-of-fold, lấy ngưỡng tối ưu metric | F1, accuracy, MCC | Không cần với AUC (AUC không phụ thuộc ngưỡng) |
| Ngưỡng hoặc trọng số riêng từng lớp | Tối ưu từng lớp lần lượt (coordinate search) trên out-of-fold | Macro-F1, đa lớp lệch nhãn | Dễ overfit khi lớp ít mẫu, nên làm trên nhiều fold |
| Quy tắc theo chi phí kỳ vọng | Với ma trận chi phí C, chọn lớp j có tổng p(i) × C(i, j) nhỏ nhất | Đề cho chi phí sai khác nhau giữa các loại lỗi | Cần xác suất đã hiệu chỉnh tốt |
| Hiệu chỉnh xác suất | Platt scaling (`LogisticRegression`) hoặc isotonic (`IsotonicRegression`) fit trên out-of-fold | Đề chấm log loss, hoặc trước quy tắc chi phí | Isotonic cần nhiều dữ liệu; ít dữ liệu dùng Platt |
| Điều chỉnh theo tỷ lệ lớp ở test | Nhân xác suất từng lớp với tỷ lệ (test ước lượng / train), rồi chuẩn hóa tổng bằng 1 | Biết hoặc nghi phân phối nhãn ở test khác train | Chỉ dùng khi có căn cứ về tỷ lệ ở test |
| Trộn dự đoán | Trung bình có trọng số (trọng số tối ưu trên out-of-fold) hoặc trung bình theo thứ hạng | Có nhiều mô hình | Trung bình theo thứ hạng hợp với AUC, không hợp với log loss |
| TTA | Dự đoán trên ảnh gốc, ảnh lật, ảnh cắt nhẹ rồi lấy trung bình | Ảnh | Chỉ dùng phép biến đổi không làm đổi nhãn |
| Ràng buộc theo đề | Xác suất các lớp cộng bằng 1; đa nhãn chọn top-k; làm mượt dự đoán theo thời gian; các dòng cùng nhóm nhận cùng nhãn nếu đề quy định | Tùy đề | Đọc kỹ mô tả đề và metric |
| Kiểm tra file nộp | Theo checklist Buổi 1: đủ số dòng, đúng thứ tự id, đúng tên cột, đúng kiểu, không có NaN hay vô hạn | Trước mọi lần nộp | Mở lại file vừa ghi để kiểm tra |

**Phân bổ thời gian gợi ý cho bài 5 giờ**

1. 0:00–0:20 — Đọc đề, metric, định dạng nộp; xem nhanh dữ liệu.
2. 0:20–1:00 — Baseline đơn giản, nộp lần đầu để có bản an toàn.
3. 1:00–3:30 — Cải thiện từng bước, ghi log thí nghiệm, nộp khi CV tốt lên rõ.
4. 3:30–4:30 — Ensemble, hậu xử lý, chọn bản cuối.
5. 4:30–5:00 — Kiểm tra file và nộp bản cuối; không thử ý tưởng mới.

**Tự học (khoảng 4 giờ)**

- [ ] Viết thư viện hậu xử lý cá nhân gồm các hàm: `clip_pred`, `snap_to_levels`, `find_threshold`, `find_class_thresholds`, `cost_decision`, `calibrate`, `rank_average`.
- [ ] Hoàn thiện bộ template (bảng, ảnh, văn bản, âm thanh, tìm kiếm, hậu xử lý, xuất file nộp) và gõ lại mỗi phần một lần.

Nộp trước Buổi 7: thư viện hậu xử lý, kèm bảng điểm CV trước và sau khi áp từng kỹ thuật trên bài Buổi 2.

## Buổi 7 – Kỹ thuật nâng cao để tăng điểm

Mục tiêu: nhìn kết quả validation, học viên nêu được mô hình đang vướng ở đâu và chọn được một hoặc hai kỹ thuật phù hợp; đọc hiểu và sửa được code mẫu của từng kỹ thuật.

Buổi này chỉ giới thiệu lý thuyết và code mẫu, không chạy code trên lớp. Mỗi kỹ thuật một slide: ý tưởng, ví dụ tính bằng số nhỏ, đoạn code ngắn, khi nào dùng, lỗi hay gặp. Học viên tự thử ở phần tự học.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu; chỉ dùng kỹ thuật nâng cao khi đã có baseline nộp được và cách chia validation đáng tin |
| 10 phút | Chữa bài Buổi 6 | Kỹ thuật hậu xử lý nào làm CV tốt lên, kỹ thuật nào không |
| 15 phút | Giới thiệu: chọn kỹ thuật theo triệu chứng | Bảng "Triệu chứng" bên dưới; mỗi lần thử một kỹ thuật, so với mức dao động giữa các fold hoặc seed |
| 30 phút | Giới thiệu: xử lý dữ liệu | Nhóm 1 |
| 35 phút | Giới thiệu: mô hình | Nhóm 2 |
| 45 phút | Giới thiệu: huấn luyện | Nhóm 3 |
| 25 phút | Giới thiệu: hậu xử lý | Nhóm 4, chỉ gồm phần chưa có ở Buổi 6 |
| 10 phút | Hỏi đáp trên giấy | Giáo viên đưa 3–4 tình huống (đường loss, bảng F1 từng lớp, metric của đề); học viên chọn kỹ thuật và nêu lý do, không viết code |
| 5 phút | Giao bài | Bài tự học và đề thi thử |

### Triệu chứng và kỹ thuật nên thử

| Quan sát | Thử trước | Thử sau |
| --- | --- | --- |
| Loss tập học giảm, validation tăng lại (overfit) | RandomErasing, TrivialAugment; label smoothing | MixUp/CutMix, EMA |
| Cả hai loss đều cao (underfit) | Bớt augmentation và điều chuẩn, tăng kích thước ảnh, mạng lớn hơn | Thêm epoch |
| Lớp hiếm có F1 thấp | Trọng số lớp, hoặc ngưỡng riêng từng lớp (Buổi 6) | Sampler cân bằng, focal loss |
| Metric là MAE, hoặc nhãn có ngoại lai | Boosting với loss MAE hoặc Huber | Cắt đặc trưng theo phân vị (mô hình tuyến tính, MLP) |
| Metric là log loss, xác suất quá tự tin | Temperature scaling | Label smoothing |
| Điểm đổi nhiều khi đổi seed | Trung bình theo seed, K-fold | EMA |
| Loss nhảy mạnh hoặc ra `nan` | Giảm learning rate, gradient clipping | Warmup dài hơn |
| GPU hết bộ nhớ | Giảm batch kèm gradient accumulation, AMP | Giảm kích thước ảnh |

### Nhóm 1 – Xử lý dữ liệu

| Kỹ thuật | Ý tưởng và code mẫu | Dùng khi | Lỗi hay gặp |
| --- | --- | --- | --- |
| Cắt ngoại lai theo phân vị | `lo, hi = X_hoc[c].quantile([0.01, 0.99])` rồi `X[c].clip(lo, hi)` | Mô hình tuyến tính, SVM, MLP, K-means | Tính phân vị trên cả validation hoặc test; mô hình cây ít khi cần |
| Đưa phân phối về dạng dễ học | `RobustScaler()`, `PowerTransformer()`, `QuantileTransformer(output_distribution="normal")` trong `Pipeline` | Cột lệch mạnh, mô hình tuyến tính hoặc MLP | Fit ngoài fold |
| Mã hóa chu kỳ | `np.sin(2*np.pi*thang/12)` và `np.cos(2*np.pi*thang/12)`: tháng 12 nằm cạnh tháng 1 | Giờ, thứ, tháng, góc với mô hình tuyến tính hoặc MLP | Chỉ tạo một trong hai cột; chia sai chu kỳ |
| Chia khoảng (binning) | `KBinsDiscretizer(n_bins=10, strategy="quantile")` trong `Pipeline` | Quan hệ không thẳng với mô hình tuyến tính; làm khóa cho `groupby` | Lấy mốc chia riêng cho test |
| Cột ngẫu nhiên làm mốc chọn đặc trưng | Thêm `rng.normal(size=len(X))`, tính permutation importance, thử bỏ các cột đứng dưới cột này | Rất nhiều cột | Bỏ nhiều cột một lần mà không đo lại CV |
| Tìm nhãn nghi sai | Lấy xác suất out-of-fold của lớp đúng, xem các dòng thấp nhất: `oof[np.arange(len(y)), y].argsort()[:50]` | Nhãn gán tay, nhiễu | Bỏ cả mẫu khó nhưng đúng; bỏ dòng ở validation nên điểm đẹp giả |
| Augmentation mạnh cho ảnh | `T.TrivialAugmentWide()` trước `ToTensor`; `T.RandomErasing(p=0.25)` sau `Normalize` | Ít ảnh, overfit | Phép biến đổi làm đổi nhãn (chữ số, ảnh phân biệt theo màu); dùng cho cả validation |

### Nhóm 2 – Mô hình

| Kỹ thuật | Ý tưởng và code mẫu | Dùng khi | Lỗi hay gặp |
| --- | --- | --- | --- |
| Loss của boosting theo metric | LightGBM `objective="mae"`, `"huber"`, `"poisson"`; XGBoost `"reg:absoluteerror"`; sklearn `loss="absolute_error"` | Metric là MAE; nhãn có ngoại lai; nhãn là số đếm | Đề chấm RMSE mà dùng MAE: mô hình học trung vị thay vì trung bình |
| Trọng số lớp cho boosting | `class_weight="balanced"` (LightGBM, sklearn); `scale_pos_weight` (hai lớp); `sample_weight` (XGBoost nhiều lớp) | Macro-F1, lớp lệch | Xác suất bị lệch, không hợp log loss; dùng xong phải chọn lại ngưỡng |
| K-fold cho CNN và Transformer | Mỗi fold một mô hình mới và một file `best_{k}.pt`; gom xác suất validation thành out-of-fold; test lấy trung bình K mô hình | Còn thời gian chạy, cần out-of-fold để chọn ngưỡng và trộn | Dùng tiếp mô hình của fold trước; quên tạo lại optimizer và scheduler |
| Trung bình theo seed | Cùng cấu hình, 3–5 seed, lấy trung bình dự đoán | MLP, CNN, Transformer, boosting có lấy mẫu | Chọn seed có điểm cao nhất thay vì lấy trung bình |
| Tăng kích thước ảnh ở cuối | Huấn luyện ở 128, rồi fine-tune vài epoch ở 224 với learning rate nhỏ | Chi tiết nhỏ quyết định nhãn | Quên đổi kích thước ở transform của test; batch cũ không còn vừa bộ nhớ |
| Learning rate giảm dần theo tầng | Tầng cách đầu ra $d$ bước dùng `lr * 0.9**d`, đặt bằng nhóm tham số của AdamW | Fine-tune Transformer trên ít dữ liệu | Bỏ sót tham số ngoài các nhóm nên chúng không được học |
| Tự động chỉnh tham số | Optuna: `study.optimize(f, timeout=900)`; máy không có Optuna thì `RandomizedSearchCV` | Đặc trưng đã ổn, còn dư thời gian | Chỉnh trước khi làm đặc trưng; thử quá nhiều nên khớp vào chính CV |

### Nhóm 3 – Huấn luyện

| Kỹ thuật | Ý tưởng và code mẫu | Dùng khi | Lỗi hay gặp |
| --- | --- | --- | --- |
| Label smoothing | `nn.CrossEntropyLoss(label_smoothing=0.1)`: với 10 lớp, nhãn đúng thành 0,91, mỗi lớp còn lại 0,01 | Overfit, nhãn có nhiễu | So loss với lần chạy không dùng smoothing; phải so bằng metric |
| MixUp | `x = lam*x + (1-lam)*x[perm]`; `loss = lam*CE(out, y) + (1-lam)*CE(out, y[perm])`; `lam` lấy từ phân phối Beta(0,2; 0,2) | Overfit, huấn luyện nhiều epoch | Trộn cả validation; dùng accuracy trên tập học để kết luận underfit |
| CutMix | Dán một ô chữ nhật của ảnh khác vào; `lam` là tỷ lệ diện tích còn lại của ảnh gốc | Như MixUp, vật chiếm phần lớn ảnh | Không tính lại `lam` khi ô bị cắt ở mép; vật nhỏ bị che mất mà nhãn vẫn giữ |
| Ba cách xử lý lớp lệch | Weighted CE (Buổi 3); `WeightedRandomSampler` với trọng số 1/số mẫu của lớp; focal loss `(1-p)**gamma * CE` | Lớp hiếm, macro-F1 | Dùng chồng weighted CE với sampler cân bằng; để `shuffle=True` cùng sampler |
| Gradient clipping | `clip_grad_norm_(model.parameters(), 1.0)` giữa `backward` và `step` | Transformer, loss nhảy mạnh | Có AMP mà quên `scaler.unscale_(opt)` trước khi cắt |
| Gradient accumulation | Chia loss cho `n`, gọi `step` và `zero_grad` sau mỗi `n` batch | Bộ nhớ chỉ vừa batch nhỏ | Quên chia loss; không giảm số bước của scheduler; BatchNorm vẫn chỉ thấy batch nhỏ |
| EMA trọng số | `ema = 0.999*ema + 0.001*w` sau mỗi bước, dự đoán bằng bản EMA; có sẵn `AveragedModel` trong `torch.optim.swa_utils` | Điểm validation dao động giữa các epoch | Hệ số quá gần 1 khi huấn luyện ít bước; quên cập nhật thống kê BatchNorm |
| Early stopping cho mạng | Đếm số epoch liên tiếp không tốt hơn, đủ `kien_nhan` thì dừng, dùng lại `best.pt` | Không biết trước số epoch | Dùng cùng OneCycle hoặc cosine: dừng giữa lịch khi learning rate còn cao |
| Pseudo-labeling | Thêm dòng test có xác suất trên 0,95 vào phần học, huấn luyện lại | Test lớn, mô hình đã tốt, thể lệ cho phép | Nhãn giả sai bị học lại; đưa dòng có nhãn giả vào validation |

### Nhóm 4 – Hậu xử lý

Các kỹ thuật cơ bản (đảo log, clip, ngưỡng, hiệu chỉnh, trộn) đã có ở Buổi 6. Buổi này thêm:

| Kỹ thuật | Ý tưởng và code mẫu | Dùng khi | Lỗi hay gặp |
| --- | --- | --- | --- |
| TTA nhiều phép biến đổi | Trung bình ảnh gốc, ảnh lật, vài vị trí cắt hoặc hai kích thước; ảnh gốc có thể nhận trọng số lớn hơn | Còn thời gian dự đoán | Phép biến đổi mô hình chưa gặp khi học; không so với bản không TTA |
| Temperature scaling | `softmax(z / T)`, chọn một số `T` làm log loss trên out-of-fold nhỏ nhất | Đề chấm log loss, mạng quá tự tin | Mong accuracy thay đổi: chia cho `T` không đổi lớp được chọn của một mô hình |
| Ngưỡng ổn định | Chọn ngưỡng trên K-1 fold, chấm ở fold còn lại; nộp bằng trung bình các ngưỡng | Ít mẫu, ngưỡng đổi nhiều giữa các fold | Báo điểm trên chính dữ liệu dùng để chọn ngưỡng |
| Điểm cắt cho nhãn có thứ bậc | Học như hồi quy, rồi tìm các mốc cắt bằng `minimize(..., method="Nelder-Mead")` trên out-of-fold | Mức độ 0–4, thang điểm; metric QWK hoặc accuracy | Làm tròn mặc định ở 0,5 khi lớp lệch |
| Chọn ensemble tham lam | Bắt đầu từ mô hình tốt nhất; mỗi bước thêm mô hình (được lặp lại) làm metric out-of-fold tốt nhất, dừng khi không tăng | Nhiều mô hình, metric dạng bậc như F1 | Quá nhiều ứng viên trên ít dữ liệu nên khớp vào out-of-fold |

### Những cặp không nên dùng chồng

- Trọng số lớp, sampler cân bằng và focal loss cùng giải quyết lớp lệch: thử từng cách, đừng bật cả ba.
- Label smoothing, MixUp và CutMix cùng làm mềm nhãn: bật thêm từng cái, dừng khi loss tập học còn quá cao.
- Đã dùng trọng số lớp thì phải chọn lại ngưỡng; ngưỡng cũ không còn đúng.

**Tự học (khoảng 8 giờ, gồm thi thử)**

- [ ] Chọn hai kỹ thuật theo bảng "Triệu chứng" cho một bài đã làm ở Buổi 2, 3 hoặc 4. Thử từng kỹ thuật, ghi vào log điểm trước, điểm sau và mức dao động giữa các fold hoặc seed; chỉ giữ khi mức tăng lớn hơn dao động.
- [ ] Thêm vào template ảnh: label smoothing, MixUp, gradient clipping, K-fold. Mỗi phần có công tắc bật/tắt.
- [ ] Thi thử 5 giờ trên đề chưa làm, đúng điều kiện thi (ngắt internet, tắt AI, giới hạn số lần nộp), ít nhất 3 ngày trước ngày thi. Đề gồm hai phần:
  - Phần A (khoảng 3,5 giờ): bài dự đoán trên dữ liệu bảng hoặc ảnh, nộp file, chấm theo metric; kèm báo cáo ngắn về sai số theo nhóm và các bước hậu xử lý đã dùng.
  - Phần B (khoảng 1,5 giờ): cài đặt thuật toán tìm kiếm, lập kế hoạch hoặc suy luận xác suất, chấm bằng test case.
- [ ] Viết một trang rút kinh nghiệm: mất thời gian ở bước nào, lỗi nào lặp lại, bản nộp cuối chọn đúng hay sai.

## Đọc thêm

Các nội dung dưới đây có trong syllabus nhưng ít khả năng quyết định điểm bài 5 giờ, nên không dạy trong buổi. Học viên đọc và thử khi còn thời gian, ưu tiên từ trên xuống.

| Nhóm | Nội dung | Khi nào cần |
| --- | --- | --- |
| Mô hình bổ sung | SVM kernel (chỉnh `C`, `gamma`; `Nystroem` khi dữ liệu lớn), MLP bằng PyTorch có embedding cho cột phân loại, kNN, Gaussian process | Dữ liệu nhỏ, cần thêm mô hình khác loại cho ensemble |
| Kiểm tra dữ liệu | Dòng trùng giữa train và test, cột vô tình chứa đáp án | Trước khi tối ưu; hỏi thể lệ có cho phép khai thác không |
| Học không giám sát mở rộng | GMM/EM, DBSCAN, t-SNE/UMAP để trực quan hóa, autoencoder để phát hiện bất thường | Đề không có nhãn hoặc tìm điểm bất thường |
| Giải thích mô hình | SHAP, LIME | Đề yêu cầu giải thích dự đoán |
| Dạng bài đặc biệt | Hệ gợi ý (matrix factorization); đặc trưng đồ thị (bậc của đỉnh, PageRank với networkx) | Dữ liệu người dùng–sản phẩm, dữ liệu quan hệ |
| Thị giác mở rộng | Phân đoạn và phát hiện vật thể (DeepLabV3, Faster R-CNN, tính IoU), optical flow, mô hình sinh/GAN, CLIP cho ảnh + văn bản | Đề ảnh không phải phân loại, hoặc có cả ảnh lẫn văn bản |
| NLP mở rộng | N-gram và smoothing, gán nhãn từ loại bằng HMM/Viterbi, trích xuất thực thể (NER), truy hồi theo vector space | Đề gán nhãn chuỗi hoặc truy hồi văn bản |
| Tìm kiếm và tác tử mở rộng | Beam search, giải thuật di truyền, tabu, expectimax, MCTS, policy gradient (REINFORCE), cân bằng Nash đơn giản | Bài cài đặt thuật toán chấm bằng test case |
| Robotics | Hệ toạ độ và phép quay, lọc hạt (particle filter) để định vị, lập đường đi bằng RRT, điều khiển PID | Bài định vị hoặc điều hướng |

**Ngoài phạm vi thực hành** (ôn cùng khóa lý thuyết nếu cần): Turing test, lịch sử và triết học AI; VC dimension, generalization bounds, neural tangent kernel; resolution, description logics, ontology, semantic web, Prolog/ASP; PDDL, GraphPlan, partial-order planning; văn phạm, CYK, PCFG; động học robot, tương tác người–robot; quyền riêng tư và differential privacy.

## Chuẩn bị môi trường và ngày thi

Máy thi phải chạy được toàn bộ template khi đã ngắt mạng; kiểm tra việc này ngay sau Buổi 2.

**Môi trường offline**

- [ ] Cài Python và các thư viện: numpy, pandas, scikit-learn, lightgbm, xgboost, catboost, torch, torchvision, torchaudio, gymnasium, matplotlib; thêm transformers và shap nếu được phép.
- [ ] Tải sẵn trọng số pretrained (ảnh, văn bản) nếu ban tổ chức cho phép.
- [ ] Ngắt mạng, chạy lại từng template từ đầu đến kết quả cuối.

**Câu hỏi cần hỏi ban tổ chức**

- [ ] Danh sách thư viện được dùng và phiên bản.
- [ ] Có được mang code hoặc ghi chép chuẩn bị sẵn không?
- [ ] Có được dùng mô hình pretrained không, và phải tải trước hay ban tổ chức cung cấp?
- [ ] Có GPU không, hay chỉ dùng máy cá nhân?
- [ ] Metric, định dạng file nộp, giới hạn số lần nộp và cách chọn bản tính điểm.

**Ngày thi**

- [ ] Laptop, sạc, chuột; pin đầy.
- [ ] Tắt cập nhật hệ điều hành và mọi extension AI trong IDE.
- [ ] Thư mục bài làm sạch, template (nếu được mang) để sẵn.
- [ ] Bám theo lịch 5 bước ở Buổi 6; nộp baseline trong giờ đầu.

**Nguồn bài luyện**

| Bài | Loại | Dùng ở |
| --- | --- | --- |
| CO₂ Prediction, Financial Inclusion, Yield Estimation ([iaio.vn](https://iaio.vn/vi/resources/)) | Dữ liệu bảng, đánh giá theo nhóm | Buổi 1 (dữ liệu trong `Buoi01/data`), tự học Buổi 2 |
| Bài Nitro dữ liệu bảng: AutoValue, Code Blue Protocol, The Golden Card of the Codru ([judge.nitro-ai.org](https://judge.nitro-ai.org)) | Dữ liệu bảng | Buổi 2 |
| Simulare OJIA 1: Credit Score (Nitro, ROAI 2025) | Dữ liệu bảng bẩn, chia theo nhóm khách hàng | Tự học Buổi 2, hậu xử lý Buổi 6 |
| Kaggle Playground Series | Dữ liệu bảng | Luyện thêm sau Buổi 2 |
| Bài Nitro ảnh: Brain Anomaly Detection, Down the Rabbit Hole, Gabi's coloring book | Ảnh, phân cụm ảnh | Buổi 3 |
| Kaggle Digit Recognizer (MNIST), một phần CIFAR-10 | Ảnh | Buổi 3 |
| Bài Nitro văn bản và âm thanh: Gigel & LLMs, COVID-19 tweets, Hieroglyph Hunter, Digit Tags | Văn bản, vector câu, âm thanh | Buổi 4 |
| 5 bài Nitro thuật toán: Grid-Based Pathfinding, ANPC, Markov Maze, Vector War, The Stochastic Rift | Tìm kiếm, RL, đối kháng | Buổi 5 |
| Bài Bayes/HMM giáo viên tự tạo; Sudoku, N-hậu, tic-tac-toe, tập luật chẩn đoán | Suy luận xác suất, ràng buộc, đối kháng, suy diễn logic | Buổi 5 |
| Đề thi rút gọn và đề thi thử hai phần chưa công bố trước | Dự đoán + cài đặt thuật toán | Buổi 6 (rút gọn) và sau Buổi 7 (thi thử) |
