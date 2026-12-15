"""Sinh notebook Buổi 1: bản học viên (hs/) và bản giáo viên (gv/).

Chạy:  python build_notebooks.py          -> tạo notebook
       python build_notebooks.py --test   -> chạy toàn bộ bản gv để chắc lời giải và ô kiểm tra đều chạy được

Bản hs: ô bài tập để trống (có gợi ý và TODO), ô kiểm tra in "✓ Đạt" khi làm đúng.
Bản gv: cùng cấu trúc, ô bài tập có lời giải đầy đủ và ghi chú cho giáo viên.
"""
import json
import subprocess
import sys
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent


def md(t):
    return ("md", textwrap.dedent(t).strip("\n"))


def code(t):
    return ("code", textwrap.dedent(t).strip("\n"))


def gv_only(t):
    """Ô ghi chú chỉ có trong bản giáo viên."""
    return ("gv", textwrap.dedent(t).strip("\n"))


def ex(title, desc, stub, sol, test=""):
    d = lambda s: textwrap.dedent(s).strip("\n")
    return ("ex", title, d(desc), d(stub), d(sol), d(test))


SETUP = code('''
    import sys, time, warnings
    from pathlib import Path

    import numpy as np
    import pandas as pd
    import sklearn

    SEED = 2026                       # cố định seed: chạy lại ra đúng số cũ
    np.random.seed(SEED)
    DATA = Path("../data")            # notebook nằm trong hs/ hoặc gv/
    SUB_DIR = Path("../submissions")  # nơi lưu file nộp
    SUB_DIR.mkdir(exist_ok=True)

    def kiem_tra(dieu_kien, thong_bao="chưa đúng"):
        if not dieu_kien:
            raise AssertionError("✗ " + thong_bao)
        print("✓ Đạt")

''')

