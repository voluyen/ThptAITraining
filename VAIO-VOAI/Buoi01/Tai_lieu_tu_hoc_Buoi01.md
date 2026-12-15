# Tài liệu tự học – Buổi 1: các kỹ thuật mới cho bài tự học

Bài tự học sau Buổi 1 dùng năm kỹ thuật chưa học trên lớp. Tài liệu này giải thích từng kỹ thuật: **là gì, khi nào dùng, dùng thế nào, lỗi hay gặp**. Mọi đoạn code đều chạy được với scikit-learn 1.6 (đoạn nào dùng `train`, `X`, `y`, `pipe` thì nối tiếp phần dựng lại pipeline Financial Inclusion ở mục 4).

| Kỹ thuật | Giải quyết vấn đề gì | Dùng ở bài |
| --- | --- | --- |
| `TimeSeriesSplit` | test là giai đoạn **sau** train | CO₂ Prediction |
| `GroupKFold` | test là **nhóm mới** (địa điểm, người chưa có trong train) | CO₂ Prediction (để so sánh) |
| `cross_val_predict` | cần dự đoán trung thực cho **mọi** dòng train để phân tích lỗi | Notebook 03 |
| Chỉ số theo nhóm | con số trung bình che mất nhóm bị dự đoán kém | Notebook 03 |
| Ngưỡng phân loại, `class_weight` | lớp dương hiếm, mô hình bỏ sót nhiều (recall thấp) | Notebook 03 |

Tra thêm ngay trong máy, không cần internet: `TimeSeriesSplit?`, `GroupKFold?`, `cross_val_predict?`, `help(RandomForestClassifier)` (tìm `class_weight` trong phần Parameters).

---

## 1. Nguyên tắc chung: chia validation giống cách đề tách test

Cross-validation chỉ dự báo đúng điểm thật khi phần chấm trong mỗi fold **giống test** về cách được tách ra.

| Đề tách test thế nào | Dấu hiệu trong dữ liệu | Cách chia |
| --- | --- | --- |
| Ngẫu nhiên | ngày và nhóm của test trộn lẫn với train | `KFold(shuffle=True)`, phân loại thì `StratifiedKFold` |
| Theo thời gian | `test["date"].min()` lớn hơn `train["date"].max()` | `TimeSeriesSplit` |
| Theo nhóm | phần lớn nhóm (địa điểm, người) của test không có trong train | `GroupKFold` |

Kiểm tra nhanh trước khi chọn:

```python
print(train["date"].min(), train["date"].max(), "|", test["date"].min(), test["date"].max())
moi = ~test["location"].isin(train["location"])
print(f"{moi.mean():.0%} dòng test thuộc địa điểm chưa có trong train")
```

(Đổi `date`, `location` thành tên cột đúng của đề.)

**Ví dụ mô phỏng.** 20 địa điểm × 60 ngày; mỗi địa điểm có một mức CO₂ riêng mà các cột khác không giải thích được, và CO₂ tăng nhẹ theo thời gian. Cùng một mô hình RandomForest, ba cách chia cho ba điểm rất khác nhau:

| Cách chia | RMSE CV |
| --- | --- |
| `KFold` ngẫu nhiên | 1,25 ± 0,05 |
| `TimeSeriesSplit` | 1,62 ± 0,34 |
| `GroupKFold` theo địa điểm | 2,63 ± 0,93 |

Chia ngẫu nhiên cho điểm đẹp nhất vì mô hình đã "nhìn thấy" từng địa điểm và từng giai đoạn khi học. Nếu đề tách test theo địa điểm, điểm thật sẽ gần 2,6 chứ không phải 1,25. Code của ví dụ:

