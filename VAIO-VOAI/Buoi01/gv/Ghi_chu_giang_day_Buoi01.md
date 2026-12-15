# Ghi chú giảng dạy – Buổi 1 (chỉ dành cho giáo viên)

Lịch trình, thời lượng và mốc thời gian dưới đây **không** đưa vào slide, phiếu hướng dẫn hay notebook của học viên.

## Lịch buổi học (3 giờ online)

| Thời lượng | Hoạt động | Slide | Tài liệu |
| --- | --- | --- | --- |
| 5 phút | Mở đầu: mục tiêu buổi học | 2 | |
| 10 phút | Môi trường (thư mục, seed, nhật ký lỗi) và tra cứu offline (`?`, `help()`, đọc docstring) | 3–5 | ô `SimpleImputer?` đầu `hs/01` |
| 60 phút | Live-code **Financial Inclusion**, học viên gõ theo | 6–25 | `hs/01_financial_inclusion_livecode.ipynb` |
| 70 phút | Học viên tự làm **Yield Estimation**, tắt AI và internet | 26–29 | `hs/02_yield_estimation_thuc_hanh.ipynb` |
| 20 phút | Chữa lỗi thường gặp, checklist nộp bài | 30–34 | `cham_diem.py`, ô minh họa lỗi trong `gv/01`, `gv/02` |
| 15 phút | Giới thiệu kiến thức cho bài tự học, giao bài, tổng kết | 35–45 | `Tai_lieu_tu_hoc_Buoi01.md` |

Gợi ý chia 60 phút live-code: bước 1–4 (slide 6–10) khoảng 12 phút, riêng "kiểm tra nhanh" ở bước 3 giới hạn 5 phút; sơ đồ bốn nhóm kỹ thuật và tiền xử lý (slide 11–19) khoảng 22 phút; tạo đặc trưng và huấn luyện (slide 20–23) khoảng 14 phút; hậu xử lý và bước 8 (slide 24–25) khoảng 12 phút.

Slide 2, nếu học viên hỏi vì sao cần CV (không có trên slide): số đã chạy với RF 300 cây, one-hot, `StratifiedKFold(5, shuffle=True, random_state=2026)`. Điểm trên chính train: RF mặc định 0,981, `leaf=3` 0,908; CV 0,866 và 0,887; test ẩn 0,861 và 0,888. Nếu học viên hỏi "sao không tách một lần 80/20 cho nhanh": lặp 10 lần với 10 seed khác nhau, RF mặc định dao động 0,856–0,868, `leaf=3` dao động 0,877–0,890, tức một lần tách có thể lệch tới hơn 0,01 tùy may rủi; CV lấy trung bình 5 lần nên ổn định hơn và cho biết độ lệch giữa các fold. Lý do thứ ba: cổng nộp giới hạn số lần nộp, nên không thể dùng điểm test ẩn để chọn mô hình.

Slide 7 (metric): đề gốc trên Zindi chấm "tỷ lệ người bị dự đoán sai" (Zindi ghi là mean absolute error trên nhãn 0/1), bằng 1 − accuracy, nên xếp hạng giống hệt accuracy. F1 do lớp thêm để thấy vấn đề mất cân bằng. Bài Yield: metric gốc trên Zindi là RMSE.

Nếu học viên hỏi test ẩn lấy ở đâu (không có trên slide): lớp tự chia bằng `prepare_data.py` (`train_test_split`, seed 2026) vì test gốc trên Zindi không công bố nhãn; đáp án ở `gv/dap_an/`.

Slide 11 (bốn nhóm kỹ thuật) là bản đồ cho cả phần còn lại: chỉ vào nhóm đang làm mỗi khi chuyển slide.

Slide 20 (tạo đặc trưng): ý chính là "đo rồi mới giữ". Các con số đã chạy với RF + log, `KFold(5, shuffle=True, random_state=2026)`: chỉ ngày trong năm 465 (test ẩn 310); thêm 3 khoảng cách ngày 465 (test 306); thêm 7 tỷ lệ theo `Acre` 468 (test 314). Nếu học viên hỏi: học nhãn `Yield/Acre` rồi nhân lại `Acre` (một kiểu hậu xử lý) cho CV 455 nhưng test ẩn 329, tức CV tốt lên mà test xấu đi, minh họa việc chênh nhỏ hơn độ dao động giữa fold là chưa chắc. Cột `ngay_sinh_truong` có giá trị âm tới −244 (ngày thu hoạch trước ngày cấy, nghi gõ sai năm): ví dụ tốt cho việc kiểm tra đặc trưng mới bằng `describe()`.