# =====================================================================
# Notebook 1: Financial Inclusion (live-code của giáo viên)
# =====================================================================
NB1 = dict(file="01_financial_inclusion_livecode", cells=[
md("""
# Buổi 1 · Live-code: Financial Inclusion (phân loại)

**Mục tiêu:** đi từ file CSV thô đến **một file nộp hợp lệ có điểm cross-validation**.

**Đề bài.** Dữ liệu khảo sát khoảng 23 nghìn người ở Kenya, Rwanda, Tanzania, Uganda. Dự đoán người đó **có tài khoản ngân hàng không** (`bank_account`: 1 = có, 0 = không).
- `train.csv`: có nhãn. `test.csv`: không có nhãn. `sample_submission.csv`: định dạng file nộp.
- Điểm: **accuracy** trên tập test ẩn (giáo viên chấm bằng `cham_diem.py`), xem thêm F1.

**Quy tắc:** tắt Copilot, ChatGPT và mọi trợ lý AI. Tra cứu bằng `?`, `help()` và docstring (mục 3 của phiếu hướng dẫn).

Quy trình 8 bước (giống slide):
1. Môi trường và seed · 2. Đọc dữ liệu · 3. Kiểm tra nhanh · 4. Baseline ngây thơ
5. Chọn và phân loại cột · 6. Pipeline tiền xử lý · 7. Cross-validation · 8. Huấn luyện lại, dự đoán, xuất file
"""),
md("## 1. Môi trường và seed\nChạy ô dưới: cố định seed, khai báo đường dẫn và hàm `kiem_tra` dùng cho các ô kiểm tra."),
SETUP,
md("""
### Tra cứu offline
`Tên?` hiện chữ ký và **docstring đầy đủ**, `Tên??` hiện mã nguồn, `help(Tên)` chạy được ở mọi nơi, **Shift+Tab** khi con trỏ nằm trong ngoặc hiện chữ ký hàm, **Tab** gợi ý tên.
Chạy ô dưới, đọc phần **Parameters**: tham số `strategy` nhận những giá trị nào? Giá trị nào dùng được cho cột chữ?
"""),
code('''
from sklearn.impute import SimpleImputer
SimpleImputer?
'''),
md("""
Cấu trúc thư mục bài làm nên dùng trong cả buổi học lẫn ngày thi:
```
Buoi01/
├── data/               # dữ liệu đề cho, KHÔNG sửa file gốc
├── hs/ hoặc gv/        # notebook
└── submissions/        # file nộp, tên có kèm điểm CV: fi_rf_cv0.887.csv
```
"""),
md("## 2. Đọc dữ liệu"),
ex("2.1 Đọc ba file", """
**Bài 2.1.** Đọc `train.csv`, `test.csv`, `sample_submission.csv` trong `DATA / "financial_inclusion"` vào `train`, `test`, `sample`. In `shape` của từng bảng.
""", '''
D = DATA / "financial_inclusion"
train = ...   # TODO
test = ...    # TODO
sample = ...  # TODO
''', '''
D = DATA / "financial_inclusion"
train = pd.read_csv(D / "train.csv")
test = pd.read_csv(D / "test.csv")
sample = pd.read_csv(D / "sample_submission.csv")
print(train.shape, test.shape, sample.shape)
train.head()
''', '''
kiem_tra(train.shape == (18819, 13) and test.shape == (4705, 12) and sample.shape == (4705, 2),
         "kiểm tra lại tên file và đường dẫn")
'''),
md("""
## 3. Kiểm tra nhanh (làm ở mọi bài thi)
Bốn câu hỏi: **bao nhiêu dòng/cột? cột nào số, cột nào chữ? thiếu ở đâu? nhãn phân bố thế nào?**
Sau đó so `sample_submission` với `test` (bài 3.1): nộp cột nào, ID tạo thế nào, thứ tự có giống không.
"""),
code('''
train.info()
'''),
code('''
print("Giá trị thiếu train:", train.isna().sum().sum(), "| test:", test.isna().sum().sum())
print(train.nunique().sort_values())
'''),
code('''
print(train["bank_account"].value_counts(normalize=True).round(3))
train.describe()
'''),
code('''
print("Cột của test thiếu so với train:", set(train.columns) - set(test.columns))
print(sample.head(3))
print(test[["uniqueid", "country"]].head(3))
'''),
ex("3.1 Ghép test với sample_submission", """
**Bài 3.1.** Cột `ID` trong `sample_submission` có dạng `"uniqueid_1 x Kenya"`, còn `test.csv` có hai cột riêng `uniqueid`, `country`.
Tạo cột `test["ID"]` đúng dạng đó, rồi kiểm tra **tập ID** của `test` và `sample` trùng nhau.

*Vì sao cần bước này?* `uniqueid` một mình **bị lặp** giữa các nước. Đọc kỹ `sample_submission` trước khi viết code.
""", '''
test["ID"] = ...   # TODO: ghép uniqueid + " x " + country
''', '''
print("uniqueid lặp trong test:", test["uniqueid"].duplicated().sum())
test["ID"] = test["uniqueid"] + " x " + test["country"]
print("Thứ tự test và sample có giống nhau?", (test["ID"].values == sample["ID"].values).all())
''', '''
kiem_tra(set(test["ID"]) == set(sample["ID"]), "ID phải có dạng 'uniqueid_1 x Kenya'")
'''),
gv_only("""
**GV:** nhấn mạnh thứ tự dòng của `sample_submission` **khác** `test.csv` (đề cố tình xáo). Ở cuối buổi sẽ thấy file nộp sai thứ tự vẫn hợp lệ nhưng điểm còn thấp hơn đoán toàn 0.
"""),
md("""
## 4. Baseline ngây thơ: luôn đoán lớp đông nhất
Mọi mô hình phải **thắng được** con số này mới có ý nghĩa.
"""),
code('''
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import StratifiedKFold, cross_validate

TARGET = "bank_account"
y = train[TARGET]
X = train.drop(columns=[TARGET, "uniqueid"])   # bỏ nhãn và cột định danh
X_test = test.drop(columns=["uniqueid", "ID"])

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
r = cross_validate(DummyClassifier(), X, y, cv=cv, scoring=["accuracy", "f1"])
print("Dummy: accuracy = %.4f, F1 = %.4f" % (r["test_accuracy"].mean(), r["test_f1"].mean()))
'''),
md("""
Accuracy 0,859 mà không học gì: lớp 0 chiếm 86%. Vì vậy ta theo dõi thêm **F1 của lớp 1**:
$$\\text{precision}=\\frac{TP}{TP+FP},\\quad \\text{recall}=\\frac{TP}{TP+FN},\\quad F_1=\\frac{2\\cdot\\text{precision}\\cdot\\text{recall}}{\\text{precision}+\\text{recall}}$$
"""),
md("""
### Bước 5–8: bốn nhóm kỹ thuật
| Nhóm | Bước | Các việc |
|---|---|---|
| Tiền xử lý | 5–6 | bỏ cột, phân loại cột, sửa kiểu, điền thiếu + cờ, mã hóa, chuẩn hóa |
| Tạo đặc trưng | 6 | ngày → ngày trong năm, khoảng cách hai ngày, tỷ lệ |
| Huấn luyện | 7 | chọn cách chia CV, baseline → mô hình, chống overfit, log-target |
| Hậu xử lý | 8 | đảo log, kẹp về miền hợp lệ, đúng nhãn và kiểu, ghép theo ID, kiểm tra file nộp |

Chi tiết từng nhóm: mục 4 của phiếu hướng dẫn.

### Tiền xử lý gồm 7 việc (bước 5–6)
| | Việc | Công cụ | Làm ở đâu |
|---|---|---|---|
| 1 | Bỏ cột không dùng (ID, nhãn) | `drop(columns=...)` | pandas |
| 2 | Phân loại cột: số / danh nghĩa / thứ bậc / ngày | | pandas |
| 3 | Sửa kiểu dữ liệu (chuỗi ngày, số dạng chữ) | `pd.to_datetime`, `pd.to_numeric` | pandas |
| 4 | Điền giá trị thiếu | `SimpleImputer(add_indicator=True)` | Pipeline |
| 5 | Mã hóa cột chữ | `OneHotEncoder`, `OrdinalEncoder` | Pipeline |
| 6 | Chuẩn hóa cột số | `StandardScaler` | Pipeline |
| 7 | Ghép các nhánh | `ColumnTransformer` + `Pipeline` | Pipeline |

Việc 1–3 không học gì từ dữ liệu: làm bằng pandas, cùng một hàm cho train và test. Việc 4–7 có `fit` nên **bắt buộc** nằm trong `Pipeline`.
Bài này không cần việc 3 (`year` đã là số); bài Yield có 5 cột ngày.
"""),
md("""
## 5. Chọn và phân loại cột
| Nhóm | Cột | Xử lý |
|---|---|---|
| Số | `household_size`, `age_of_respondent`, `year` | điền trung vị + cột cờ, chuẩn hóa |
| Danh nghĩa | `country`, `location_type`, ... , `job_type` | điền giá trị hay gặp nhất, one-hot |
| Thứ bậc | `education_level` | ordinal theo thứ tự học vấn |
"""),
code('''
print(sorted(train["education_level"].unique()))
'''),
ex("5.1 Ba danh sách cột", """
**Bài 5.1.** Tạo `num_cols`, `cat_cols`, `ord_cols` theo bảng trên (mọi cột của `X` phải nằm trong đúng một danh sách),
và `edu_order`: danh sách học vấn **từ thấp đến cao**, đặt `"Other/Dont know/RTA"` ở cuối.
""", '''
num_cols = [...]   # TODO
cat_cols = [...]   # TODO
ord_cols = ["education_level"]
edu_order = [...]  # TODO: 6 mức, thấp -> cao
''', '''
num_cols = ["household_size", "age_of_respondent", "year"]
cat_cols = ["country", "location_type", "cellphone_access", "gender_of_respondent",
            "relationship_with_head", "marital_status", "job_type"]
ord_cols = ["education_level"]
edu_order = ["No formal education", "Primary education", "Secondary education",
             "Vocational/Specialised training", "Tertiary education", "Other/Dont know/RTA"]
''', '''
kiem_tra(sorted(num_cols + cat_cols + ord_cols) == sorted(X.columns), "mỗi cột của X nằm trong đúng một danh sách")
kiem_tra(set(edu_order) == set(train["education_level"]) and edu_order[0] == "No formal education", "kiểm tra edu_order")
'''),
md("""
## 6. Pipeline tiền xử lý
**Điền thiếu kèm cột cờ.** Dữ liệu này không thiếu, nhưng test ở ngày thi có thể thiếu, nên pipeline luôn có bước điền. Xem `add_indicator=True` làm gì trên một bảng nhỏ:
"""),
code('''
from sklearn.impute import SimpleImputer

demo = pd.DataFrame({"tuoi": [20, np.nan, 40, 35], "so_nguoi": [3, 5, np.nan, 2]})
imp = SimpleImputer(strategy="median", add_indicator=True)
print(pd.DataFrame(imp.fit_transform(demo), columns=imp.get_feature_names_out()))
'''),
md("Cột cờ `missingindicator_*` = 1 ở dòng bị thiếu: mô hình biết dòng đó vốn thiếu, vì đôi khi **việc thiếu cũng là thông tin**.\n\n**One-hot và ordinal** trên cột học vấn:"),
code('''
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder

mau = train[["education_level"]].drop_duplicates().head(4)
oh = OneHotEncoder(sparse_output=False).fit(mau)
od = OrdinalEncoder(categories=[edu_order]).fit(mau)
print(pd.concat([mau.reset_index(drop=True),
                 pd.DataFrame(od.transform(mau), columns=["ordinal"]),
                 pd.DataFrame(oh.transform(mau), columns=oh.categories_[0])], axis=1))
'''),
md("**Chuẩn hóa** (`StandardScaler`): $z=(x-\\mu)/\\sigma$, với $\\mu$, $\\sigma$ học trên train. Cần cho KNN, hồi quy logistic (nhạy với thang đo); cây quyết định và RandomForest không cần."),
code('''
from sklearn.preprocessing import StandardScaler

demo = pd.DataFrame({"tuoi": [18, 30, 45, 90], "so_nguoi": [1, 3, 5, 8]})
sc = StandardScaler().fit(demo)
print("mu =", sc.mean_.round(2), "| sigma =", sc.scale_.round(2))
print(pd.DataFrame(sc.transform(demo).round(2), columns=demo.columns))
'''),
ex("6.1 Ghép ColumnTransformer", """
**Bài 6.1.** Tạo `pre` là một `ColumnTransformer` gồm 3 nhánh:
- `"num"`: `Pipeline` gồm `SimpleImputer(strategy="median", add_indicator=True)` rồi `StandardScaler()`, áp cho `num_cols`
- `"cat"`: `Pipeline` gồm `SimpleImputer(strategy="most_frequent")` rồi `OneHotEncoder(handle_unknown="ignore")`, áp cho `cat_cols`
- `"ord"`: `OrdinalEncoder(categories=[edu_order], handle_unknown="use_encoded_value", unknown_value=-1)`, áp cho `ord_cols`

`handle_unknown`: test có thể chứa giá trị chưa gặp ở train; không đặt thì sẽ lỗi lúc dự đoán.
""", '''
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

pre = ...  # TODO
''', '''
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

num_pipe = Pipeline([("imp", SimpleImputer(strategy="median", add_indicator=True)),
                     ("sc", StandardScaler())])
cat_pipe = Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                     ("oh", OneHotEncoder(handle_unknown="ignore"))])
ord_enc = OrdinalEncoder(categories=[edu_order],
                         handle_unknown="use_encoded_value", unknown_value=-1)
pre = ColumnTransformer([("num", num_pipe, num_cols),
                         ("cat", cat_pipe, cat_cols),
                         ("ord", ord_enc, ord_cols)])
''', '''
from sklearn.base import clone
Z = clone(pre).fit_transform(X)   # chỉ để XEM kết quả; khi đánh giá phải để pipeline tự fit trong từng fold
print("Số cột sau biến đổi:", Z.shape[1])
kiem_tra(Z.shape == (18819, 35), "kỳ vọng 35 cột: 3 số + 31 one-hot + 1 ordinal")
'''),
md("""
## 7. Cross-validation: so sánh mô hình
Ghép `pre` với mô hình thành **một Pipeline**. `cross_validate` tự fit pipeline trên 4 fold rồi chấm trên fold còn lại, nên scaler và encoder **không bao giờ nhìn thấy** fold validation (không rò rỉ dữ liệu).
"""),
code('''
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

log = []   # log thí nghiệm: mỗi lần thử một dòng

def danh_gia(ten, model):
    pipe = Pipeline([("pre", pre), ("model", model)])
    t = time.time()
    r = cross_validate(pipe, X, y, cv=cv, scoring=["accuracy", "f1"])
    dong = dict(ten=ten, acc=r["test_accuracy"].mean(), acc_std=r["test_accuracy"].std(),
                f1=r["test_f1"].mean(), giay=time.time() - t)
    log.append(dong)
    print("{ten:12s} acc = {acc:.4f} ± {acc_std:.4f}   F1 = {f1:.4f}   ({giay:.1f}s)".format(**dong))
    return pipe

danh_gia("dummy", DummyClassifier())
danh_gia("logreg", LogisticRegression(max_iter=1000))
danh_gia("rf", RandomForestClassifier(n_estimators=300, random_state=SEED, n_jobs=-1))
danh_gia("rf_leaf3", RandomForestClassifier(n_estimators=300, min_samples_leaf=3,
                                            random_state=SEED, n_jobs=-1))
pd.DataFrame(log).round(4)
'''),
md("""
Nhận xét cần rút ra:
- Logistic regression và RF đều thắng baseline 0,859, nhưng **chênh lệch giữa các mô hình nhỏ** (vài phần nghìn), nên xem cả độ lệch chuẩn giữa các fold.
- RF mặc định (lá có thể chỉ 1 mẫu) bị **overfit**; `min_samples_leaf=3` cho accuracy tốt hơn rõ.
- F1 chỉ khoảng 0,44: mô hình bỏ sót nhiều người có tài khoản. Bài tự học sẽ xem sai số này phân bố theo nhóm ra sao.
"""),
md("## 8. Huấn luyện lại trên toàn bộ train, dự đoán, xuất file"),
ex("8.1 Fit, dự đoán, ghép theo ID", """
**Bài 8.1.** Fit pipeline `rf_leaf3` trên **toàn bộ** `X, y`, dự đoán `X_test`, rồi tạo `sub` có **đúng thứ tự dòng và tên cột của `sample`**.
Gợi ý: tạo bảng `pred = pd.DataFrame({"ID": test["ID"], TARGET: du_doan})`, rồi `sample[["ID"]].merge(pred, on="ID", how="left")`.
""", '''
best = Pipeline([("pre", pre),
                 ("model", RandomForestClassifier(n_estimators=300, min_samples_leaf=3,
                                                  random_state=SEED, n_jobs=-1))])
# TODO: fit, predict, ghép theo ID
sub = ...
''', '''
best = Pipeline([("pre", pre),
                 ("model", RandomForestClassifier(n_estimators=300, min_samples_leaf=3,
                                                  random_state=SEED, n_jobs=-1))])
best.fit(X, y)
du_doan = best.predict(X_test)
pred = pd.DataFrame({"ID": test["ID"], TARGET: du_doan})
sub = sample[["ID"]].merge(pred, on="ID", how="left")
sub.head()
''', '''
kiem_tra(list(sub.columns) == list(sample.columns) and (sub["ID"].values == sample["ID"].values).all(),
         "sub phải có đúng cột và thứ tự dòng của sample")
'''),
md("""
### Kiểm tra file nộp trước khi nộp
Hàm này nên nằm trong **bộ template cá nhân**: chạy trước mỗi lần nộp. Docstring ngay dưới `def` giúp gõ `kiem_tra_file_nop?` là xem lại cách gọi.
"""),
code('''
def kiem_tra_file_nop(sub, sample, target, chi_nhan=None):
    """Kiểm tra file nộp trước khi nộp; in HỢP LỆ hoặc danh sách lỗi.

    sub, sample: DataFrame file nộp và sample_submission. target: tên cột dự đoán.
    chi_nhan: các giá trị được phép, ví dụ [0, 1]. Trả về True nếu hợp lệ.
    """
    loi = []
    if list(sub.columns) != list(sample.columns):
        loi.append(f"cột {list(sub.columns)} khác {list(sample.columns)}")
    if len(sub) != len(sample):
        loi.append(f"{len(sub)} dòng, cần {len(sample)}")
    if set(sub.iloc[:, 0]) != set(sample.iloc[:, 0]):
        loi.append("tập ID khác sample")
    if sub[target].isna().any():
        loi.append(f"{sub[target].isna().sum()} dự đoán bị trống")
    if chi_nhan is not None and not sub[target].isin(chi_nhan).all():
        loi.append(f"dự đoán ngoài tập {chi_nhan}")
    print("HỢP LỆ" if not loi else "LỖI: " + "; ".join(loi))
    return not loi

kiem_tra_file_nop(sub, sample, TARGET, chi_nhan=[0, 1])
cv_acc = pd.DataFrame(log).set_index("ten").loc["rf_leaf3", "acc"]
duong_dan = SUB_DIR / f"fi_rf_leaf3_cv{cv_acc:.4f}.csv"
sub.to_csv(duong_dan, index=False)
print("Đã lưu", duong_dan)
'''),
gv_only("""
**GV: chấm thử trên tập test ẩn** (học viên không có `gv/dap_an/`). Điểm thật nên gần điểm CV (≈ 0,887).
Sau đó minh họa lỗi **sai thứ tự**: nộp dự đoán theo thứ tự `test.csv` nhưng gắn ID của `sample`.
"""),
("gvcode", '''
import subprocess
def cham(task, path):
    print(subprocess.run([sys.executable, "../cham_diem.py", task, str(path)],
                         capture_output=True, text=True).stdout)

cham("fi", duong_dan)

sai_thu_tu = pd.DataFrame({"ID": sample["ID"], TARGET: du_doan})   # LỖI: thứ tự của test, ID của sample
sai_thu_tu.to_csv(SUB_DIR / "fi_SAI_thu_tu.csv", index=False)
cham("fi", SUB_DIR / "fi_SAI_thu_tu.csv")

sai_kieu = sub.assign(**{TARGET: best.predict_proba(X_test)[:, 1]})   # LỖI: nộp xác suất thay vì 0/1
sai_kieu.to_csv(SUB_DIR / "fi_SAI_kieu.csv", index=False)
cham("fi", SUB_DIR / "fi_SAI_kieu.csv")
'''),
md("""
## Tóm tắt: khung code cần thuộc
```python
train, test, sample = đọc 3 file           # bước 2
kiểm tra shape, info, isna, value_counts   # bước 3
X, y, X_test; num_cols, cat_cols           # bước 5
pre = ColumnTransformer([...])             # bước 6
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
cross_validate(Pipeline([("pre", pre), ("model", m)]), X, y, cv=cv)   # bước 7
best.fit(X, y); sample[["ID"]].merge(pred, on="ID")   # bước 8
kiem_tra_file_nop(...); sub.to_csv(..., index=False)
```
**Tự học:** gõ lại notebook này từ đầu trên notebook trắng, **không mở ghi chép**, chỉ tra docstring; lặp lại đến khi không còn bước bị kẹt.
"""),
])

