# Khung ôn thực hành VAIO chung kết – 4 buổi online

Dec 13, 2026 · cập nhật 16/12/2026 · @Luyện

## Mục tiêu và cách tổ chức

Sau 4 buổi online (mỗi buổi 3 giờ) và khoảng 5 giờ tự học giữa các buổi, học viên tự viết được trọn quy trình từ dữ liệu thô đến file nộp cho dữ liệu bảng, ảnh và văn bản, rồi làm một bài thi thử 5 giờ đúng điều kiện chung kết. Khóa chỉ có thực hành, không dạy lý thuyết.

**Đã có trong repo:** slides, ghi chú giáo viên (`gv/Ghi_chu_giang_day_BuoiXX.md`) và dữ liệu cho cả 4 buổi trong `VAIO-VOAI/Buoi01…Buoi04`; notebook học viên/giáo viên và công cụ chấm cho Buổi 1; bài baseline OJIA trong `VAIO-VOAI/OJIA`. Lịch từng buổi dưới đây khớp với ghi chú giáo viên; nếu hai nơi lệch nhau thì ghi chú giáo viên là bản đúng.

**Phạm vi:** syllabus IAIO (29/10/2026) cho phép bài Thực hành dùng phương pháp từ cả 12 chương. Khung vì thế gồm học máy trên bảng, ảnh, văn bản, âm thanh; học không giám sát; tìm kiếm, lập kế hoạch, tác tử, suy luận logic và xác suất; đánh giá công bằng. Chung kết VAIO (theo CodeLab) chấm file dự đoán, nên Buổi 1–3 ưu tiên quy trình nộp dự đoán, còn Buổi 4 luyện cài đặt thuật toán.

