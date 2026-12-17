# Ghi chú giảng dạy – Buổi 2 (chỉ dành cho giáo viên)

Lịch trình, thời lượng và mốc thời gian dưới đây **không** đưa vào slide hay tài liệu của học viên.

Slide: `slides/main.pdf` (54 trang theo số ở chân trang, không tính trang mục lục đầu mỗi phần). Biên dịch: `slides/build.sh`. Sơ đồ: `slides/diagrams/ve_so_do.py` sinh HTML, `xuat_pdf.py` xuất PDF (cần Chrome và mạng để tải font).

Phần văn bản và phân cụm của bản 4 buổi nằm ở `slides/de_danh/`: `van_ban_cho_buoi4.tex` dùng cho Buổi 4, `phan_cum_doc_them.tex` là phần đọc thêm. `chuan_hoa_so_cv_cum_pca.tex` gồm hai frame rút khỏi phần K-means/PCA (ví dụ chuẩn hóa, bảng so CV).

## Lịch buổi học (3 giờ online, theo khung 7 buổi)

| Thời lượng | Hoạt động | Slide |
| --- | --- | --- |
| 5 phút | Mục tiêu, các kỹ thuật mới | 3–4 |
| 25 phút | Chữa CO₂ và bảng sai số theo nhóm; bổ sung Buổi 1: dữ liệu bẩn, ngày và số nhiều định dạng, cột thừa, giá trị lạ và hiếm | 5–10 |
| 50 phút | Giới thiệu kỹ thuật và code: tạo đặc trưng, thống kê theo nhóm, ghép bảng, target encoding, ghép cặp cột chữ, bảng gợi ý; boosting, cột phân loại gốc, early stopping, thứ tự chỉnh tham số | 11–26 |
| 10 phút | K-means + PCA làm đặc trưng, permutation importance | 27–30 |
| 20 phút | Live-code: OOF, trộn mô hình khác loại, trọng số, bài nhiều lớp, stacking | 31–37 |
| 55 phút | Học viên làm AutoValue, ai xong làm Code Blue Protocol và The Golden Card of the Codru; tắt AI và internet trừ cổng nộp | 38–44 |
| 15 phút | Chiến lược nộp, phân tích lỗi, kiến thức tự học, giao bài | 45–53 |

Các kỹ thuật tạo đặc trưng chỉ giới thiệu ý tưởng và code. Không kỹ thuật nào chắc chắn tăng điểm, nên để học viên tự chọn vài kỹ thuật theo bảng gợi ý ở slide 20, thử trên bài luyện tập và ghi vào log. Nếu thiếu thời gian, lướt nhanh slide 9, 19 và 36.

Slide 42 (TF-IDF cho cột văn bản) chỉ cần cho Code Blue Protocol vì văn bản dời sang Buổi 4. Bỏ qua nếu không ai làm tới bài này.

## Bài luyện tập trên Nitro AI Judge

Chọn từ các cuộc thi đã kết thúc, đang ở chế độ "Solve Tasks" (ai có tài khoản cũng nộp được), khớp chủ đề Buổi 2. Buổi 2 dùng bài 2 (bài chính), 4 và 5; bài 1 và 3 là bài văn bản, chuyển sang Buổi 4. Học viên cần tự đăng ký tài khoản trên `judge.nitro-ai.org` trước buổi học; nút tải dữ liệu cần đăng nhập.

| # | Bài | Cuộc thi | Link | Lý do xếp ở bậc này |
| --- | --- | --- | --- | --- |
| 1 | Gigel & LLMs | Cram School Beginner 2 (vòng Educational, mức beginner) | https://judge.nitro-ai.org/competitions/cram-school/cram-school-educational-2/2/view | một subtask phân loại văn bản ~2 500 mẫu; đạt tối đa ở F1 0,8 |
| 2 | AutoValue – Predicting Car Prices | Cram School Intermediate 1 | https://judge.nitro-ai.org/competitions/cram-school/cram-school-training-1/3/view | dữ liệu bảng, cột chữ cần tách số (engine, mileage), cột nhiều giá trị (model, trim); metric R² |
| 3 | COVID-19 | Cram School Intermediate 2 | https://judge.nitro-ai.org/competitions/cram-school/intermediate-2/2/view | tweet nhiễu, nhiều lớp cảm xúc; subtask đếm theo ngày |
| 4 | Code Blue Protocol – AI Triage System | Christmas Training Special (vòng Training, mức nâng cao) | https://judge.nitro-ai.org/competitions/cram-school/christmas-special-2025/3/view | hai nhãn; subtask 2 phải ghép văn bản với sinh hiệu; ngưỡng tối đa accuracy 0,995 và macro-F1 0,985 |
| 5 | The Golden Card of the Codru | Republic of Moldova – Simulation #1 (mô phỏng olympiad quốc gia) | https://judge.nitro-ai.org/competitions/rm-olimpiada-ai/simulation-1/2/view | hồi quy điểm trung thành (dạng Elo Merchant), nhãn có ngoại lai, khoảng điểm hẹp RMSE 4 → 3,665 |

