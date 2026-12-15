"""Tạo bộ dữ liệu thi thử cho Buổi 1 từ dữ liệu gốc có nhãn.

Dữ liệu gốc (data_raw/) chỉ có nhãn ở tập train, nên ta tách một phần train làm
"tập test ẩn" để chấm điểm được ngay trong lớp: 20% ngẫu nhiên với Financial
Inclusion và Yield; toàn bộ năm 2021 với CO2 (đề gốc dự đoán năm sau).

    data/financial_inclusion/  train.csv, test.csv, sample_submission.csv
    data/yield_estimation/     train.csv, test.csv, sample_submission.csv,
                               variable_description.csv
    data/co2_prediction/       train.csv, test.csv, sample_submission.csv
    gv/dap_an/                 dap_an_financial_inclusion.csv, dap_an_yield.csv,
                               dap_an_co2.csv
                               (chỉ giáo viên giữ, KHÔNG phát cho học viên)

Chạy:  python prepare_data.py
"""
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

HERE = Path(__file__).resolve().parent
RAW = HERE / "data_raw"
OUT = HERE / "data"
KEY = HERE / "gv" / "dap_an"
SEED = 2026


def financial_inclusion():
    df = pd.read_csv(RAW / "financial_inclusion" / "train.csv")
    # uniqueid lặp lại giữa các nước -> mã định danh giống Zindi: "uniqueid_1 x Kenya"
    df["ID"] = df["uniqueid"] + " x " + df["country"]
    assert df["ID"].is_unique
    df["bank_account"] = (df["bank_account"] == "Yes").astype(int)

    tr, te = train_test_split(df, test_size=0.2, random_state=SEED,
                              stratify=df["bank_account"])
    te = te.sample(frac=1, random_state=SEED)  # xáo thứ tự test

    d = OUT / "financial_inclusion"
    d.mkdir(parents=True, exist_ok=True)
    tr.drop(columns="ID").to_csv(d / "train.csv", index=False)
    te.drop(columns=["ID", "bank_account"]).to_csv(d / "test.csv", index=False)
    # sample_submission có thứ tự KHÁC test.csv: học viên phải ghép theo ID
    sub = te[["ID"]].sort_values("ID").assign(bank_account=0)
    sub.to_csv(d / "sample_submission.csv", index=False)
    te[["ID", "bank_account"]].to_csv(KEY / "dap_an_financial_inclusion.csv", index=False)
    print(f"Financial Inclusion: train {tr.shape}, test {te.shape}")


def yield_estimation():
    df = pd.read_csv(RAW / "yield_estimation" / "Train.csv")
    # Phân tầng theo 10 khoảng nhãn để train/test có phân phối Yield tương đương
    # (tách ngẫu nhiên thuần có thể đẩy cả hai giá trị cực lớn 16800, 14400 vào test).
    tr, te = train_test_split(df, test_size=0.2, random_state=SEED,
                              stratify=pd.qcut(df["Yield"], 10, labels=False))

    d = OUT / "yield_estimation"
    d.mkdir(parents=True, exist_ok=True)
    tr.to_csv(d / "train.csv", index=False)
    te.drop(columns="Yield").to_csv(d / "test.csv", index=False)
    te[["ID"]].assign(Yield=0.0).to_csv(d / "sample_submission.csv", index=False)
    te[["ID", "Yield"]].to_csv(KEY / "dap_an_yield.csv", index=False)
    (d / "variable_description.csv").write_bytes(
        (RAW / "yield_estimation" / "VariableDescription.csv").read_bytes())
    print(f"Yield Estimation:    train {tr.shape}, test {te.shape}")


def co2():
    df = pd.read_csv(RAW / "co2" / "train.csv")
    df = df.rename(columns={"ID_LAT_LON_YEAR_WEEK": "ID"})
    # Đề gốc: học 2019-2021, dự đoán năm 2022 (năm sau, không có nhãn).
    # Giữ đúng tinh thần đó: học 2019-2020, test ẩn là toàn bộ năm 2021.
    tr = df[df["year"] <= 2020]
    te = df[df["year"] == 2021]

    d = OUT / "co2_prediction"
    d.mkdir(parents=True, exist_ok=True)
    tr.to_csv(d / "train.csv", index=False)
    te.drop(columns="emission").to_csv(d / "test.csv", index=False)
    te[["ID"]].assign(emission=0.0).to_csv(d / "sample_submission.csv", index=False)
    te[["ID", "emission"]].to_csv(KEY / "dap_an_co2.csv", index=False)
    print(f"CO2:                 train {tr.shape}, test {te.shape}")


if __name__ == "__main__":
    KEY.mkdir(parents=True, exist_ok=True)
    financial_inclusion()
    yield_estimation()
    co2()
