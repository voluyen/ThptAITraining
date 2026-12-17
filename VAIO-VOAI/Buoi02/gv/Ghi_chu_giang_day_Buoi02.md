# Ghi chú giảng dạy – Buổi 2 (chỉ dành cho giáo viên)

Lịch trình, thời lượng và mốc thời gian dưới đây **không** đưa vào slide hay tài liệu của học viên.

Slide: `slides/main.pdf` (55 trang theo số ở chân trang, không tính trang mục lục đầu mỗi phần). Biên dịch: `slides/build.sh`. Sơ đồ: `slides/diagrams/ve_so_do.py` sinh HTML, `xuat_pdf.py` xuất PDF (cần Chrome và mạng để tải font).

Phần văn bản và phân cụm của bản 4 buổi nằm ở `slides/de_danh/`: `van_ban_cho_buoi4.tex` dùng cho Buổi 4, `phan_cum_doc_them.tex` là phần đọc thêm. `chuan_hoa_so_cv_cum_pca.tex` gồm hai frame rút khỏi phần K-means/PCA (ví dụ chuẩn hóa, bảng so CV). `kmeans_pca_lam_dac_trung.tex` gồm ba frame K-means và PCA làm đặc trưng, đã bỏ khỏi buổi này. `chua_bai_co2_sai_so_nhom.tex` gồm hai frame chữa bài tự học Buổi 1. `bai_tu_hoc.tex` là trang danh sách bài tự học đã bỏ khỏi slide; giáo viên giao bài theo mục Tự học của Buổi 2 trong khung.

## Lịch buổi học (3 giờ online, theo khung 7 buổi)

| Thời lượng | Hoạt động | Slide |
| --- | --- | --- |
| 5 phút | Mục tiêu, các kỹ thuật mới | 3–4 |
| 20 phút | Chữa miệng CO₂ và sai số theo nhóm (5 phút); bổ sung Buổi 1: dữ liệu bẩn, ngày và số nhiều định dạng, cột thừa, giá trị lạ và hiếm | 5–8 |
| 60 phút | Giới thiệu kỹ thuật và code: tạo đặc trưng, thống kê theo nhóm, ghép bảng, target encoding, ghép cặp cột chữ, bảng gợi ý; boosting, cột phân loại gốc, early stopping, thứ tự chỉnh tham số; permutation importance | 9–28 |
| 20 phút | Live-code: hình bốn cách ensemble, voting, OOF, blending mô hình khác loại, trọng số, bài nhiều lớp, stacking; ví dụ các đội giải nhất | 29–40 |
| 60 phút | Học viên làm bài theo độ khó tăng dần: AutoValue (2 sao), Code Blue Protocol (3 sao), The Golden Card of the Codru (4 sao); tắt AI và internet trừ cổng nộp | 41–47 |
| 15 phút | Chiến lược nộp, phân tích lỗi, kiến thức tự học, giao bài | 48–54 |

Các kỹ thuật tạo đặc trưng chỉ giới thiệu ý tưởng và code. Không kỹ thuật nào chắc chắn tăng điểm, nên để học viên tự chọn vài kỹ thuật theo bảng gợi ý ở slide 20, thử trên bài luyện tập và ghi vào log. Nếu thiếu thời gian, lướt nhanh slide 7, 19 và 36.

Slide 45 (TF-IDF cho cột văn bản) chỉ cần cho Code Blue Protocol vì văn bản dời sang Buổi 4. Bỏ qua nếu không ai làm tới bài này.

## Chữa miệng bài tự học (khoảng 5 phút, không có slide)

Lý thuyết đã có ở Buổi 1: chọn cách chia ở slide 36–40, chỉ số theo nhóm ở slide 41, ngưỡng ở slide 42. Hai frame cũ nằm ở `slides/de_danh/chua_bai_co2_sai_so_nhom.tex`.

- **CO₂:** hỏi học viên chọn cách chia nào và vì sao, rồi đọc kết quả: chia ngẫu nhiên 24,0; học 2019 chấm 2020 là 32,0; theo địa điểm 169,5; test thật 26,8. Chọn chia theo năm vì giống cách đề tách test, không phải vì số gần test nhất (chia ngẫu nhiên tình cờ gần hơn).
- **Sai số theo nhóm:** hỏi nhóm nào có recall thấp nhất và nhóm đó có bao nhiêu mẫu dương. Với recall 0,4, nhóm 25 mẫu dương có thể dao động từ 0,20 đến 0,60, nhóm 400 mẫu từ 0,35 đến 0,45 (±2 SE, SE ≈ √(r(1−r)/n), số minh họa).
- **Hai kiểu chỉnh ngưỡng dễ lẫn:** hạ ngưỡng cho lớp hiếm để tăng F1 (Buổi 1, slide 42: 0,5 xuống 0,3 thì F1 từ 0,45 lên 0,55, accuracy từ 0,887 xuống 0,870); đặt ngưỡng riêng cho từng nhóm người để giảm chênh lệch recall. Cả hai chọn trên OOF.