```python
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold, TimeSeriesSplit, GroupKFold, cross_val_score

SEED = 2026
rng = np.random.default_rng(SEED)
n_dd, n_ngay = 20, 60                                   # 20 địa điểm, 60 ngày
dd = pd.DataFrame({"location": range(n_dd), "lat": rng.uniform(10, 22, n_dd),
                   "lon": rng.uniform(102, 109, n_dd), "hieu_ung": rng.normal(0, 3, n_dd)})
df = dd.merge(pd.DataFrame({"ngay": range(n_ngay)}), how="cross")
df["nhiet_do"] = 25 + 5 * np.sin(df["ngay"] / 9) + rng.normal(0, 1, len(df))
df["co2"] = df["hieu_ung"] + 0.8 * df["nhiet_do"] + 0.05 * df["ngay"] + rng.normal(0, 1, len(df))
df = df.sort_values(["ngay", "location"]).reset_index(drop=True)   # sắp theo thời gian

X, y = df[["lat", "lon", "nhiet_do", "ngay"]], df["co2"]
model = RandomForestRegressor(200, random_state=SEED, n_jobs=-1)
for ten, cv, g in [("KFold ngẫu nhiên", KFold(5, shuffle=True, random_state=SEED), None),
                   ("TimeSeriesSplit", TimeSeriesSplit(5), None),
                   ("GroupKFold", GroupKFold(5), df["location"])]:
    s = -cross_val_score(model, X, y, cv=cv, groups=g, scoring="neg_root_mean_squared_error")
    print(f"{ten:18s} RMSE = {s.mean():.2f} ± {s.std():.2f}")
```

---

## 2. `TimeSeriesSplit`: học quá khứ, chấm tương lai

**Là gì.** Chia dữ liệu thành `n_splits + 1` khối liên tiếp **theo thứ tự dòng**. Lần thứ k học trên k khối đầu và chấm trên khối thứ k + 1. Phần chấm luôn nằm **sau** phần học.

```python
import numpy as np
from sklearn.model_selection import TimeSeriesSplit

tss = TimeSeriesSplit(n_splits=4)
for hoc, cham in tss.split(np.arange(12)):
    print(hoc, cham)
# [0 1 2 3] [4 5]
# [0 1 2 3 4 5] [6 7]
# [0 1 2 3 4 5 6 7] [8 9]
# [0 1 2 3 4 5 6 7 8 9] [10 11]
```

**Khi nào dùng.** Đề dự báo cho giai đoạn sau dữ liệu train (tháng sau, năm sau). Nếu chia ngẫu nhiên, mô hình được học cả ngày hôm trước lẫn hôm sau của một ngày đang chấm, nên điểm CV đẹp hơn thực tế.

**Dùng thế nào.**

```python
train = train.sort_values("date").reset_index(drop=True)   # BẮT BUỘC: sắp xếp trước
y = train[TARGET]
X = train.drop(columns=[TARGET, "ID"])                     # cột ngày đã đổi thành số ở bước tiền xử lý
cv = TimeSeriesSplit(n_splits=5)
s = -cross_val_score(pipe, X, y, cv=cv, scoring="neg_root_mean_squared_error")
print(s.round(3), s.mean().round(3))                       # xem từng fold, không chỉ trung bình
```

Các tham số đáng biết (đọc trong `TimeSeriesSplit?`):
- `n_splits`: số lần chia (mặc định 5).
- `gap`: bỏ `gap` dòng giữa phần học và phần chấm. Dùng khi đề dự báo trước một khoảng, ví dụ dự báo cho 7 ngày sau.
- `test_size`: số dòng mỗi phần chấm. `max_train_size`: giới hạn số dòng học (chỉ học dữ liệu gần đây).

**Lỗi hay gặp.**
- **Quên sắp xếp.** `TimeSeriesSplit` không đọc cột ngày, nó chỉ nhìn thứ tự dòng. Dữ liệu chưa sắp xếp thì phép chia vô nghĩa.
- **Sắp xếp `train` sau khi đã tách `X`, `y`.** Phải sắp xếp `train` trước rồi mới tạo `X`, `y`, để hai bảng cùng thứ tự.
- **Chỉ nhìn trung bình.** Fold đầu học ít dữ liệu nên thường kém hơn; điểm các fold sau gần với điểm thật hơn.
- **Dùng với `cross_val_predict`.** Không được: dòng thuộc khối đầu không bao giờ được chấm, nên `cross_val_predict` báo lỗi `cross_val_predict only works for partitions`.