# =====================================================================
# Notebook 2: Yield Estimation (học viên tự làm)
# =====================================================================
NB2 = dict(file="02_yield_estimation_thuc_hanh", cells=[
md("""
# Buổi 1 · Học viên làm: Yield Estimation (hồi quy)

**Đề bài.** Dữ liệu canh tác lúa của khoảng 3.900 nông hộ ở Bihar (Ấn Độ). Dự đoán **sản lượng** `Yield` của mỗi hộ từ hơn 40 biến (diện tích, ngày gieo, phân bón, tưới, thu hoạch...).
- Metric: **RMSE** (càng nhỏ càng tốt) $\\;\\text{RMSE}=\\sqrt{\\frac{1}{n}\\sum_i (y_i-\\hat y_i)^2}$
- Nộp: file CSV hai cột `ID, Yield` theo `sample_submission.csv`.

**Điều kiện:** tắt AI và internet, chỉ dùng `help()` / `?`. Được mở lại notebook live-code Financial Inclusion.

Thứ tự làm:
1. Bài 1: đọc dữ liệu, kiểm tra nhanh
2. Bài 2–3: xử lý cột ngày, pipeline tiền xử lý
3. Bài 4: điểm CV của baseline
4. Bài 5: thử log-target
5. Bài 6: file nộp hợp lệ trong `submissions/`

Nếu kẹt ở một bài: đơn giản hóa (bỏ cột khó) để đi tiếp, **file nộp quan trọng hơn mô hình đẹp**.
"""),
SETUP,
md("## Bài 1. Đọc dữ liệu và kiểm tra nhanh"),
ex("1.1 Đọc dữ liệu", """
**Bài 1.1.** Đọc `train.csv`, `test.csv`, `sample_submission.csv` trong `DATA / "yield_estimation"` vào `train`, `test`, `sample`.
File `variable_description.csv` giải thích ý nghĩa từng cột.
""", '''
D = DATA / "yield_estimation"
train = ...
test = ...
sample = ...
''', '''
D = DATA / "yield_estimation"
train = pd.read_csv(D / "train.csv")
test = pd.read_csv(D / "test.csv")
sample = pd.read_csv(D / "sample_submission.csv")
print(train.shape, test.shape, sample.shape)
''', '''
kiem_tra(train.shape == (3096, 44) and test.shape == (774, 43) and sample.shape == (774, 2))
'''),
ex("1.2 Bốn câu hỏi kiểm tra nhanh", """
**Bài 1.2.** Tự viết code trả lời và ghi câu trả lời vào ô Markdown bên dưới:
1. Có bao nhiêu cột số, bao nhiêu cột chữ (`object`)?
2. Năm cột thiếu nhiều nhất và tỷ lệ thiếu?
3. Phân phối `Yield`: trung vị, max, độ lệch (`skew()`)? Có giá trị nào bất thường không?
4. Có cột nào tên lạ (gợi ý: tìm tên có dấu chấm)? Vì sao lại có?
""", '''
# TODO
''', '''
print(train.dtypes.value_counts())
print(train.isna().mean().sort_values(ascending=False).head(5).round(3))
print(train["Yield"].describe().round(1), "\\nskew =", round(train["Yield"].skew(), 2))
print("Yield < 20:", (train["Yield"] < 20).sum(), "dòng")
print("Cột có dấu chấm:", [c for c in train.columns if "." in c])
''', ""),
md("""
*Trả lời Bài 1.2 (viết vào đây):* ...
"""),
gv_only("""
**GV, đáp án 1.2:** 7 cột int + 14 float + 23 object (kể cả `ID`, 4 cột ngày). Thiếu nhiều nhất: `2appDaysUrea`, `2tdUrea` ≈ 70%, `CropOrgFYM` ≈ 68%, `Ganaura` ≈ 62%, `BasalUrea` ≈ 44%.
`Yield`: trung vị 425, max 16800, skew ≈ 9,8 → **lệch phải rất mạnh**; 97 dòng có Yield < 20 (nghi sai đơn vị).
File gốc có **hai cột cùng tên** `MineralFertAppMethod`; pandas tự đổi cột thứ hai thành `MineralFertAppMethod.1`.
"""),
md("## Bài 2. Xử lý cột ngày\nMô hình không hiểu chuỗi `\"2022-07-20\"`. Cách nhanh: đổi thành **ngày thứ mấy trong năm** (`dt.dayofyear`)."),
ex("2.1 Hàm tao_dac_trung", """
**Bài 2.1.** Viết `tao_dac_trung(df)` trả về **bản sao** của `df` trong đó mỗi cột ngày trong `DATE_COLS` được thay bằng cột `<tên>_doy` (ngày trong năm) và cột gốc bị bỏ.
Sau đó tạo `X`, `y`, `X_test` (bỏ `ID` và `Yield`).

Lưu ý: **cùng một hàm** cho cả train và test.
""", '''
DATE_COLS = ["CropTillageDate", "RcNursEstDate", "SeedingSowingTransplanting",
             "Harv_date", "Threshing_date"]

def tao_dac_trung(df):
    df = df.copy()
    # TODO
    return df

TARGET = "Yield"
y = ...
X = ...
X_test = ...
''', '''
DATE_COLS = ["CropTillageDate", "RcNursEstDate", "SeedingSowingTransplanting",
             "Harv_date", "Threshing_date"]

def tao_dac_trung(df):
    df = df.copy()
    for c in DATE_COLS:
        df[c + "_doy"] = pd.to_datetime(df[c], errors="coerce").dt.dayofyear
    return df.drop(columns=DATE_COLS)

TARGET = "Yield"
y = train[TARGET]
X = tao_dac_trung(train.drop(columns=["ID", TARGET]))
X_test = tao_dac_trung(test.drop(columns=["ID"]))
print(X.shape, X_test.shape)
''', '''
kiem_tra(not set(DATE_COLS) & set(X.columns) and "Harv_date_doy" in X and list(X.columns) == list(X_test.columns),
         "bỏ cột ngày gốc, thêm cột _doy, X và X_test cùng cột")
'''),
md("## Bài 3. Pipeline tiền xử lý"),
ex("3.1 ColumnTransformer", """
**Bài 3.1.** Lấy `num_cols` = các cột số của `X`, `cat_cols` = các cột `object` (dùng `select_dtypes`). Tạo `pre`:
- cột số: `SimpleImputer(strategy="median", add_indicator=True)` (nhiều cột thiếu tới 70%, cột cờ rất có ích)
- cột chữ: `SimpleImputer(strategy="constant", fill_value="missing")` rồi `OneHotEncoder(handle_unknown="ignore", min_frequency=10)`

`min_frequency=10`: gộp các giá trị hiếm (dưới 10 lần) thành một cột, tránh hàng trăm cột one-hot.
""", '''
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

num_cols = ...
cat_cols = ...
pre = ...
''', '''
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

num_cols = X.select_dtypes("number").columns.tolist()
cat_cols = X.select_dtypes("object").columns.tolist()
pre = ColumnTransformer([
    ("num", SimpleImputer(strategy="median", add_indicator=True), num_cols),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="constant", fill_value="missing")),
                      ("oh", OneHotEncoder(handle_unknown="ignore", min_frequency=10))]), cat_cols),
])
print(len(num_cols), "cột số,", len(cat_cols), "cột chữ")
''', '''
from sklearn.base import clone
Z = clone(pre).fit_transform(X)
print("Số cột sau biến đổi:", Z.shape[1])
kiem_tra(len(num_cols) == 25 and len(cat_cols) == 17 and Z.shape[0] == 3096)
'''),
md("## Bài 4. Baseline và cross-validation\nHồi quy: dùng `KFold` (không phân tầng). `scoring=\"neg_root_mean_squared_error\"` trả về **âm** RMSE, nhớ đổi dấu."),
ex("4.1 Hàm rmse_cv và ba baseline", """
**Bài 4.1.** Viết `rmse_cv(model)` ghép `pre` + `model` thành Pipeline, chạy `cross_val_score` với `cv` cho sẵn, **trả về mảng RMSE dương của 5 fold**.
Chạy cho `DummyRegressor()`, `Ridge(alpha=10)`, `RandomForestRegressor(n_estimators=200, min_samples_leaf=2, random_state=SEED, n_jobs=-1)`, lưu vào `kq` (dict tên → RMSE trung bình).
""", '''
from sklearn.model_selection import KFold, cross_val_score
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor

cv = KFold(n_splits=5, shuffle=True, random_state=SEED)

def rmse_cv(model):
    ...  # TODO

kq = {}
# TODO
''', '''
from sklearn.model_selection import KFold, cross_val_score
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor

cv = KFold(n_splits=5, shuffle=True, random_state=SEED)

def rmse_cv(model):
    pipe = Pipeline([("pre", pre), ("model", model)])
    return -cross_val_score(pipe, X, y, cv=cv, scoring="neg_root_mean_squared_error")

kq = {}
for ten, m in [("dummy", DummyRegressor()),
               ("ridge", Ridge(alpha=10)),
               ("rf", RandomForestRegressor(n_estimators=200, min_samples_leaf=2,
                                            random_state=SEED, n_jobs=-1))]:
    s = rmse_cv(m)
    kq[ten] = s.mean()
    print(f"{ten:8s} RMSE = {s.mean():6.1f} ± {s.std():5.1f}   fold: {np.round(s)}")
''', '''
kiem_tra(abs(kq["dummy"] - 660) < 5, "RMSE của DummyRegressor phải ≈ 660")
kiem_tra(kq["rf"] < kq["dummy"] - 100, "RF phải tốt hơn dummy rõ rệt")
'''),
md("""
Để ý **độ lệch giữa các fold rất lớn** (RF: khoảng 290 đến 640). Vài hộ có Yield hàng nghìn kéo RMSE của fold chứa chúng lên cao: RMSE **rất nhạy với giá trị cực lớn**.
"""),
md("""
## Bài 5. Log-target
Nhãn lệch phải mạnh → học trên $z=\\log(1+y)$ rồi **đảo lại** $\\hat y = e^{\\hat z}-1$ khi dự đoán.
`TransformedTargetRegressor` làm cả hai việc, kể cả trong cross-validation, nên RMSE vẫn được tính trên **thang gốc**.
"""),
ex("5.1 So sánh có và không có log", """
**Bài 5.1.** Bọc RandomForest (cùng tham số Bài 4) bằng `TransformedTargetRegressor(regressor=..., func=np.log1p, inverse_func=np.expm1)`, tính RMSE CV, lưu vào `kq["rf_log"]`.
In bảng so sánh `kq`. Log-target có giúp không?
""", '''
from sklearn.compose import TransformedTargetRegressor
# TODO
''', '''
from sklearn.compose import TransformedTargetRegressor
rf_log = TransformedTargetRegressor(
    regressor=RandomForestRegressor(n_estimators=200, min_samples_leaf=2, random_state=SEED, n_jobs=-1),
    func=np.log1p, inverse_func=np.expm1)
s = rmse_cv(rf_log)
kq["rf_log"] = s.mean()
print(f"rf_log   RMSE = {s.mean():6.1f} ± {s.std():5.1f}   fold: {np.round(s)}")
pd.Series(kq).round(1).sort_values()
''', '''
kiem_tra("rf_log" in kq and kq["rf_log"] < kq["rf"], "với dữ liệu này log-target phải giảm RMSE")
'''),
gv_only("""
**GV:** CV: dummy 660, ridge 489, rf 500, rf_log 465 (test ẩn: rf_log 310, quên đảo log 787). Test ẩn thấp hơn CV vì hai hộ cực lớn (16800, 14400) nằm trong train: RMSE rất nhạy với ngoại lệ, chỉ nên dùng CV để so sánh tương đối giữa các mô hình. Nếu học viên thử `Ridge` + log, có fold RMSE lên hàng chục nghìn:
mô hình tuyến tính ngoại suy $\\hat z$ hơi lớn là $e^{\\hat z}$ bùng nổ. Cách chữa: kẹp dự đoán (`np.clip`) hoặc dùng mô hình cây.
"""),
md("## Bài 6. Huấn luyện lại, dự đoán, xuất file"),
ex("6.1 File nộp", """
**Bài 6.1.** Chọn mô hình tốt nhất theo CV, fit trên **toàn bộ** `X, y`, dự đoán `X_test`, tạo `sub` đúng định dạng `sample` (ghép theo `ID`), lưu vào `SUB_DIR` với tên có điểm CV.

Trước khi lưu, tự kiểm tra: đúng cột và số dòng, không có NaN, không có dự đoán âm, và **giá trị nằm trên thang gốc** (trung vị cỡ vài trăm, không phải cỡ 6).
""", '''
# TODO
sub = ...
''', '''
best = Pipeline([("pre", pre), ("model", rf_log)]).fit(X, y)
pred = pd.DataFrame({"ID": test["ID"], TARGET: best.predict(X_test)})
sub = sample[["ID"]].merge(pred, on="ID", how="left")
print(sub[TARGET].describe().round(1))
duong_dan = SUB_DIR / f"yield_rf_log_cv{kq['rf_log']:.0f}.csv"
sub.to_csv(duong_dan, index=False)
print("Đã lưu", duong_dan)
''', '''
kiem_tra(list(sub.columns) == ["ID", "Yield"] and len(sub) == 774, "cột phải là ID, Yield và có 774 dòng")
kiem_tra(sub["Yield"].notna().all() and (sub["Yield"] >= 0).all(), "không NaN, không âm")
kiem_tra(sub["Yield"].median() > 100, "dự đoán đang ở thang log? Nhớ đảo log")
'''),
("gvcode", '''
import subprocess
def cham(task, path):
    print(subprocess.run([sys.executable, "../cham_diem.py", task, str(path)],
                         capture_output=True, text=True).stdout)
cham("yield", duong_dan)

# Minh họa lỗi: tự log nhãn nhưng QUÊN đảo lại khi dự đoán
quen = Pipeline([("pre", pre), ("model", RandomForestRegressor(n_estimators=200, min_samples_leaf=2,
                                                               random_state=SEED, n_jobs=-1))])
quen.fit(X, np.log1p(y))
sub_sai = sample[["ID"]].merge(pd.DataFrame({"ID": test["ID"], TARGET: quen.predict(X_test)}), on="ID")
sub_sai.to_csv(SUB_DIR / "yield_SAI_quen_dao_log.csv", index=False)
cham("yield", SUB_DIR / "yield_SAI_quen_dao_log.csv")
'''),
md("""
## Còn thời gian? Thử thêm (mỗi lần thử ghi một dòng vào log)
- Thêm đặc trưng tỷ lệ: `CropCultLand / CultLand`, lượng phân bón trên mỗi acre.
- Dự đoán **năng suất trên mỗi acre** (`Yield / Acre`) rồi nhân lại với `Acre`.
- Đổi `min_samples_leaf`, `max_features` của RandomForest.
- Xem 97 dòng có `Yield < 20`: có nên bỏ khỏi train không? So điểm CV trước và sau.

**Chỉ giữ thay đổi làm RMSE CV giảm.**
"""),
])