Cách tính số CO₂: `HistGradientBoostingRegressor(max_iter=300, random_state=2026)`, 4 cột `latitude, longitude, year, week_no`, dữ liệu `Buoi01/data/co2_prediction`. KFold(5, shuffle, seed 2026) RMSE 23,99 (độ lệch fold 5,19); học 2019 chấm 2020: 32,03; GroupKFold(5) theo (lat, lon): 169,45; test ẩn 2021 (fit trên 2019–2020, chấm bằng `gv/dap_an/dap_an_co2.csv`): 26,84. Với tất cả các cột: 28,06 / 35,58 / 165,52 / test 30,77 – cả hai cách chia hợp lý đều xếp "4 cột" tốt hơn "tất cả", đúng như test. 0% dòng test thuộc địa điểm mới. Nếu học viên hỏi vì sao 2020 khó: năm 2020 có đại dịch, phát thải giảm bất thường.

## Bài luyện tập trên Nitro AI Judge

Chọn từ các cuộc thi đã kết thúc, đang ở chế độ "Solve Tasks" (ai có tài khoản cũng nộp được), khớp chủ đề Buổi 2. Buổi 2 dùng bài 2, 4 và 5; bài 1 và 3 là bài văn bản, chuyển sang Buổi 4. Học viên cần tự đăng ký tài khoản trên `judge.nitro-ai.org` trước buổi học; nút tải dữ liệu cần đăng nhập.

| # | Bài | Cuộc thi | Link | Lý do xếp ở bậc này |
| --- | --- | --- | --- | --- |
| 1 | Gigel & LLMs | Cram School Beginner 2 (vòng Educational, mức beginner) | https://judge.nitro-ai.org/competitions/cram-school/cram-school-educational-2/2/view | một subtask phân loại văn bản ~2 500 mẫu; đạt tối đa ở F1 0,8 |
| 2 | AutoValue – Predicting Car Prices | Cram School Intermediate 1 | https://judge.nitro-ai.org/competitions/cram-school/cram-school-training-1/3/view | dữ liệu bảng, cột chữ cần tách số (engine, mileage), cột nhiều giá trị (model, trim); metric R² |
| 3 | COVID-19 | Cram School Intermediate 2 | https://judge.nitro-ai.org/competitions/cram-school/intermediate-2/2/view | tweet nhiễu, nhiều lớp cảm xúc; subtask đếm theo ngày |
| 4 | Code Blue Protocol – AI Triage System | Christmas Training Special (vòng Training, mức nâng cao) | https://judge.nitro-ai.org/competitions/cram-school/christmas-special-2025/3/view | hai nhãn; subtask 2 phải ghép văn bản với sinh hiệu; ngưỡng tối đa accuracy 0,995 và macro-F1 0,985 |
| 5 | The Golden Card of the Codru | Republic of Moldova – Simulation #1 (mô phỏng olympiad quốc gia) | https://judge.nitro-ai.org/competitions/rm-olimpiada-ai/simulation-1/2/view | hồi quy điểm trung thành (dạng Elo Merchant), nhãn có ngoại lai, khoảng điểm hẹp RMSE 4 → 3,665 |

**Độ khó trên slide (1–5 sao, cùng một thang cho mọi buổi):** AutoValue 2, Code Blue Protocol 3, The Golden Card of the Codru 4. Đây là đánh giá của người soạn, không phải số liệu của Nitro: dựa vào cấp của cuộc thi, số kỹ thuật phải kết hợp và ngưỡng điểm, chưa có số liệu bảng xếp hạng cho ba bài này. Slide không gắn bài với loại học viên; mọi học viên làm theo thứ tự độ khó tăng dần.

Ứng viên đã xem nhưng không chọn: The Whispering Codru (Moldova, đa nhãn độc hại, ROC AUC) – hợp làm bài thêm về văn bản; Fitness Level, Gigel & College Admission (quá dễ); Steam Predict (đề tiếng Romania); các bài ảnh, tín hiệu, RAG (thuộc Buổi 3–4).

Slide chỉ nêu lý thuyết và kỹ thuật liên quan, **không** hướng dẫn giải. Khi học viên hỏi, gợi ý bằng câu hỏi (ví dụ "phân phối nhãn trông thế nào?") thay vì đưa cách làm.

