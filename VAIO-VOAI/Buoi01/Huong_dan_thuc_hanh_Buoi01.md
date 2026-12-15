# Phiếu hướng dẫn thực hành – Buổi 1

**Dữ liệu bảng: từ dữ liệu thô đến file nộp** · Ôn thực hành VAIO chung kết, buổi 1/4

> Mục tiêu: đi từ file CSV thô đến **một file nộp hợp lệ có điểm cross-validation**.
> Quy tắc: tắt Copilot, ChatGPT và mọi trợ lý AI trong cả giờ học lẫn giờ tự học. Chỉ tra cứu bằng `help()`, `?` và docstring (cách dùng ở mục 3).

---

## 1. Chuẩn bị trước buổi học

Các thư viện được ban tổ chức cho phép đã được cài sẵn trên máy, không cần cài thêm.

1. Nhận thư mục `Buoi01/` từ giáo viên, gồm `data/` và `hs/`.
2. Mở `hs/01_financial_inclusion_livecode.ipynb` và chạy ô đầu tiên.
3. Tạo file `nhat_ky_loi.md` (sổ nhật ký lỗi, mẫu ở mục 8).

Cấu trúc thư mục, dùng giống hệt trong ngày thi:

```
Buoi01/
├── data/
│   ├── financial_inclusion/   train.csv, test.csv, sample_submission.csv
│   ├── yield_estimation/      train.csv, test.csv, sample_submission.csv, variable_description.csv
│   └── co2_prediction/        train.csv, test.csv, sample_submission.csv (bài tự học)
├── hs/                        notebook của học viên
└── submissions/               file nộp (notebook tự tạo), tên kèm điểm CV
```

## 2. Notebook và ô kiểm tra

Hai notebook dùng trên lớp: `hs/01_financial_inclusion_livecode.ipynb` (gõ theo giáo viên) và `hs/02_yield_estimation_thuc_hanh.ipynb` (tự làm, tắt AI và internet). Mỗi bài tập trong notebook có **ô kiểm tra** ngay bên dưới, in `✓ Đạt` khi làm đúng. Ô kiểm tra báo `✗` thì đọc thông báo, sửa, chạy lại.

## 3. Tra cứu offline: `?`, `help()` và docstring

Ngày thi không có internet và không được dùng AI. Mọi thắc mắc về một hàm (tên tham số, giá trị được phép, giá trị mặc định) đều tra được ngay trong máy, vì mỗi hàm của scikit-learn, pandas, numpy đều có **docstring**: đoạn hướng dẫn viết sẵn bên trong hàm.

| Gõ | Python trả về | Dùng khi |
| --- | --- | --- |
| `pd.read_` rồi **Tab** | các tên bắt đầu bằng `read_` | nhớ mang máng tên hàm |
| `SimpleImputer(` rồi **Shift+Tab** | chữ ký hàm, đoạn đầu docstring | xem nhanh tên tham số và mặc định |
| `SimpleImputer?` | chữ ký + docstring đầy đủ | đọc kỹ một tham số |
| `SimpleImputer??` | mã nguồn | xem hàm làm gì bên trong |
| `help(SimpleImputer)` | docstring đầy đủ | chạy được cả ngoài Jupyter (script, terminal) |
| `dir(pd.DataFrame)` | mọi thuộc tính và phương thức | tìm phương thức của một đối tượng |

`?` và `??` chỉ chạy trong Jupyter/IPython. Trong VS Code, di chuột lên tên hàm để xem như Shift+Tab. Phải `import` hàm trước khi tra.

**Đọc docstring theo thứ tự.** Docstring của scikit-learn và pandas có chung bố cục:
1. **Init signature / Signature**: tên tham số và giá trị mặc định.
2. **Parameters**: kiểu dữ liệu, các giá trị được phép, ý nghĩa của từng tham số. Ví dụ phần `strategy` của `SimpleImputer` ghi rõ `"median"` chỉ dùng cho cột số, cột chữ phải dùng `"most_frequent"`.
3. **Attributes**: những thứ có sau khi `fit`, tên kết thúc bằng dấu gạch dưới (`statistics_`, `categories_`).
4. **See Also**: các hàm gần giống, giúp tìm ra tên hàm khi chưa biết.
5. **Examples**: đoạn code chạy được, chép rồi sửa.