# =====================================================================
# Notebook 3: Tự học – sai số theo nhóm trên Financial Inclusion
# =====================================================================
NB3 = dict(file="03_tu_hoc_sai_so_theo_nhom", cells=[
md("""
# Tự học sau Buổi 1 · Sai số theo nhóm trên Financial Inclusion

**Mục tiêu.** Mô hình có accuracy 0,887 **trung bình**, nhưng có thể dự đoán kém hơn hẳn với một nhóm người. Ta đo recall, precision, F1 **theo từng nhóm** (giới tính, nông thôn/thành thị), giải thích chênh lệch và thử một cách giảm chênh lệch.

**Nộp trước Buổi 2:** bảng recall, F1, số mẫu theo từng nhóm và vài dòng nhận xét (cùng notebook CO₂, xem phiếu hướng dẫn).

Dùng **dự đoán out-of-fold** (`cross_val_predict`): mỗi dòng train được dự đoán bởi mô hình **không** học dòng đó, nên đánh giá trung thực mà không cần nhãn test.

**Đọc trước:** mục 4–7 của `Tai_lieu_tu_hoc_Buoi01.md` (cross_val_predict, chỉ số theo nhóm, ngưỡng phân loại, `class_weight`).
"""),
SETUP,
md("## 1. Dựng lại pipeline (lấy từ template của bạn, không copy notebook live-code)"),
ex("1.1 Pipeline", """
**Bài 1.1.** Đọc `train.csv` của Financial Inclusion, tạo `X`, `y`, `pre` và `pipe` (RandomForest 300 cây, `min_samples_leaf=3`) giống buổi học.
""", '''
# TODO
pipe = ...
''', '''
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier

train = pd.read_csv(DATA / "financial_inclusion" / "train.csv")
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
                           unknown_value=-1), ["education_level"]),
])
pipe = Pipeline([("pre", pre), ("model", RandomForestClassifier(
    n_estimators=300, min_samples_leaf=3, random_state=SEED, n_jobs=-1))])
''', '''
kiem_tra(X.shape == (18819, 11) and hasattr(pipe, "fit"))
'''),
ex("1.2 Xác suất out-of-fold", """
**Bài 1.2.** Dùng `cross_val_predict(..., method="predict_proba")` với `StratifiedKFold(5, shuffle=True, random_state=SEED)` để có `p_oof` (xác suất lớp 1), rồi `y_oof = (p_oof >= 0.5).astype(int)`.
""", '''
from sklearn.model_selection import StratifiedKFold, cross_val_predict
# TODO
p_oof = ...
y_oof = ...
''', '''
from sklearn.model_selection import StratifiedKFold, cross_val_predict
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
p_oof = cross_val_predict(pipe, X, y, cv=cv, method="predict_proba")[:, 1]
y_oof = (p_oof >= 0.5).astype(int)
print("accuracy OOF =", round((y_oof == y).mean(), 4))
''', '''
kiem_tra(len(p_oof) == len(y) and 0.88 < (y_oof == y).mean() < 0.895)
'''),
md("## 2. Bảng sai số theo nhóm"),
ex("2.1 Hàm bang_theo_nhom", """
**Bài 2.1.** Viết `bang_theo_nhom(cot, y_pred)` trả về DataFrame, mỗi nhóm của `train[cot]` một dòng với các cột:
`n` (số mẫu), `ty_le_co_tk` (tỷ lệ thật có tài khoản), `precision`, `recall`, `f1`.
Chạy cho `gender_of_respondent` và `location_type`.
""", '''
from sklearn.metrics import precision_score, recall_score, f1_score

def bang_theo_nhom(cot, y_pred):
    ...  # TODO
''', '''
from sklearn.metrics import precision_score, recall_score, f1_score

def bang_theo_nhom(cot, y_pred):
    y_pred = pd.Series(y_pred, index=train.index)
    dong = []
    for g, idx in train.groupby(cot).groups.items():
        yt, yp = y[idx], y_pred[idx]
        dong.append(dict(nhom=g, n=len(idx), ty_le_co_tk=yt.mean(),
                         precision=precision_score(yt, yp), recall=recall_score(yt, yp),
                         f1=f1_score(yt, yp)))
    return pd.DataFrame(dong).set_index("nhom").round(3)

print(bang_theo_nhom("gender_of_respondent", y_oof)); print()
print(bang_theo_nhom("location_type", y_oof))
''', '''
b = bang_theo_nhom("gender_of_respondent", y_oof)
kiem_tra(list(b.columns) == ["n", "ty_le_co_tk", "precision", "recall", "f1"] and b["n"].sum() == len(y))
'''),
md("""
**Câu hỏi (trả lời vào ô dưới):**
1. Nhóm nào có recall thấp hơn? Chênh bao nhiêu?
2. Vì sao? Gợi ý: so `ty_le_co_tk` giữa các nhóm. Mô hình học được gì từ việc nhóm đó ít người có tài khoản?
3. Với số mẫu mỗi nhóm như trên, chênh lệch này có đáng tin không?
"""),
md("*Trả lời:* ..."),
gv_only("""
**GV, kết quả tham khảo (ngưỡng 0,5):** Nữ n = 11124, tỷ lệ có TK 0,104, recall 0,262, F1 0,383; Nam n = 7695, tỷ lệ 0,194, recall 0,369, F1 0,489.
Nông thôn recall 0,198, F1 0,311; thành thị recall 0,448, F1 0,551. Precision các nhóm gần nhau (≈ 0,71–0,72): mô hình **bỏ sót** nhiều hơn ở nhóm có tỷ lệ dương thấp.
Mỗi nhóm có hàng nghìn mẫu nên chênh lệch không phải do ngẫu nhiên.
"""),
md("## 3. Thử giảm chênh lệch: ngưỡng riêng theo nhóm"),
ex("3.1 Chọn ngưỡng", """
**Bài 3.1.** Với mỗi giới tính, thử ngưỡng $t \\in \\{0{,}20; 0{,}25; \\dots; 0{,}60\\}$ trên `p_oof` của nhóm đó và chọn $t$ cho **F1 cao nhất**. Lưu vào dict `nguong`.
Tạo `y_moi` dùng ngưỡng riêng từng nhóm, in lại bảng theo nhóm. Recall các nhóm thay đổi thế nào? Accuracy tổng thể thay đổi thế nào?
""", '''
nguong = {}
# TODO
y_moi = ...
''', '''
nguong = {}
for g, idx in train.groupby("gender_of_respondent").groups.items():
    nguong[g] = max(np.arange(0.20, 0.601, 0.05),
                    key=lambda t: f1_score(y[idx], (p_oof[idx] >= t).astype(int)))
print({g: round(t, 2) for g, t in nguong.items()})
t_dong = train["gender_of_respondent"].map(nguong).to_numpy()
y_moi = (p_oof >= t_dong).astype(int)
print(bang_theo_nhom("gender_of_respondent", y_moi))
print("accuracy:", round((y_oof == y).mean(), 4), "->", round((y_moi == y).mean(), 4),
      "| F1 tổng:", round(f1_score(y, y_oof), 3), "->", round(f1_score(y, y_moi), 3))
''', '''
kiem_tra(set(nguong) == {"Female", "Male"} and len(y_moi) == len(y))
'''),
md("""
**Câu hỏi cuối:** ngưỡng được chọn **trên chính dữ liệu OOF** rồi đánh giá lại trên đó, nên con số hơi lạc quan. Làm sao đánh giá trung thực hơn? (gợi ý: chọn ngưỡng trên một phần, đánh giá trên phần còn lại.)
Cách thứ hai để thử: `class_weight="balanced"` trong RandomForest. So hai cách.
"""),
gv_only("""
**GV:** cả hai nhóm đều chọn ngưỡng 0,25 → recall Nữ 0,262 → 0,543, Nam 0,369 → 0,698; F1 tổng 0,445 → ≈ 0,55 nhưng accuracy giảm nhẹ.
Ý chính: **ngưỡng 0,5 không phải mặc định đúng** khi lớp dương hiếm; chọn ngưỡng theo metric của đề. Khoảng cách recall giữa nhóm vẫn còn: muốn thu hẹp phải chọn ngưỡng theo tiêu chí công bằng (ví dụ cân recall), đổi lại F1 tổng giảm.
"""),
])