## Số liệu trên slide

Slide 7 (cột đáng ngờ): nhận ra bằng suy luận từ tên cột và mô tả đề, không chạy mô hình cho từng cột. `gia_sau_thue`, `ngay_tra_du` là ví dụ tự đặt. Cột đáng ngờ nhưng ở test vẫn có đủ giá trị, giống train, thì vẫn dùng được.

Slide 6: cột "Không ghi" kiểm bằng pandas 2.3.3 với ba ô theo đúng thứ tự trên slide, `errors="coerce"`.

Slide 12 và 18: bảng hãng A, B là số minh họa.

Slide 14 (ghép bảng phụ): slide chỉ mô tả các cột của từng bảng, không có số liệu. Trong bài luyện tập hôm nay không bài nào bắt buộc ghép nhiều bảng: Golden Card đã gộp sẵn (các cột như `hist_transactions_count` là kết quả của bước này). OJIA (tự học) chỉ có một bảng hồ sơ nhưng mỗi khách nhiều tháng, nên cũng dùng `groupby().agg()` rồi `merge`.

Slide 25: đường cong early stopping là hình minh họa, đã ghi rõ trên slide.

Slide 15: ví dụ target encoding: (50·40 + 2·30)/52 = 39,6; (1·90 + 2·30)/3 = 50.

Slide 45: đã chạy thử – `ColumnTransformer` với `["text"]` cho ma trận 1 dòng.

Glyph (biểu tượng nhỏ trong ô sơ đồ ở slide 4, 21, 28–31, 37, 40, 48): vẽ một lần trong `slides/diagrams/glyph.py`, dùng cho cả HTML và TikZ (`\gl{tên}`). Sửa glyph thì chạy `python glyph.py`, `ve_so_do.py`, `xuat_pdf.py` rồi build lại. Ở slide 21, các cột cam nhỏ dần là số minh họa. Ở slide 30, vạch đen trên thanh xác suất là ngưỡng 0,5.

Slide 29, 30, 37 (hình ensemble): vẽ bằng TikZ trong `part6_ensemble.tex`. Slide 30 là số minh họa: (0,90 + 0,45 + 0,40)/3 = 0,58; với ngưỡng 0,5 thì hard voting ra lớp 0, soft voting ra lớp 1. Phần này 12 slide trong 20 phút: slide 29, 30, 37 nói nhanh bằng hình; nếu thiếu giờ, lướt slide 36 và 40.

Slide 34 (khi nào blending có lợi): số minh họa, phần sai của 4 dòng là A (2; −1; 2; −1), B (−1; 2; −1; 2), C (1; −2; 1; −2). Trung bình trị tuyệt đối của phần sai: A, B, C đều 1,5; blend A và B 0,5; blend A và C 1,5. Slide không còn công thức. Nếu học viên hỏi cách đo hai mô hình sai giống nhau đến đâu: `np.corrcoef(oof_A - y, oof_B - y)[0, 1]`, càng gần 1 thì blending càng ít lợi.

Slide 38 (stacking, meta-model): bảng OOF là số minh họa, đã ghi rõ trên slide.

Slide 39 (các đội giải nhất): đã đối chiếu với trang gốc ngày 17/12/2026, link bấm được ở cuối slide. Các dòng "Giải nhất ..." ở slide 12, 17, 18, 19, 23, 26, 38 lấy từ cùng các nguồn này; mỗi dòng chỉ cần nói một câu. Bấm vào chữ "Giải nhất ..." để mở bài giải (cần mạng).

Hình minh họa, mỗi hình chỉ cần 30 giây đến 1 phút:

- Slide 10 (tỷ lệ, so với nhóm), 28 (xáo cột), 52 (lag, rolling): số minh họa. Slide 10 dùng hai bảng số thay cho hình. Cho học viên tự che cột tô vàng rồi thử đoán nhãn: chỉ nhìn giá hoặc chỉ nhìn diện tích đều không đoán được.
- Slide 16 (ba cách mã hóa): trung bình chung 32, m = 2; A = (84 + 64)/4 = 37, B = (20 + 64)/3 = 28, C = (56 + 64)/4 = 30. Bảng tính trên toàn bộ dòng cho dễ nhìn; nhắc học viên rằng khi làm bài, mã của mỗi dòng phải tính từ các fold khác.
- Slide 22 (boosting qua từng cây): tính bằng `slides/diagrams/so_lieu_hinh_boosting.py`, 40 điểm mô phỏng, RMSE trên 2000 điểm mới là 1,67; 1,12; 0,90; 1,09 sau 1, 3, 10, 300 cây.