**Tra nhanh những thứ hay quên khi thi:**

```python
from sklearn.metrics import get_scorer_names
get_scorer_names()                            # các chuỗi hợp lệ cho scoring=, ví dụ "neg_root_mean_squared_error"
pipe.get_params().keys()                      # tên tham số trong Pipeline, ví dụ "model__max_depth"
[m for m in dir(pd.DataFrame) if "na" in m]   # tìm phương thức có chữ "na": fillna, isna, dropna...
from sklearn.utils import all_estimators
all_estimators("regressor")                   # danh sách mọi mô hình hồi quy có trong sklearn
```

**Viết docstring cho hàm của mình.** Các hàm trong bộ template cá nhân (ví dụ `kiem_tra_file_nop`) nên có docstring ngắn ngay dưới dòng `def`: hàm làm gì, tham số nào, trả về gì. Ngày thi gõ `kiem_tra_file_nop?` là xem lại được cách gọi.

```python
def kiem_tra_file_nop(sub, sample, target, chi_nhan=None):
    """Kiểm tra file nộp trước khi nộp; in HỢP LỆ hoặc danh sách lỗi.

    sub, sample: DataFrame file nộp và sample_submission. target: tên cột dự đoán.
    chi_nhan: các giá trị được phép, ví dụ [0, 1]. Trả về True nếu hợp lệ.
    """
    ...
```

## 4. Quy trình 8 bước (áp dụng cho mọi bài dữ liệu bảng)

| Bước | Việc làm | Câu lệnh chính |
| --- | --- | --- |
| 1 | Môi trường và seed | `SEED = 2026`, `random_state=SEED` ở mọi model và `KFold` |
| 2 | Đọc `train`, `test`, `sample_submission` | `pd.read_csv` |
| 3 | Kiểm tra nhanh | `shape`, `info()`, `isna().sum()`, `value_counts(normalize=True)` |
| 4 | Baseline ngây thơ | `DummyClassifier` / `DummyRegressor` |
| 5 | Chọn và phân loại cột | số, danh nghĩa, thứ bậc; bỏ cột định danh |
| 6 | Pipeline tiền xử lý | `SimpleImputer(add_indicator=True)`, `OneHotEncoder(handle_unknown="ignore")`, `ColumnTransformer` |
| 7 | Cross-validation, so mô hình | `StratifiedKFold` (phân loại) / `KFold` (hồi quy), `cross_validate` |
| 8 | Fit lại trên toàn bộ train, dự đoán, xuất file | `sample[["ID"]].merge(pred, on="ID", how="left")`, `to_csv(index=False)` |

Ở bước 3, trả lời bốn câu hỏi: kích thước, kiểu cột, giá trị thiếu, phân phối nhãn. Sau đó so `sample_submission.csv` với `test.csv` để trả lời ba câu: **file nộp có những cột nào và kiểu gì; test có sẵn cột ID không (nếu không thì tạo ID thế nào); thứ tự dòng có giống test không (nếu không thì phải ghép theo ID).**

**Bước 5–8 gồm bốn nhóm kỹ thuật.**

| Nhóm | Bước | Các việc |
| --- | --- | --- |
| Tiền xử lý | 5–6 | bỏ cột, phân loại cột, sửa kiểu dữ liệu, điền thiếu kèm cột cờ, mã hóa cột chữ, chuẩn hóa cột số |
| Tạo đặc trưng | 6 | ngày → ngày trong năm, khoảng cách giữa hai ngày, tỷ lệ (chia cho diện tích) |
| Huấn luyện | 7 | chọn cách chia CV, đi từ baseline đến mô hình, chống overfit, log-target |
| Hậu xử lý | 8 | đảo log, kẹp dự đoán về miền hợp lệ, đúng nhãn và đúng kiểu, ghép theo ID, kiểm tra file nộp |

### 4.1. Tiền xử lý (bước 5–6): 7 việc

