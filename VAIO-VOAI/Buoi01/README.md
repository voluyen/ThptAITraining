# Buổi 1 – Dữ liệu bảng: từ dữ liệu thô đến file nộp

Tài liệu Buổi 1 của khung ôn thực hành VAIO chung kết (`../../Khung_on_thuc_hanh_VAIO_chung_ket_-_6_buoi_online.md`).

| Nội dung | Đường dẫn |
| --- | --- |
| Slide (45 trang, 16:9) | `slides/Buoi01_ML_Du_lieu_bang.pdf`, nguồn `slides/*.tex`; sơ đồ ở `slides/diagrams/` (nguồn HTML, xuất PDF bằng `xuat_pdf.py`) |
| Phiếu hướng dẫn thực hành (có mục tra cứu offline, các việc tiền xử lý) | `Huong_dan_thuc_hanh_Buoi01.md` |
| Tài liệu tự học (bài CO₂ và notebook 03): TimeSeriesSplit, GroupKFold, cross_val_predict, chỉ số theo nhóm, ngưỡng, class_weight | `Tai_lieu_tu_hoc_Buoi01.md` |
| Notebook học viên | `hs/01_financial_inclusion_livecode.ipynb`, `hs/02_yield_estimation_thuc_hanh.ipynb`, `hs/03_tu_hoc_sai_so_theo_nhom.ipynb` |
| Notebook giáo viên (lời giải) | `gv/` cùng tên |
| Ghi chú giảng dạy: lịch, thời lượng, kết quả tham khảo (chỉ giáo viên) | `gv/Ghi_chu_giang_day_Buoi01.md` |
| Dữ liệu phát cho học viên | `data/`: `financial_inclusion/`, `yield_estimation/` (trên lớp), `co2_prediction/` (tự học) |
| Công cụ giáo viên | `prepare_data.py`, `cham_diem.py`, `build_notebooks.py` |

Nguồn dữ liệu (ba bài Zindi, tải từ bản sao công khai trên GitHub vào `data_raw/`):

| Bài | Đề gốc | Bản sao đã tải | Test ẩn của lớp |
| --- | --- | --- | --- |
| Financial Inclusion | [Financial Inclusion in Africa](https://zindi.africa/competitions/financial-inclusion-in-africa) | [adivyas99/Financial-Inclusion-Zindi-Project](https://github.com/adivyas99/Financial-Inclusion-Zindi-Project) | 20% train gốc, chia ngẫu nhiên có phân tầng |
| Yield | [Digital Green Crop Yield Estimate](https://zindi.africa/competitions/digital-green-crop-yield-estimate-challenge) | [association-rosia/crop-yield-estimate](https://github.com/association-rosia/crop-yield-estimate) | 20% train gốc, chia ngẫu nhiên |
| CO₂ Prediction | [Carbon Dioxide Prediction Challenge](https://zindi.africa/competitions/carbon-dioxide-prediction-challenge) | [Mushymagician/kaggle-s3e20](https://github.com/Mushymagician/kaggle-s3e20) (`input/`), cùng dữ liệu Kaggle Playground S3E20 | năm 2021; train là 2019–2020 |

Test gốc của cả ba đề không công bố nhãn, nên test ẩn được tách từ train gốc có nhãn để chấm được ngay trong lớp.