Slide 40 (hình vẽ): bảng giao dịch là số minh họa tự đặt. Cách ghép thẻ, địa chỉ và ngày trừ `D1` lấy từ bài giải; đề không công bố ý nghĩa chính xác của `D1`, có thể hiểu là số ngày tính từ một mốc cố định của thẻ nên hiệu này không đổi với cùng một chủ thẻ. Hình stacking vẽ lại theo mô tả trong bài, không chép hình gốc.

- IEEE-CIS: AUC 0,9363 (216 đặc trưng) lên 0,9472 (thêm đặc trưng theo chủ thẻ) là điểm validation của riêng mô hình XGBoost, không phải điểm bảng xếp hạng. Cột mã chủ thẻ (UID) không đưa vào mô hình, chỉ dùng để nhóm. Bài viết có giải thích target encoding nhưng không nói đội dùng nó, nên slide không ghi.
- IEEE-CIS, ensemble (slide 23): lấy từ bài giải của đội trên Kaggle (discussion 111308). Hai bản nộp cuối: một bản trung bình đều XGBoost, CatBoost, LightGBM; một bản stacking (LightGBM học trên dự đoán của hai mô hình kia).
- Thuật ngữ giữ tiếng Anh: "ensemble" là tên chung; "bagging" (Random Forest) và "boosting" ở slide 21, 29; "voting" hard và soft ở slide 30; "blending" là lấy trung bình dự đoán, "stacking" là để một "meta-model" (còn gọi là meta-learner) học cách kết hợp dự đoán OOF của các "base model" (slide 29, 37, 38). Một số tài liệu dùng "blending" cho stacking học trên một tập holdout thay vì OOF; nói rõ nếu học viên gặp.
- RecSys 2020: target encoding `kfold=5`, làm mượt 20, lấy từ notebook NVIDIA viết lại dựa trên bài giải.
- Playground là cuộc thi luyện tập hằng tháng của Kaggle, dữ liệu tổng hợp. Làm tròn và tách chữ số hợp với loại dữ liệu này, đừng kỳ vọng ở dữ liệu thật. Hai bài giải chạy trên GPU; trong phòng thi 5 giờ chỉ nên thử vài nhóm đặc trưng và 3–5 mô hình.
- Pargent và cộng sự, Computational Statistics 2022: lasso, random forest, gradient boosting, k-NN, SVM.

Quy tắc "ít nhất 4/5 fold cùng tốt lên" (slide 20, 47, 54) thay cho quy tắc cũ (phải tốt hơn độ lệch giữa các fold). Các fold khó dễ khác nhau nên độ lệch giữa các fold thường lớn hơn nhiều so với mức cải thiện; so theo từng fold công bằng hơn.

### Số liệu của phần để dành (`slides/de_danh/`)

PCA: 20 cột số của `Buoi01/data/yield_estimation/train.csv`, điền thiếu trung vị, StandardScaler; tích lũy phương sai: 5 thành phần 0,507; 10 thành phần 0,754; 16 thành phần 0,951.

Otto 2015 (K-means): Gilberto Titericz và Stanislav Semenov. Một mô hình XGBoost dùng 7 đặc trưng K-means với số cụm khác nhau, nằm trong khoảng 33 mô hình tầng một. Bài không nói đặc trưng là nhãn cụm hay khoảng cách, cũng không đo riêng tác dụng. Đội cũng thử PCA nhưng không thấy cải thiện.

IEEE-CIS 2019 (PCA): Có 339 cột `V`; ba cách rút bớt: PCA từng nhóm, chọn tập cột ít tương quan, lấy trung bình cả nhóm. Bài không nói riêng PCA tăng bao nhiêu điểm.

TF-IDF: kiểm bằng `TfidfVectorizer()` mặc định trên 3 câu; idf("pin") = ln(4/3)+1 = 1,288; idf("yếu") = ln 2 + 1 = 1,693; trọng số trong d1: 0,474 / 0,623 / 0,623.

Elbow: `load_wine()`, StandardScaler, `KMeans(k, n_init=10, random_state=2026)`; inertia k = 1…8: 2314, 1659, 1278, 1175, 1112, 1056, 989, 932; silhouette k = 2…6: 0,259; 0,285; 0,260; 0,237; 0,207 (bộ Wine có đúng 3 giống nho).

## Chỉ tiêu giáo viên theo dõi (không ghi trên tài liệu học viên)

- Trên lớp: mọi học viên có bản nộp hợp lệ cho AutoValue và đã thử blend hai mô hình khác loại.
- Trước Buổi 3: nhận đủ notebook OJIA kèm log thí nghiệm, bản nộp đã chọn và lý do, file dự đoán OOF và test (dùng lại ở Buổi 6).