| | Việc cần làm | Vì sao | Công cụ | Làm ở đâu |
| --- | --- | --- | --- | --- |
| 1 | Bỏ cột không dùng | ID, nhãn, cột lộ đáp án không giúp dự đoán | `drop(columns=[...])` | pandas |
| 2 | Phân loại từng cột | mỗi loại một cách xử lý | số / danh nghĩa / thứ bậc / ngày | pandas |
| 3 | Sửa kiểu dữ liệu | mô hình không đọc được chuỗi ngày, số lưu dạng chữ | `pd.to_datetime(...).dt.dayofyear`, `pd.to_numeric(..., errors="coerce")` | pandas |
| 4 | Điền giá trị thiếu | phần lớn mô hình báo lỗi khi gặp NaN | `SimpleImputer(add_indicator=True)` | Pipeline |
| 5 | Mã hóa cột chữ | mô hình chỉ nhận số | `OneHotEncoder(handle_unknown="ignore")`, `OrdinalEncoder` | Pipeline |
| 6 | Chuẩn hóa cột số | KNN, hồi quy logistic nhạy với thang đo; cây thì không | `StandardScaler` | Pipeline |
| 7 | Ghép các nhánh | một đối tượng duy nhất để fit/predict | `ColumnTransformer` + `Pipeline` | Pipeline |

Việc 1–3 không học gì từ dữ liệu nên làm bằng pandas, viết thành **một hàm** dùng cho cả train và test. Việc 4–7 có `fit` (học trung vị, danh mục, trung bình, độ lệch chuẩn) nên **bắt buộc** nằm trong `Pipeline`; đặt ngoài Pipeline thì cross-validation bị rò rỉ dữ liệu.

Ví dụ tác động của chuẩn hóa trên Financial Inclusion (accuracy CV 5 fold): KNN 0,8751 → 0,8850 (F1 0,35 → 0,46); hồi quy logistic 0,8830 → 0,8832 nhưng hết cảnh báo `ConvergenceWarning` và chạy nhanh gấp 10 lần; RandomForest không đổi (0,8868).

### 4.2. Tạo đặc trưng (bước 6)

Tạo đặc trưng là thêm cột mới chứa thông tin mà mô hình khó tự tính ra từ các cột sẵn có. Ba kiểu dưới đây đều làm được trong hàm `tao_dac_trung(df)` gọi cho cả train và test:

```python
def tao_dac_trung(df):        # bài Yield
    df = df.copy()
    d = {c: pd.to_datetime(df[c], errors="coerce") for c in DATE_COLS}
    for c in DATE_COLS:                                   # ngày trong năm
        df[c + "_doy"] = d[c].dt.dayofyear
    df["ngay_sinh_truong"] = (d["Harv_date"]              # khoảng cách hai ngày
                              - d["SeedingSowingTransplanting"]).dt.days
    df["urea_moi_acre"] = df["BasalUrea"] / df["Acre"]    # tỷ lệ
    return df.drop(columns=DATE_COLS)
```

Đặc trưng hợp lý chưa chắc làm điểm tốt lên. Trên bài Yield (RandomForest + log-target, RMSE CV 5 fold):

| Đặc trưng | RMSE CV |
| --- | --- |
| Chỉ ngày trong năm của 5 cột ngày | 465 |
| Thêm 3 cột khoảng cách ngày | 465 |
| Thêm tiếp 7 cột tỷ lệ theo `Acre` | 468 |

RMSE từng fold dao động từ 205 đến 638, nên chênh vài đơn vị chưa nói lên điều gì. Quy tắc: **đo bằng CV rồi mới giữ**, ghi mỗi lần thử vào log.

Đặc trưng không dùng nhãn (như ba kiểu trên) đặt trong hàm pandas. Đặc trưng dùng nhãn hoặc học từ dữ liệu, như target encoding hay thống kê theo nhóm, phải fit trong từng fold.

### 4.3. Huấn luyện (bước 7): các quyết định cần đưa ra

| Quyết định | Cách làm |
| --- | --- |
| Cách chia CV | `StratifiedKFold(5)` cho phân loại, `KFold(5)` cho hồi quy |
| Thứ tự thử mô hình | Dummy → Logistic/Ridge → RandomForest |
| Chống overfit | `min_samples_leaf=3`: accuracy CV 0,867 → 0,887 |
| Biến đổi nhãn | log-target khi nhãn lệch: RMSE Yield 500 → 465 |
| Lớp mất cân bằng | theo dõi F1 bên cạnh accuracy |
| Chọn bản tốt nhất | ghi log; chênh nhỏ hơn độ lệch giữa các fold thì chưa chắc là thật |
| Bản cuối | fit lại trên **toàn bộ** train |