---

## 3. `GroupKFold`: mỗi nhóm nằm trọn trong một fold

**Là gì.** Mọi dòng có cùng giá trị `groups` luôn nằm cùng một phía: hoặc cùng ở phần học, hoặc cùng ở phần chấm.

```python
import numpy as np
from sklearn.model_selection import GroupKFold

groups = np.array(list("AABBBCCDDDEE"))
for hoc, cham in GroupKFold(n_splits=3).split(np.arange(12), groups=groups):
    print("học:", "".join(sorted(set(groups[hoc]))), "| chấm:", "".join(sorted(set(groups[cham]))))
# học: BCE | chấm: AD
# học: ACDE | chấm: B
# học: ABD | chấm: CE
```

**Khi nào dùng.** Dữ liệu có nhiều dòng cho cùng một đối tượng (một trạm đo, một nông hộ, một bệnh nhân) và test chứa đối tượng **mới**. Chia ngẫu nhiên thì cùng một trạm có mặt ở cả phần học lẫn phần chấm: mô hình "nhớ" đặc điểm riêng của trạm qua các cột như tọa độ, nên CV lạc quan.

**Dùng thế nào.**

```python
from sklearn.model_selection import GroupKFold, cross_val_score
cv = GroupKFold(n_splits=5)
s = -cross_val_score(pipe, X, y, cv=cv, groups=train["location"],
                     scoring="neg_root_mean_squared_error")
```

**Lỗi hay gặp.**
- **Truyền `groups` sai chỗ.** `groups` là tham số của `cross_val_score` / `cross_validate` / `split`, không phải của `GroupKFold(...)`. Quên truyền thì sklearn báo `The 'groups' parameter should not be None`.
- **Số nhóm ít hơn `n_splits`.** Có 4 địa điểm thì chỉ chia được tối đa 4 fold.
- **Để cột nhóm làm đặc trưng.** Nếu test toàn nhóm mới, cột mã nhóm (`location` dạng ID) không giúp gì cho test; cân nhắc bỏ khỏi `X`.
- Bài phân loại cần giữ tỷ lệ nhãn giữa các fold: dùng `StratifiedGroupKFold`.
- Từ scikit-learn 1.6, `GroupKFold` có thêm `shuffle` (mặc định `False`); để mặc định thì chạy lại luôn ra cùng các fold.

---

## 4. `cross_val_predict`: dự đoán out-of-fold

**Là gì.** Với mỗi fold, học trên các fold còn lại rồi dự đoán cho fold đó. Ghép lại được **một dự đoán cho mọi dòng train**, và mỗi dự đoán đến từ một mô hình **chưa học** dòng đó (dự đoán out-of-fold, viết tắt OOF).

| | `cross_val_score` | `cross_val_predict` |
| --- | --- | --- |
| Trả về | một điểm cho mỗi fold | một dự đoán cho mỗi dòng |
| Dùng để | so sánh mô hình | phân tích lỗi: theo nhóm, theo ngưỡng, xem dòng nào sai |

Dựng lại pipeline Financial Inclusion (giống notebook 01), rồi lấy xác suất OOF:

```python
import numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_predict

SEED = 2026
train = pd.read_csv("data/financial_inclusion/train.csv")
y = train["bank_account"]
X = train.drop(columns=["bank_account", "uniqueid"])
num_cols = ["household_size", "age_of_respondent", "year"]
cat_cols = ["country", "location_type", "cellphone_access", "gender_of_respondent",
            "relationship_with_head", "marital_status", "job_type"]
edu_order = ["No formal education", "Primary education", "Secondary education",
             "Vocational/Specialised training", "Tertiary education", "Other/Dont know/RTA"]
pre = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median", add_indicator=True)),
                      ("sc", StandardScaler())]), num_cols),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), cat_cols),
    ("ord", OrdinalEncoder(categories=[edu_order], handle_unknown="use_encoded_value",
                           unknown_value=-1), ["education_level"])])
pipe = Pipeline([("pre", pre), ("model", RandomForestClassifier(
    n_estimators=300, min_samples_leaf=3, random_state=SEED, n_jobs=-1))])

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
p_oof = cross_val_predict(pipe, X, y, cv=cv, method="predict_proba")[:, 1]   # xác suất lớp 1
y_oof = (p_oof >= 0.5).astype(int)
```

