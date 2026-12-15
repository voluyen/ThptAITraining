"""Chấm file nộp giống cổng nộp bài: kiểm tra định dạng trước, rồi mới tính điểm.

Cách dùng:
    python cham_diem.py fi    submission.csv     # Financial Inclusion (accuracy, F1)
    python cham_diem.py yield submission.csv     # Yield Estimation (RMSE)
    python cham_diem.py co2   submission.csv     # CO2 Prediction (RMSE)

Cần thư mục gv/dap_an/ (do prepare_data.py tạo, chỉ giáo viên có).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
TASKS = {
    "fi": dict(key="dap_an_financial_inclusion.csv", target="bank_account"),
    "yield": dict(key="dap_an_yield.csv", target="Yield"),
    "co2": dict(key="dap_an_co2.csv", target="emission"),
}


def check_format(sub: pd.DataFrame, key: pd.DataFrame, target: str) -> list:
    """Trả về danh sách lỗi định dạng (rỗng nếu hợp lệ)."""
    errors = []
    if list(sub.columns) != ["ID", target]:
        errors.append(f"Tên/thứ tự cột phải là ['ID', '{target}'], nhận {list(sub.columns)}")
        return errors
    if len(sub) != len(key):
        errors.append(f"Số dòng phải là {len(key)}, nhận {len(sub)}")
    if sub["ID"].duplicated().any():
        errors.append(f"Có {sub['ID'].duplicated().sum()} ID bị lặp")
    missing = set(key["ID"]) - set(sub["ID"])
    if missing:
        errors.append(f"Thiếu {len(missing)} ID, ví dụ {sorted(missing)[:2]}")
    if sub[target].isna().any():
        errors.append(f"Có {sub[target].isna().sum()} giá trị dự đoán bị trống (NaN)")
    if not pd.api.types.is_numeric_dtype(sub[target]):
        errors.append(f"Cột {target} phải là số, nhận kiểu {sub[target].dtype}")
    elif target == "bank_account" and not sub[target].isin([0, 1]).all():
        errors.append("bank_account chỉ được nhận 0 hoặc 1 (không phải xác suất)")
    return errors


def score(task: str, path: str) -> dict:
    cfg = TASKS[task]
    key = pd.read_csv(HERE / "gv" / "dap_an" / cfg["key"])
    sub = pd.read_csv(path)
    errors = check_format(sub, key, cfg["target"])
    if errors:
        return {"hop_le": False, "loi": errors}
    m = key.merge(sub, on="ID", suffixes=("_true", "_pred"))
    yt, yp = m[cfg["target"] + "_true"].to_numpy(), m[cfg["target"] + "_pred"].to_numpy()
    if task == "fi":
        tp = ((yt == 1) & (yp == 1)).sum()
        prec = tp / max(yp.sum(), 1)
        rec = tp / max(yt.sum(), 1)
        f1 = 2 * prec * rec / max(prec + rec, 1e-12)
        return {"hop_le": True, "accuracy": round(float((yt == yp).mean()), 4),
                "f1": round(float(f1), 4)}
    return {"hop_le": True, "rmse": round(float(np.sqrt(np.mean((yt - yp) ** 2))), 2)}


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in TASKS:
        sys.exit(__doc__)
    res = score(sys.argv[1], sys.argv[2])
    if not res.pop("hop_le"):
        print("FILE KHÔNG HỢP LỆ, không được tính điểm:")
        for e in res["loi"]:
            print("  -", e)
        sys.exit(1)
    print("Hợp lệ.", ", ".join(f"{k} = {v}" for k, v in res.items()))