Slide 23 (so sánh mô hình): accuracy, F1 là trung bình 5 fold `StratifiedKFold(5, shuffle=True, random_state=2026)`, lấy từ ô `danh_gia` của `gv/01_financial_inclusion_livecode.ipynb`; chạy lại ra đúng các số này. Cột giây phụ thuộc máy.

Slide 24 (hậu xử lý): con số kẹp là Ridge(alpha=10) + log trên Yield, kẹp theo max nhãn của phần học trong từng fold; RMSE từng fold không kẹp 641, 796, 731, 49 452, 818, có kẹp 641, 796, 731, 1 034, 734.

Phần kiến thức tự học (slide 35–42) chỉ cần giới thiệu ý chính của từng kỹ thuật, khoảng 1–2 phút mỗi slide; học viên đọc kỹ trong `Tai_lieu_tu_hoc_Buoi01.md`.

## Chỉ tiêu giáo viên theo dõi (không ghi trên tài liệu học viên)

- Trên lớp: học viên có file nộp hợp lệ đầu tiên của bài Financial Inclusion trong khoảng 45 phút.
- Tự học: gõ lại pipeline Buổi 1 trên notebook trắng dưới 20 phút. Đầu Buổi 2 có thể kiểm tra nhanh bằng cách bấm giờ.

## Mốc thời gian bài Yield (70 phút)

| Mốc | Học viên phải xong | Bài trong notebook | Gợi ý thời lượng |
| --- | --- | --- | --- |
| 0:15 | Đọc dữ liệu, 4 câu hỏi kiểm tra nhanh | Bài 1 | 15 phút |
| 0:30 | Cột ngày, `ColumnTransformer` | Bài 2, 3 | 8 + 7 phút |
| 0:43 | RMSE CV của Dummy, Ridge, RandomForest | Bài 4 | 13 phút |
| 0:58 | Log-target bằng `TransformedTargetRegressor` | Bài 5 | 15 phút |
| 0:70 | File nộp hợp lệ trong `submissions/` | Bài 6 | 12 phút |

Nhắc lớp ở các mốc 0:30 và 0:58. Học viên kẹt quá 5 phút ở một bài: khuyên bỏ cột khó để đi tiếp.

Tiêu chí đạt: file nộp hợp lệ và RMSE CV dưới 500 (Dummy khoảng 660). Mức tốt: dưới 470.

## Kết quả tham khảo (seed 2026)

**Financial Inclusion** (CV 5 fold, accuracy / F1): Dummy 0,8592 / 0; LogisticRegression 0,8832 / 0,442; RF mặc định 0,8670 / 0,451; RF `min_samples_leaf=3` 0,8868 / 0,445. Test ẩn: 0,8891 (F1 0,464). File dán ID theo vị trí: 0,808 (F1 0,074). File nộp xác suất: `cham_diem.py` báo không hợp lệ.

**Yield** (RMSE CV / test ẩn): Dummy 660 / 539; Ridge 489; RF 500; RF + log 465 / 310 (các fold 594, 205, 632, 638, 254); RF + log quên đảo: 787 trên test. Ridge + log có một fold RMSE hơn 48 000 do ngoại suy.

**Notebook 03** (sai số theo nhóm, ngưỡng 0,5): recall/F1 nữ 0,262 / 0,383, nam 0,369 / 0,489; nông thôn 0,198 / 0,311, thành thị 0,448 / 0,551. Hạ ngưỡng xuống 0,25: F1 tổng 0,445 → 0,552, accuracy 0,8868 → 0,8562. `class_weight="balanced"`: accuracy 0,837, F1 0,533. Slide 42 và tài liệu tự học có sẵn kết quả đổi ngưỡng trên toàn bộ dữ liệu; kết quả theo từng nhóm không in sẵn để học viên tự tính.

**CO₂ Prediction** (bài tự học; RMSE; RF 100 cây, `min_samples_leaf=3`; code đúng như phiếu hướng dẫn):

| Bộ cột | KFold ngẫu nhiên | TimeSeriesSplit(5) | GroupKFold địa điểm | Test ẩn 2021 |
| --- | --- | --- | --- | --- |
| `latitude`, `longitude`, `week_no` | 20,84 ± 0,76 | 29,92 ± 5,91 | 142,3 ± 69,5 | **19,46** |
| Tất cả cột (thêm ~70 cột vệ tinh) | 21,46 ± 1,07 | 44,37 ± 16,11 | không chạy | 28,92 |

Mốc so sánh trên test ẩn: Dummy (trung bình) 146,5; trung bình theo địa điểm 43,2; trung bình theo địa điểm + tuần 19,8.