Ứng viên đã xem nhưng không chọn: The Whispering Codru (Moldova, đa nhãn độc hại, ROC AUC) – hợp làm bài thêm cho học viên khá về văn bản; Fitness Level, Gigel & College Admission (quá dễ); Steam Predict (đề tiếng Romania); các bài ảnh, tín hiệu, RAG (thuộc Buổi 3–4).

Slide chỉ nêu lý thuyết và kỹ thuật liên quan, **không** hướng dẫn giải. Khi học viên hỏi, gợi ý bằng câu hỏi (ví dụ "phân phối nhãn trông thế nào?") thay vì đưa cách làm.

## Số liệu trên slide

Slide 5 (CO₂): `HistGradientBoostingRegressor(max_iter=300, random_state=2026)`, 4 cột `latitude, longitude, year, week_no`, dữ liệu `Buoi01/data/co2_prediction`. KFold(5, shuffle, seed 2026) RMSE 23,99 (độ lệch fold 5,19); học 2019 chấm 2020: 32,03; GroupKFold(5) theo (lat, lon): 169,45; test ẩn 2021 (fit trên 2019–2020, chấm bằng `gv/dap_an/dap_an_co2.csv`): 26,84. Với tất cả các cột: 28,06 / 35,58 / 165,52 / test 30,77 – cả hai cách chia hợp lý đều xếp "4 cột" tốt hơn "tất cả", đúng như test. 0% dòng test thuộc địa điểm mới. Nếu học viên hỏi vì sao 2020 khó: năm 2020 có đại dịch, phát thải giảm bất thường.

Slide 6: ví dụ SE là số minh họa (recall 0,4; n = 25 và 400), không lấy từ dữ liệu.

Slide 8: cột "Không ghi" kiểm bằng pandas 2.3.3 với ba ô theo đúng thứ tự trên slide, `errors="coerce"`.

Slide 13 và 18: bảng hãng A, B là số minh họa.

Slide 24: đường cong early stopping là hình minh họa, đã ghi rõ trên slide.

Slide 16: ví dụ target encoding: (50·40 + 2·30)/52 = 39,6; (1·90 + 2·30)/3 = 50.

Slide 28 (PCA): 20 cột số của `Buoi01/data/yield_estimation/train.csv`, điền thiếu trung vị, StandardScaler; tích lũy phương sai: 5 thành phần 0,507; 10 thành phần 0,754; 16 thành phần 0,951.

Slide 42: đã chạy thử – `ColumnTransformer` với `["text"]` cho ma trận 1 dòng.

Slide 34 (khi nào trộn có lợi): tính từ công thức trên slide với σ_A = 1, σ_B = 1,2; w tốt nhất = (σ_B² − ρσ_Aσ_B) / (σ_A² + σ_B² − 2ρσ_Aσ_B), cắt về tối đa 1.

Slide 37 (stacking): bảng OOF là số minh họa, đã ghi rõ trên slide.

Quy tắc "ít nhất 4/5 fold cùng tốt lên" (slide 20, 44, 53) thay cho quy tắc cũ (phải tốt hơn độ lệch giữa các fold). Các fold khó dễ khác nhau nên độ lệch giữa các fold thường lớn hơn nhiều so với mức cải thiện; so theo từng fold công bằng hơn.

### Số liệu của phần để dành (`slides/de_danh/`)

TF-IDF: kiểm bằng `TfidfVectorizer()` mặc định trên 3 câu; idf("pin") = ln(4/3)+1 = 1,288; idf("yếu") = ln 2 + 1 = 1,693; trọng số trong d1: 0,474 / 0,623 / 0,623.

Elbow: `load_wine()`, StandardScaler, `KMeans(k, n_init=10, random_state=2026)`; inertia k = 1…8: 2314, 1659, 1278, 1175, 1112, 1056, 989, 932; silhouette k = 2…6: 0,259; 0,285; 0,260; 0,237; 0,207 (bộ Wine có đúng 3 giống nho).

## Chỉ tiêu giáo viên theo dõi (không ghi trên tài liệu học viên)

- Trên lớp: mọi học viên có bản nộp hợp lệ cho AutoValue và đã thử trộn hai mô hình khác loại.
- Trước Buổi 3: nhận đủ notebook OJIA kèm log thí nghiệm, bản nộp đã chọn và lý do, file dự đoán OOF và test (dùng lại ở Buổi 6).