Mỗi lần chỉ đổi **một** thứ, giữ nguyên đối tượng `cv`, ghi kết quả vào log.

### 4.4. Hậu xử lý (bước 8): từ dự đoán thô đến cột nộp đúng

| Việc | Khi nào | Code |
| --- | --- | --- |
| Đảo biến đổi nhãn | đã học trên log(1+y) | `np.expm1(pred)`, hoặc dùng `TransformedTargetRegressor` để tự đảo |
| Kẹp về miền hợp lệ | hồi quy ra giá trị vô lý (âm, quá lớn) | `np.clip(pred, 0, y.max())` |
| Đổi ngưỡng | phân loại cần recall hoặc F1 cao | `(proba >= 0.3).astype(int)` |
| Đúng nhãn, đúng kiểu | theo `sample_submission`: 0/1, Yes/No, số nguyên | `.astype(int)`, `.map({1: "Yes", 0: "No"})` |
| Ghép theo ID | luôn luôn | `sample[["ID"]].merge(pred, on="ID", how="left")` |
| Kiểm tra file | luôn luôn | `kiem_tra_file_nop(sub, sample, ...)` |

Ví dụ kẹp: trên bài Yield, Ridge + log-target có một fold dự đoán tới 1,2 triệu (mô hình tuyến tính ngoại suy log hơi lớn, đảo log thì bùng nổ), RMSE CV 10 487. Kẹp dự đoán vào [0, max của nhãn train] còn 787.

## 5. Bài live-code: Financial Inclusion in Africa

- Dự đoán `bank_account` (1 = có tài khoản ngân hàng) của 4.705 người trong test, từ 11 đặc trưng khảo sát.
- Điểm: accuracy (theo dõi thêm F1). Đoán toàn 0 đã được 0,859 vì 86% không có tài khoản.
- Bẫy định dạng: `ID` nộp có dạng `"uniqueid_1 x Kenya"`, vì `uniqueid` lặp giữa các nước. Thứ tự dòng của `sample_submission` **khác** `test.csv`.

Kết quả tham khảo (CV 5 fold, seed 2026):

| Mô hình | Accuracy CV | F1 CV |
| --- | --- | --- |
| Dummy | 0,8592 | 0,000 |
| LogisticRegression | 0,8832 | 0,442 |
| RandomForest mặc định | 0,8670 | 0,451 |
| RandomForest, `min_samples_leaf=3` | **0,8868** | 0,445 |

File nộp của mô hình cuối được 0,8891 trên test ẩn. Cùng các dự đoán đó, nếu dán cạnh cột ID theo vị trí (không ghép theo ID) thì chỉ được **0,808**, thấp hơn đoán toàn 0.

## 6. Bài tự làm trên lớp: Yield Estimation

**Đề.** Dự đoán sản lượng lúa `Yield` của 774 nông hộ ở Bihar (Ấn Độ) từ hơn 40 biến canh tác. Metric **RMSE**, càng nhỏ càng tốt. Nộp file `ID, Yield`.

| Thứ tự | Việc cần xong | Bài trong notebook |
| --- | --- | --- |
| 1 | Đọc dữ liệu, trả lời 4 câu hỏi kiểm tra nhanh | Bài 1 |
| 2 | Đổi 5 cột ngày thành ngày trong năm; dựng `ColumnTransformer` | Bài 2, 3 |
| 3 | RMSE CV của Dummy, Ridge, RandomForest | Bài 4 |
| 4 | Thử log-target bằng `TransformedTargetRegressor` | Bài 5 |
| 5 | File nộp hợp lệ trong `submissions/` | Bài 6 |

**Gợi ý khi kẹt ở một bước:** bỏ bớt cột khó (cột ngày, cột chữ nhiều giá trị) để đi tiếp. File nộp hợp lệ quan trọng hơn mô hình đẹp.

**Tiêu chí đạt:** có file nộp hợp lệ và RMSE CV dưới 500 (Dummy khoảng 660). Mức tốt: dưới 470.

