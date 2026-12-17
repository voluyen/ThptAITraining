"""Tính số liệu cho slide "Boosting qua từng cây" (part4_boosting.tex).
Chạy: python3 so_lieu_hinh_boosting.py  -> in ra tọa độ pgfplots."""
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor

rng = np.random.default_rng(2026)
x = np.sort(rng.uniform(0, 10, 40))
y = 5 + 3 * np.sin(x * 0.8) + rng.normal(0, 0.7, 40)
luoi = np.linspace(0, 10, 201)
m = GradientBoostingRegressor(n_estimators=300, learning_rate=0.3, max_depth=2, random_state=2026)
m.fit(x[:, None], y)
x2 = rng.uniform(0, 10, 2000)
y2 = 5 + 3 * np.sin(x2 * 0.8) + rng.normal(0, 0.7, 2000)

print("DIEM", "".join(f"({a:.2f},{b:.2f})" for a, b in zip(x, y)))
hoc, moi = list(m.staged_predict(x[:, None])), list(m.staged_predict(x2[:, None]))
for k, p in enumerate(m.staged_predict(luoi[:, None]), 1):
    if k in (1, 3, 10, 300):
        giu = np.r_[True, np.abs(np.diff(p)) > 1e-9]
        giu[-1] = True
        r = lambda u, v: np.sqrt(np.mean((u - v) ** 2))
        print("CAY", k, f"rmse hoc {r(hoc[k-1], y):.2f} moi {r(moi[k-1], y2):.2f}",
              "".join(f"({a:.2f},{b:.2f})" for a, b in zip(luoi[giu], p[giu])))