**Điều kiện thi giả định** (theo [bài tổng hợp của CodeLab](https://codelab.pro.vn/blog/vaio-iaio-olympic-tri-tue-nhan-tao), chưa phải văn bản thể lệ gốc): thi 5 giờ trên máy cá nhân, không internet trừ cổng nộp bài, cấm công cụ AI sinh mã, chấm dự đoán trên tập test ẩn. Vòng thực hành IAIO 2024 cũng kéo dài 5 giờ, dùng Python và cho [tối đa 20 lần nộp](https://iaio-official.org/competition/).

**Lịch:** mỗi tuần một buổi; buổi 4 nên cách ngày thi 10/01/2027 ít nhất một tuần để còn thời gian thi thử.

**Khung một buổi 3 giờ:**

| Thời lượng | Hoạt động |
| --- | --- |
| 5–15 phút | Mục tiêu buổi học; chữa bài tự học, so điểm validation |
| 60–110 phút | Giáo viên live-code trên dữ liệu thật |
| 45–70 phút | Học viên làm bài có bấm giờ, tắt AI và internet |
| 15–20 phút | Chữa lỗi, chốt đoạn code mẫu cho bộ template, giao bài tự học |

**Bài luyện trên lớp:** Buổi 1 dùng dữ liệu của IAIO (Yield Estimation). Buổi 2–4 dùng bài trên [Nitro AI Judge](https://judge.nitro-ai.org) (cuộc thi đã kết thúc, chế độ "Solve Tasks", mỗi buổi 5 bài xếp từ dễ đến khó, danh sách và đường dẫn nằm trong ghi chú giáo viên). Học viên cần tự đăng ký tài khoản trước Buổi 2 vì nút tải dữ liệu yêu cầu đăng nhập. Slide chỉ nêu kỹ thuật, không hướng dẫn giải; giáo viên gợi ý bằng câu hỏi.

**Quy tắc chung:** tắt Copilot và mọi trợ lý AI trong cả giờ học lẫn giờ tự học. Mỗi học viên tự xây dần một bộ template cá nhân (dữ liệu bảng, ảnh, văn bản, xuất file nộp). Nếu ban tổ chức không cho mang code chuẩn bị sẵn, học viên phải gõ lại được mỗi template trong 15–25 phút.

## Buổi 1 – Dữ liệu bảng: từ dữ liệu thô đến file nộp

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

## Buổi 2 – Dữ liệu bảng nâng cao, học không giám sát, văn bản cơ bản

Mục tiêu: cải thiện rõ so với baseline Buổi 1, dùng phân cụm và giảm chiều làm đặc trưng, giải thích được mô hình, có baseline văn bản TF-IDF và biết chọn bản nộp theo validation.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu, bốn nhóm kỹ thuật |
| 15 phút | Chữa CO₂ và bảng sai số theo nhóm | Vì sao chia ngẫu nhiên cho điểm validation đẹp hơn điểm thật, và vì sao chọn cách chia theo cách đề tách test; đọc bảng recall/F1 và số mẫu từng nhóm: nhóm nào kém, chênh lệch có đáng tin khi nhóm ít mẫu không |
| 40 phút | Live-code: boosting, tạo đặc trưng, ensemble, permutation importance | LightGBM / XGBoost / CatBoost (tùy môi trường), dự phòng `HistGradientBoosting`; early stopping; đặc trưng tỷ lệ, tương tác, thống kê theo nhóm; target encoding trong từng fold; ensemble theo dự đoán out-of-fold |
| 30 phút | Live-code: K-means + PCA làm đặc trưng | Đặt `StandardScaler`, `PCA`, `KMeans` trong `Pipeline` để chúng chỉ fit trên phần train của từng fold, tránh rò rỉ dữ liệu; thêm khoảng cách tới tâm cụm làm đặc trưng; chọn số thành phần theo phương sai giải thích; so điểm CV có và không có đặc trưng mới; permutation importance để xem đặc trưng nào có ích |
| 30 phút | Live-code: baseline văn bản | `TfidfVectorizer` theo từ và theo ký tự (char n-gram, hữu ích cho tiếng Việt khi không có công cụ tách từ); LogisticRegression / LinearSVC; dùng chung hàm cross-validation |
| 50 phút | Học viên làm: bài Nitro (bài 1–2, ai xong làm bài 3) | Bài 1 phân loại văn bản (Gigel & LLMs), bài 2 dữ liệu bảng (AutoValue, metric R²), bài 3 tweet nhiễu nhiều lớp (COVID-19); bài 4–5 (Code Blue Protocol, The Golden Card of the Codru) làm thêm hoặc tự học. Mỗi thay đổi một dòng trong log thí nghiệm; chỉ giữ thay đổi làm điểm CV tốt lên |
| 15 phút | Chiến lược nộp, giao bài | Nộp baseline sớm; giới hạn số lần nộp (IAIO 2024: tối đa 20); tin CV hơn bảng xếp hạng; chọn bản cuối |

**Tự học (khoảng 5 giờ)**

- [ ] Viết hàm dùng chung `run_cv(model, X, y, X_test, folds)` trả về dự đoán out-of-fold, dự đoán test trung bình và điểm từng fold.
- [ ] Thi mini 2 giờ trên một bài dữ liệu bảng của Kaggle Playground Series, tự giới hạn 5 lần nộp; ghi log thí nghiệm đầy đủ.
- [ ] Notebook phân cụm trên dữ liệu không nhãn (ví dụ dữ liệu khách hàng): chọn k bằng elbow và silhouette, vẽ các cụm trên PCA 2 chiều, mô tả đặc điểm từng cụm. Tùy chọn: so với GMM và DBSCAN.
- [ ] Viết lại baseline văn bản TF-IDF từ trí nhớ trên một bộ nhỏ; mục tiêu dưới 15 phút.
- [ ] Kiểm tra thư viện boosting nào chạy được khi đã ngắt mạng; luyện cả phương án chỉ dùng sklearn.
- [ ] Làm tiếp các bài Nitro của Buổi 2 chưa xong (bài 4–5 cho học viên khá).
- [ ] Bổ sung vào template: tạo đặc trưng, boosting, ensemble, phân cụm/PCA, văn bản TF-IDF.

Nộp trước Buổi 3: log thí nghiệm bài mini kèm bản nộp đã chọn và lý do, cùng notebook phân cụm.

## Buổi 3 – Học sâu: ảnh, văn bản và âm thanh

Mục tiêu: tự viết một vòng lặp huấn luyện PyTorch dùng được cho ảnh, văn bản và âm thanh, ra file nộp trong 60 phút, có phương án khi không có GPU.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu, bốn nhóm kỹ thuật, từ vựng học sâu |
| 15 phút | Chữa bài | Log thí nghiệm, notebook phân cụm |
| 45 phút | Live-code: pipeline ảnh | `Dataset` / `DataLoader`; transforms (resize, normalize, augmentation cơ bản); CNN nhỏ; vòng lặp train/val viết tay; lưu checkpoint tốt nhất; dự đoán test; xuất file nộp |
| 20 phút | Live-code: transfer learning | Mô hình pretrained của torchvision (resnet18, efficientnet\_b0); đóng băng rồi mở dần; trích đặc trưng + LogisticRegression; TTA; dự phòng CNN nhỏ tự thiết kế khi không có trọng số |
| 20 phút | Live-code: Transformer cho văn bản | Tokenizer, độ dài tối đa, vài epoch với learning rate nhỏ, vector câu; chỉ khi máy có sẵn mô hình và được phép; ước lượng thời gian trước khi chạy |
| 10 phút | Âm thanh (trình bày, không live-code) | Waveform, resample, ảnh phổ mel; việc luyện làm ở phần tự học |
| 45 phút | Học viên làm: bài Nitro có bấm giờ | Bài 1 Brain Anomaly Detection (ảnh xám nhị phân), ai xong làm bài 2 Down the Rabbit Hole (53 lớp). Bài 3 Hieroglyph Hunter (vector câu), bài 4 Gabi's coloring book (phân cụm ảnh), bài 5 Digit Tags (âm thanh) dành cho học viên khá hoặc tự học. Nếu mạng lớp yếu, dùng bộ CIFAR-10 cắt nhỏ giáo viên chuẩn bị |
| 20 phút | Chữa lỗi, giao bài | Sai shape, quên chuyển `device`; quên `model.eval()` và `torch.no_grad()`; normalize khác nhau giữa train và test; thử trên tập con trước khi chạy đủ |

**Tự học (khoảng 5 giờ)**

- [ ] Viết lại vòng lặp huấn luyện từ trí nhớ; mục tiêu dưới 25 phút.
- [ ] Làm trọn bài Digit Recognizer (MNIST) trên Kaggle tới file nộp.
- [ ] Làm các bài Nitro của Buổi 3 chưa xong (bài 3–5).
- [ ] Luyện phương án không cần GPU: trích đặc trưng bằng CNN pretrained rồi huấn luyện LogisticRegression trên đặc trưng đó.
- [ ] Phân đoạn và phát hiện vật thể: chạy một mô hình có sẵn của torchvision (DeepLabV3 hoặc Faster R-CNN) trên vài ảnh, đọc đầu ra (mask, bounding box) và tự tính IoU.
- [ ] Âm thanh: chuyển file âm thanh thành mel-spectrogram bằng torchaudio, rồi phân loại bằng CNN như với ảnh.
- [ ] Đo thời gian một epoch trên máy sẽ mang đi thi để biết trong 5 giờ chạy được bao nhiêu epoch, và nạp được trọng số resnet18 khi đã ngắt mạng.
- [ ] Bổ sung template ảnh, văn bản (Transformer) và âm thanh.

Nộp trước Buổi 4: notebook MNIST kèm điểm và thời gian chạy của hai phương án (fine-tune và trích đặc trưng).

## Buổi 4 – Tìm kiếm, lập kế hoạch, tác tử, suy luận và chiến thuật 5 giờ

Mục tiêu: chỉ với Python và numpy, học viên tự cài và qua test case ba bài: A\* có lập lại kế hoạch, value iteration ra bảng giá trị và chính sách trên lưới nhỏ, suy luận Bayes/HMM ra xác suất đúng; chốt cách phân bổ 5 giờ. Giáo viên làm mẫu khoảng 90 phút, học viên tự làm 40 phút trên bài Nitro; phần suy luận xác suất chỉ có live-code.

| Thời lượng | Hoạt động | Nội dung |
| --- | --- | --- |
| 5 phút | Mở đầu | Mục tiêu, bốn họ thuật toán, khác biệt bài thuật toán và bài dự đoán |
| 10 phút | Chữa MNIST | So điểm và thời gian giữa fine-tune và trích đặc trưng |
| 30 phút | Live-code: tìm đường trên lưới | Biểu diễn trạng thái, hành động, chi phí; BFS, truy vết, UCS, A\* với heuristic Manhattan; vật cản mới xuất hiện → lập lại kế hoạch từ vị trí hiện tại; trạng thái trừu tượng (bài đong nước) |
| 20 phút | Học viên làm: Nitro bài 1 Grid-Based Pathfinding | BFS (30 điểm) rồi Dijkstra + truy vết (70 điểm). Gợi ý: ô chi phí 0 làm Manhattan không còn chấp nhận được |
| 25 phút | Live-code: tác tử và học tăng cường | Bandit ε-greedy và UCB; MDP, Bellman, value iteration trên lưới 4×4 biết mô hình; Q-learning trên cùng lưới để so với value iteration; ước lượng mô hình từ log |
| 20 phút | Học viên làm: Nitro bài 3 Markov Maze | MDP 6×6 có trượt; nộp bảng V (chấm MSE) và chính sách (chấm accuracy). Có thể thay bằng bài tự tạo: lưới 4×4 cho sẵn, test sai số V ≤ 0,01 và chính sách trùng đáp án |
| 15 phút | Đối kháng (trình bày, live-code Nim) | Minimax, ghi nhớ, negamax, alpha-beta; cần cho Nitro bài 4 và bài tự học tic-tac-toe. Nếu thiếu giờ chỉ trình bày |
| 20 phút | Live-code: suy luận xác suất | Mạng Bayes nhỏ: suy luận bằng liệt kê và lấy mẫu Monte Carlo; HMM với thuật toán forward cho bài định vị robot trên hành lang. Không có bài Bayes/HMM nào trên Nitro (đã đọc 87 đề), nên chỉ có live-code; muốn có bài chấm thì tự tạo: so P(truy vấn \| bằng chứng) với đáp án (liệt kê sai số ≤ 0,001, Monte Carlo ≤ 0,02), phân phối vị trí HMM sau mỗi bước |
| 20 phút | Chiến thuật 5 giờ, giao bài | Cách phân bổ thời gian bên dưới; khi nào dừng tối ưu; đọc kỹ metric và định dạng file nộp trước khi viết code; giới thiệu 5 bài Nitro (bài 2 trạng thái trừu tượng, bài 4 Vector War, bài 5 The Stochastic Rift) |

**Phân bổ thời gian gợi ý cho bài 5 giờ**

1. 0:00–0:20 — Đọc đề, metric, định dạng nộp; xem nhanh dữ liệu.
2. 0:20–1:00 — Baseline đơn giản, nộp lần đầu để có bản an toàn.
3. 1:00–3:30 — Cải thiện từng bước, ghi log thí nghiệm, nộp khi CV tốt lên rõ.
4. 3:30–4:30 — Ensemble các mô hình tốt nhất, chọn bản cuối.
5. 4:30–5:00 — Kiểm tra file và nộp bản cuối; không thử ý tưởng mới.

**Tự học sau Buổi 4 (khoảng 7 giờ)**

- [ ] Viết lại A\* từ trí nhớ; mục tiêu dưới 15 phút.
- [ ] Làm Nitro bài 2 (ANPC) và bài 3 (Markov Maze); học viên khá làm thêm bài 4 (Vector War) và bài 5 (The Stochastic Rift).
- [ ] Notebook tìm kiếm ràng buộc và đối kháng: N-hậu hoặc Sudoku bằng backtracking và simulated annealing; minimax có alpha-beta cho tic-tac-toe.
- [ ] Notebook suy diễn theo luật: tự viết forward chaining cho một tập luật nhỏ (ví dụ hệ chẩn đoán lỗi máy tính), in chuỗi suy diễn dẫn tới kết luận.
- [ ] Làm bài baseline OJIA (`VAIO-VOAI/OJIA/baseline_credit_score.ipynb`, Nitro "Simulare OJIA 1: Credit Score"): subtask thống kê trên dữ liệu thô, rồi phân loại 3 lớp trên dữ liệu bẩn; chia validation theo `Customer_ID` vì một khách hàng xuất hiện nhiều tháng. Dùng làm bài tập cải thiện (đặc trưng tổng hợp theo khách hàng, LightGBM/CatBoost, ensemble).
- [ ] Thi thử 5 giờ trên đề chưa làm, đúng điều kiện thi (ngắt internet, tắt AI, giới hạn số lần nộp), ít nhất 3 ngày trước ngày thi. Đề gồm hai phần:
  - Phần A (khoảng 3,5 giờ): bài dự đoán trên dữ liệu bảng hoặc ảnh, nộp file, chấm theo metric; kèm báo cáo ngắn về sai số theo nhóm.
  - Phần B (khoảng 1,5 giờ): cài đặt thuật toán tìm kiếm, lập kế hoạch hoặc suy luận xác suất, chấm bằng test case.
- [ ] Viết một trang rút kinh nghiệm: mất thời gian ở bước nào, lỗi nào lặp lại, bản nộp cuối chọn đúng hay sai.
- [ ] Hoàn thiện bộ template (bảng, ảnh, văn bản, âm thanh, tìm kiếm, xuất file nộp) và gõ lại mỗi phần một lần.

## Chuẩn bị môi trường và ngày thi

Máy thi phải chạy được toàn bộ template khi đã ngắt mạng; kiểm tra việc này ngay sau Buổi 1.

**Môi trường offline**

- [ ] Cài Python và các thư viện: numpy, pandas, scikit-learn, lightgbm, xgboost, catboost, torch, torchvision, torchaudio, gymnasium, matplotlib; thêm transformers và shap nếu được phép.
- [ ] Tải sẵn trọng số pretrained (ảnh, văn bản, phân đoạn ảnh) nếu ban tổ chức cho phép.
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
- [ ] Bám theo lịch 5 bước ở Buổi 4; nộp baseline trong giờ đầu.

**Nguồn bài luyện**

| Bài | Loại | Dùng ở |
| --- | --- | --- |
| CO₂ Prediction, Financial Inclusion, Yield Estimation ([iaio.vn](https://iaio.vn/vi/resources/)) | Dữ liệu bảng, đánh giá theo nhóm | Buổi 1 (dữ liệu đã chuẩn bị trong `Buoi01/data`) |
| 5 bài Nitro AI Judge cho mỗi Buổi 2, 3, 4 ([judge.nitro-ai.org](https://judge.nitro-ai.org)) | Bảng, văn bản; ảnh, âm thanh; tìm kiếm, RL, đối kháng | Trên lớp và tự học Buổi 2–4 |
| Simulare OJIA 1: Credit Score (Nitro, ROAI 2025) | Dữ liệu bảng bẩn, chia theo nhóm khách hàng | Tự học sau Buổi 4 |
| Kaggle Playground Series | Dữ liệu bảng | Tự học Buổi 2 |
| Dữ liệu khách hàng không nhãn | Phân cụm, PCA | Tự học Buổi 2 |
| Bộ bình luận hoặc tin nhắn giáo viên chuẩn bị | Văn bản | Buổi 2, 3 |
| Kaggle Digit Recognizer (MNIST), một phần CIFAR-10 | Ảnh | Buổi 3 |
| Vài file âm thanh có nhãn | Âm thanh | Tự học Buổi 3 |
| Lưới tự viết, gymnasium FrozenLake | Tìm kiếm, lập kế hoạch, học tăng cường | Buổi 4 |
| N-hậu, Sudoku, tic-tac-toe, tập luật chẩn đoán | Ràng buộc, đối kháng, suy diễn logic | Tự học Buổi 4 |
| Đề thi thử hai phần chưa công bố trước | Dự đoán + cài đặt thuật toán | Sau Buổi 4 |