Những điểm cần để ý trong dữ liệu:
- Nhiều cột thiếu 44–70% → dùng `add_indicator=True`.
- File gốc có hai cột cùng tên, pandas đổi cột sau thành `MineralFertAppMethod.1`.
- `Yield` lệch phải rất mạnh (trung vị 425, max 16.800, skew ≈ 9,8); 97 dòng có `Yield < 20`.
- RMSE giữa các fold chênh nhau nhiều (khoảng 200 đến 640) vì vài hộ có sản lượng cực lớn.

## 7. Bốn lỗi hay gặp và cách tránh

| Lỗi | Dấu hiệu | Cách sửa |
| --- | --- | --- |
| Fit scaler/encoder trên cả train lẫn test (rò rỉ dữ liệu) | CV đẹp bất thường, điểm thật thấp hơn | Đặt mọi bước có `fit` vào `Pipeline`; test chỉ đi qua `predict` |
| Sai thứ tự hoặc thiếu cột ID | File hợp lệ nhưng điểm gần như đoán bừa | Ghép theo ID bằng `merge` với `sample`; luôn `to_csv(index=False)` |
| Sai kiểu cột dự đoán | Cổng nộp báo lỗi, hoặc chấm sai | Đọc metric: cần 0/1, nhãn chữ hay xác suất? So với `sample` |
| Quên đảo log khi xuất kết quả | Dự đoán cỡ 6 thay vì cỡ vài trăm; RMSE 787 thay vì 310 | Dùng `TransformedTargetRegressor`, hoặc `np.expm1` khi dự đoán; xem `sub.describe()` |

**Checklist trước mỗi lần nộp:**

- [ ] Tên và thứ tự cột giống `sample_submission`
- [ ] Số dòng bằng `len(sample)`, tập ID trùng `sample` (ghép bằng `merge`)
- [ ] Không có NaN, không có giá trị vô lý (âm, ngoài 0/1)
- [ ] Đúng kiểu và đúng thang (đã đảo log)
- [ ] `index=False`, tên file có điểm CV

Mục 1–3 đã có trong hàm `kiem_tra_file_nop` ở notebook 01. Chép hàm này vào bộ template cá nhân.

## 8. Tự học sau buổi

Các kỹ thuật mới cần cho bài tự học (`TimeSeriesSplit`, `GroupKFold`, `cross_val_predict`, chỉ số theo nhóm, ngưỡng phân loại, `class_weight`) được giải thích kèm code chạy thử trong **`Tai_lieu_tu_hoc_Buoi01.md`**. Đọc tài liệu đó trước khi làm hai bài dưới.

- [ ] **Gõ lại pipeline Buổi 1 từ đầu**, nhiều lần. Đóng mọi ghi chép, làm lại notebook 01 trên một notebook trắng; chỉ được tra docstring. Lặp lại đến khi không còn bước nào bị kẹt.

  | Lần | Ngày | Bước bị kẹt | Đã tra gì để gỡ |
  | --- | --- | --- | --- |
  | 1 | | | |
  | 2 | | | |
  | 3 | | | |