Điểm cần chốt khi chữa bài:
- Test ẩn gồm đúng 497 địa điểm của train (0% địa điểm mới), chỉ khác năm. Vì vậy `GroupKFold` theo địa điểm đo một bài toán khác (đoán địa điểm chưa từng thấy) và cho RMSE gấp 7 lần test ẩn. Không dùng con số đó cho bài này.
- Cách chia giống cách tách test là theo thời gian. Con số tuyệt đối của `TimeSeriesSplit` bi quan hơn test ẩn: fold đầu chỉ học vài tuần đầu 2019, và năm 2020 có đợt giảm phát thải do COVID. Nhưng nó **xếp hạng đúng**: thêm cột vệ tinh làm RMSE tăng 14 điểm, khớp với test ẩn tăng 9,5 điểm. Chia ngẫu nhiên chỉ tăng 0,6, nhỏ hơn độ lệch giữa các fold, nên gần như không thấy vấn đề.
- Kết luận cho học viên: chọn cách chia theo **cách đề tách test**, dùng nó để so các phương án. Không chọn cách chia vì nó cho điểm đẹp hay gần một con số nào đó.
- Cột vệ tinh thiếu khoảng 16% giá trị và gần như không giải thích được `emission`; mô hình chỉ cần vị trí và tuần. Học viên nào tự tìm ra "trung bình theo địa điểm + tuần" (19,8) là đã hiểu dữ liệu.
- Thời gian chạy: bộ 3 cột vài giây; tất cả cột khoảng 10 phút cho hai cách chia (máy giáo viên, `n_jobs=-1`).

## Thời lượng tự học gợi ý (khoảng 5 giờ)

| Việc | Thời lượng |
| --- | --- |
| Đọc `Tai_lieu_tu_hoc_Buoi01.md`, chạy thử code | khoảng 45 phút |
| Gõ lại pipeline Buổi 1, nhiều lần (chỉ tiêu dưới 20 phút) | khoảng 1 giờ |
| CO₂ Prediction: ba cách chia, thêm cột vệ tinh, làm tới file nộp | khoảng 2 giờ |
| Notebook 03: sai số theo nhóm | khoảng 1 giờ |
| Luyện tra cứu offline | khoảng 30 phút |
| Nhật ký lỗi | suốt quá trình |

## File và công cụ của giáo viên

| File | Vai trò |
| --- | --- |
| `slides/main.pdf` | Slide (biên dịch: `cd slides && ./build.sh`, cần XeLaTeX và minted; TeX Live 2024 trở lên đã có sẵn `latexminted`) |
| `slides/diagrams/*.html` | Nguồn các sơ đồ (vẽ theo skill diagram-design); `python slides/diagrams/xuat_pdf.py` xuất lại PDF, cần Google Chrome và mạng để tải font Geist |
| `prepare_data.py` | Tách test ẩn (`data/`) và đáp án (`gv/dap_an/`) từ train gốc có nhãn: 20% ngẫu nhiên cho Financial Inclusion và Yield (seed 2026), năm 2021 cho CO₂ |
| `cham_diem.py` | Chấm như cổng nộp: kiểm định dạng trước, hợp lệ mới tính điểm. `python cham_diem.py fi file.csv`, `python cham_diem.py yield file.csv`, `python cham_diem.py co2 file.csv` |
| `build_notebooks.py` | Sinh notebook `hs/` và `gv/`; `--test` chạy toàn bộ bản `gv/` để kiểm tra |
| `gv/` | Notebook có lời giải, ghi chú dạy học, ô minh họa lỗi; `gv/dap_an/` chứa đáp án test ẩn |
| `data_raw/` | Dữ liệu gốc tải từ bản sao trên GitHub của ba cuộc thi Zindi (link trong `README.md`) |

**Phát cho học viên:** `data/`, `hs/`, `Huong_dan_thuc_hanh_Buoi01.md`, `Tai_lieu_tu_hoc_Buoi01.md` và slide. **Không phát** `gv/`, `data_raw/`.

Thứ tự chạy khi chuẩn bị lại từ đầu:

```bash
python prepare_data.py            # tạo data/ và gv/dap_an/
python build_notebooks.py --test  # tạo hs/, gv/ và chạy thử bản gv
cd slides && ./build.sh           # biên dịch slide
```

Trong giờ chữa bài, chấm file nộp của học viên bằng `cham_diem.py`. Notebook `gv/01` và `gv/02` có sẵn ô minh họa ba file nộp sai (sai thứ tự ID, nộp xác suất, quên đảo log) để chiếu cho cả lớp.

Tài liệu nguồn: Zindi *Financial Inclusion in Africa*; Zindi & Digital Green *Crop Yield Estimate Challenge*; iaio.vn/vi/resources (kho IAIO-Challenges); scikit-learn User Guide v1.6; CodeLab (tổng hợp thể lệ VAIO); iaio-official.org.