**Vì sao không dùng `pipe.fit(X, y)` rồi `pipe.predict(X)`?** Mô hình đã thấy đáp án của chính các dòng đó, nên điểm quá lạc quan:

| RandomForest, Financial Inclusion | Accuracy | Recall lớp 1 |
| --- | --- | --- |
| `fit(X, y)` rồi `predict(X)` | 0,906 | 0,411 |
| `cross_val_predict` | 0,887 | 0,323 |

**Lỗi hay gặp.**
- Quên `method="predict_proba"` khi cần xác suất: mặc định trả về nhãn 0/1, không đổi ngưỡng được.
- `predict_proba` trả về hai cột (lớp 0, lớp 1); lấy `[:, 1]` cho lớp 1.
- Chỉ dùng với cách chia mà mỗi dòng được chấm đúng một lần (`KFold`, `StratifiedKFold`, `GroupKFold`), không dùng với `TimeSeriesSplit`.

---

## 5. Chỉ số theo nhóm

**Vì sao cần.** Một con số trung bình có thể che mất một nhóm bị dự đoán kém. Ví dụ minh họa:

| Nhóm | Số người có tài khoản | Mô hình bắt được | Recall |
| --- | --- | --- | --- |
| A | 5 | 4 | 0,8 |
| B | 5 | 2 | 0,4 |
| Chung | 10 | 6 | 0,6 |

Recall chung 0,6 nghe được, nhưng nhóm B bị bỏ sót 60%.

**Dùng thế nào.** Tính chỉ số trên dự đoán OOF, tách theo từng giá trị của cột nhóm:

```python
from sklearn.metrics import precision_score, recall_score, f1_score

y_pred = pd.Series(y_oof, index=train.index)
for g, idx in train.groupby("location_type").groups.items():
    yt, yp = y[idx], y_pred[idx]
    print(f"{g:6s} n={len(idx):5d}  tỷ lệ có TK={yt.mean():.3f}  "
          f"P={precision_score(yt, yp):.3f}  R={recall_score(yt, yp):.3f}  F1={f1_score(yt, yp):.3f}")
```

Luôn báo cáo kèm:
- **Số mẫu** `n` của mỗi nhóm. Nhóm chỉ vài chục mẫu thì chênh lệch có thể do ngẫu nhiên.
- **Tỷ lệ dương thật** của mỗi nhóm. Nhóm có ít người có tài khoản thường bị mô hình bỏ sót nhiều hơn: mô hình học được rằng "nhóm này thường không có", và xác suất dự đoán ít khi vượt 0,5.

---

## 6. Ngưỡng phân loại

**Là gì.** `predict()` của bộ phân loại hai lớp chính là `predict_proba()[:, 1] >= 0.5`. Con số 0,5 không phải lúc nào cũng đúng: khi lớp dương hiếm (14% ở Financial Inclusion), xác suất ít khi vượt 0,5 nên mô hình bỏ sót nhiều.

Hạ ngưỡng thì đoán 1 nhiều hơn: recall tăng, precision giảm. Kết quả trên dự đoán OOF của RandomForest:

| Ngưỡng | Accuracy | Precision | Recall | F1 |
| --- | --- | --- | --- | --- |
| 0,5 | 0,887 | 0,72 | 0,32 | 0,45 |
| 0,4 | 0,885 | 0,63 | 0,44 | 0,52 |
| 0,3 | 0,870 | 0,54 | 0,56 | 0,55 |
| 0,2 | 0,828 | 0,43 | 0,70 | 0,53 |

```python
from sklearn.metrics import accuracy_score, f1_score
for t in [0.5, 0.4, 0.3, 0.2]:
    y_t = (p_oof >= t).astype(int)
    print(t, round(accuracy_score(y, y_t), 4), round(f1_score(y, y_t), 3))
```