- [ ] **CO₂ Prediction** (hồi quy, metric RMSE). Dữ liệu ở `data/co2_prediction/`: lượng phát thải CO₂ (`emission`) theo tuần tại 497 địa điểm ở Rwanda, kèm khoảng 70 cột đo từ vệ tinh Sentinel-5P (SO₂, CO, NO₂, mây, ...). Một địa điểm = một cặp `latitude`, `longitude`.
  - **Đề gốc** ([Zindi – Carbon Dioxide Prediction Challenge](https://zindi.africa/competitions/carbon-dioxide-prediction-challenge)): học năm 2019–2021, dự đoán năm 2022. Năm 2022 không công bố nhãn.
  - **Lớp tự tạo test ẩn theo đúng tinh thần đó:** `train.csv` gồm năm 2019–2020, test ẩn là toàn bộ năm 2021. Giáo viên giữ nhãn và chấm bằng RMSE.

  Các bước:
  1. **Đề tách test thế nào?** Test thuộc năm nào so với train? Bao nhiêu % dòng test thuộc địa điểm chưa có trong train?
  2. **So ba cách chia** với cùng một mô hình và ba cột `latitude`, `longitude`, `week_no` (code dưới).
  3. **Thêm các cột vệ tinh.** Đo lại bằng cách chia ngẫu nhiên và cách chia theo thời gian. Hai cách có cùng kết luận "thêm cột thì tốt hơn hay kém đi" không? Chọn bộ cột để nộp. Bước này chạy lâu hơn nhiều (có thể tới khoảng 10 phút), không cần chạy `GroupKFold`.
  4. **Làm trọn tới file nộp:** ghép dự đoán vào `sample_submission` theo `ID`, chạy `kiem_tra_file_nop`.

  ```python
  import pandas as pd
  from sklearn.ensemble import RandomForestRegressor
  from sklearn.model_selection import KFold, TimeSeriesSplit, GroupKFold, cross_val_score
  SEED = 2026
  D = "../data/co2_prediction/"
  train, test = pd.read_csv(D + "train.csv"), pd.read_csv(D + "test.csv")

  # Bước 1: đề tách test thế nào?
  dia_diem = lambda d: d["latitude"].astype(str) + "_" + d["longitude"].astype(str)
  print("năm train:", sorted(train["year"].unique()), "| năm test:", sorted(test["year"].unique()))
  print(f"{(~dia_diem(test).isin(dia_diem(train))).mean():.0%} dòng test ở địa điểm mới")

  # Bước 2: ba cách chia. TimeSeriesSplit cần dữ liệu xếp đúng thứ tự thời gian.
  df = train.sort_values(["year", "week_no"]).reset_index(drop=True)
  X, y = df[["latitude", "longitude", "week_no"]], df["emission"]
  pipe = RandomForestRegressor(n_estimators=100, min_samples_leaf=3, n_jobs=-1, random_state=SEED)
  for ten, cv, g in [("ngẫu nhiên", KFold(5, shuffle=True, random_state=SEED), None),
                     ("thời gian", TimeSeriesSplit(5), None),
                     ("địa điểm", GroupKFold(5), dia_diem(df))]:
      s = -cross_val_score(pipe, X, y, cv=cv, groups=g, scoring="neg_root_mean_squared_error")
      print(f"{ten:10s} RMSE = {s.mean():.2f} ± {s.std():.2f}")
  ```

  Ghi nhận xét, trả lời ba câu:
  - Cách chia nào giống cách lớp tách test ẩn nhất? Dựa vào kết quả bước 1.
  - Vì sao `GroupKFold` theo địa điểm cho RMSE lớn hơn hẳn? Con số đó có dùng được để ước lượng điểm test ẩn của bài này không?
  - Ở bước 3, nếu hai cách chia cho kết luận khác nhau, tin cách nào? Vì sao?

  (Xem mục 1–3 của `Tai_lieu_tu_hoc_Buoi01.md`.)

- [ ] **Sai số theo nhóm trên Financial Inclusion**: làm notebook `hs/03_tu_hoc_sai_so_theo_nhom.ipynb`. Tính recall, precision, F1 và số mẫu theo giới tính và theo nông thôn/thành thị; giải thích nhóm nào bị dự đoán kém hơn và vì sao; thử ngưỡng riêng theo nhóm hoặc `class_weight="balanced"` (xem mục 4–7 của `Tai_lieu_tu_hoc_Buoi01.md`).

- [ ] **Luyện tra cứu offline** (mục 3): gõ `OneHotEncoder?`, `SimpleImputer?`, `cross_val_score?`, `TimeSeriesSplit?` và tìm trong phần Parameters: `handle_unknown` nhận những giá trị nào, `add_indicator` làm gì, `scoring` nhận chuỗi nào (`get_scorer_names()`), `gap` dùng khi nào. Thêm docstring cho mọi hàm trong bộ template cá nhân.

- [ ] **Nhật ký lỗi** (suốt quá trình): mỗi lỗi một dòng.

  | Ngày | Lỗi (dòng cuối của traceback) | Nguyên nhân | Cách sửa |
  | --- | --- | --- | --- |
  | | `ValueError: Found unknown categories ...` | test có giá trị chưa gặp ở train | `OneHotEncoder(handle_unknown="ignore")` |

### Nộp trước Buổi 2

1. Notebook CO₂: điểm validation của **ba cách chia**, kết quả bước 3, file nộp (tên kèm điểm CV) và câu trả lời cho ba câu hỏi.
2. Bảng recall, F1, số mẫu theo từng nhóm trên Financial Inclusion, kèm giải thích và kết quả thử giảm chênh lệch.