NOTEBOOKS = [NB1, NB2, NB3]


# ---------------------------------------------------------------------
def to_cell(kind, src):
    lines = src.splitlines(keepends=True)
    if kind == "md":
        return {"cell_type": "markdown", "metadata": {}, "source": lines}
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": lines}


def build(nb, gv):
    cells = []
    for c in nb["cells"]:
        kind = c[0]
        if kind in ("md", "code"):
            cells.append(to_cell(kind, c[1]))
        elif kind == "gv":
            if gv:
                cells.append(to_cell("md", "> " + c[1].replace("\n", "\n> ")))
        elif kind == "gvcode":
            if gv:
                cells.append(to_cell("code", textwrap.dedent(c[1]).strip("\n")))
        elif kind == "ex":
            _, title, desc, stub, sol, test = c
            cells.append(to_cell("md", desc))
            cells.append(to_cell("code", sol if gv else stub))
            if test:
                cells.append(to_cell("code", "# Ô kiểm tra – chạy sau khi làm xong\n" + test))
    return {"cells": cells, "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}


def main():
    for sub in ("hs", "gv"):
        (HERE / sub).mkdir(exist_ok=True)
        for nb in NOTEBOOKS:
            path = HERE / sub / f"{nb['file']}.ipynb"
            path.write_text(json.dumps(build(nb, sub == "gv"), ensure_ascii=False, indent=1), encoding="utf-8")
            print("Đã tạo", path.relative_to(HERE))
    if "--test" in sys.argv:
        for nb in NOTEBOOKS:
            path = HERE / "gv" / f"{nb['file']}.ipynb"
            print("Chạy thử", path.relative_to(HERE), "...", flush=True)
            r = subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
                                "--ExecutePreprocessor.timeout=600", "--output-dir", str(HERE / ".nbtest"),
                                str(path)], capture_output=True, text=True, cwd=path.parent)
            print("  OK" if r.returncode == 0 else "  LỖI\n" + r.stderr[-3000:])


if __name__ == "__main__":
    main()