**Chọn ngưỡng thế nào.**
- Theo **metric của đề**. Đề chấm accuracy thì ngưỡng 0,5 thường đã tốt nhất. Đề chấm F1 thì ngưỡng thấp hơn có lợi.
- Chọn trên **dự đoán OOF**, không bao giờ trên test (test không có nhãn, và nếu có thì là gian lận).
- Chọn ngưỡng rồi đánh giá lại trên **cùng** dữ liệu OOF thì con số hơi lạc quan. Cách trung thực hơn: chọn ngưỡng trên một nửa, đánh giá trên nửa còn lại.

```python
from sklearn.model_selection import train_test_split
idx_chon, idx_danh_gia = train_test_split(np.arange(len(y)), test_size=0.5,
                                          stratify=y, random_state=SEED)
nguong = np.arange(0.2, 0.61, 0.05)
t_tot = max(nguong, key=lambda t: f1_score(y.iloc[idx_chon], p_oof[idx_chon] >= t))
print("ngưỡng chọn:", round(t_tot, 2),
      "| F1 trên nửa còn lại:", round(f1_score(y.iloc[idx_danh_gia], p_oof[idx_danh_gia] >= t_tot), 3))
```

Khi nộp bài với ngưỡng mới: `pred = (best.predict_proba(X_test)[:, 1] >= t_tot).astype(int)`, nhớ kiểm tra file nộp vẫn chỉ có 0/1.

Scikit-learn 1.5 trở lên có sẵn `TunedThresholdClassifierCV`, tự chọn ngưỡng bằng cross-validation (đọc `TunedThresholdClassifierCV?`). Nên tự làm bằng tay trước để hiểu bản chất.

---

## 7. `class_weight="balanced"`

**Là gì.** Khi học, mỗi lỗi ở lớp hiếm bị phạt nặng hơn. Trọng số của lớp c là `n_mẫu / (số_lớp × n_mẫu_lớp_c)`. Financial Inclusion có 16 169 mẫu lớp 0 và 2 650 mẫu lớp 1, nên:

- lớp 0: 18 819 / (2 × 16 169) ≈ 0,58
- lớp 1: 18 819 / (2 × 2 650) ≈ 3,55

Mỗi lỗi bỏ sót người có tài khoản nặng gấp khoảng 6 lần lỗi đoán nhầm.

```python
pipe_bal = Pipeline([("pre", pre), ("model", RandomForestClassifier(
    n_estimators=300, min_samples_leaf=3, class_weight="balanced", random_state=SEED, n_jobs=-1))])
y_bal = cross_val_predict(pipe_bal, X, y, cv=cv)
```

Kết quả OOF: accuracy 0,837, precision 0,45, recall 0,66, F1 0,53. Gần giống hạ ngưỡng xuống khoảng 0,25–0,3.

| | Đổi ngưỡng | `class_weight="balanced"` |
| --- | --- | --- |
| Thay đổi gì | chỉ bước quyết định sau khi có xác suất | cách mô hình học |
| Có phải học lại không | không | có |
| Điều chỉnh mức độ | chọn ngưỡng bất kỳ | chỉ một mức (hoặc tự đặt dict trọng số) |

Mô hình nào hỗ trợ `class_weight`: tra docstring (`LogisticRegression?`, `RandomForestClassifier?`). Bài Notebook 03 yêu cầu thử cả hai cách và so sánh.

---

## 8. Tự kiểm tra

1. Đề cho dữ liệu đo 2019–2022, test là năm 2023. Chọn cách chia nào? Trước khi chia phải làm gì?
2. Đề có 30 trạm đo trong train, test là 10 trạm khác. Chia ngẫu nhiên thì điểm CV sẽ cao hơn hay thấp hơn điểm thật? Vì sao?
3. Vì sao không dùng `cross_val_predict` với `TimeSeriesSplit` được?
4. Recall chung 0,6 có đủ để kết luận mô hình tốt đều cho mọi nhóm không? Cần thêm thông tin gì?
5. Đề chấm accuracy. Có nên hạ ngưỡng xuống 0,3 không? Nếu đề chấm F1 thì sao?
