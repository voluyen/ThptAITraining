# Ghi chú giảng dạy – Buổi 3 (chỉ dành cho giáo viên)

Lịch trình, thời lượng và mốc thời gian dưới đây **không** đưa vào slide hay tài liệu của học viên.

Slide: `slides/main.pdf` (52 trang theo số ở chân trang, không tính trang mục lục đầu mỗi phần). Biên dịch: `slides/build.sh`. Sơ đồ: `slides/diagrams/ve_so_do.py` sinh HTML, `xuat_pdf.py` xuất PDF (cần Chrome và mạng để tải font).

Các phần của bản 4 buổi không còn dạy ở buổi này nằm ở `slides/de_danh/`: `van_ban_transformer_cho_buoi4.tex` và `am_thanh_cho_buoi4.tex` dùng cho Buổi 4 (kèm bài Hieroglyph Hunter, Digit Tags), `thi_giac_doc_them.tex` (Faster R-CNN, DeepLabV3, IoU) là phần đọc thêm.

## Lịch buổi học (3 giờ online, theo khung 7 buổi)

Giáo viên giới thiệu bằng slide, không chạy notebook trên lớp.

| Thời lượng | Hoạt động | Slide |
| --- | --- | --- |
| 5 phút | Mục tiêu, các kỹ thuật mới, từ vựng học sâu | 3–5 |
| 15 phút | Chữa bài OJIA: chia theo khách hàng, đặc trưng tổng hợp, log thí nghiệm | 6–8 |
| 45 phút | Pipeline ảnh: ảnh không đồng nhất, `Dataset`/`DataLoader`, transforms, CNN nhỏ, loss, vòng lặp train/val, checkpoint, file nộp | 9–22 |
| 25 phút | Transfer learning và cài đặt huấn luyện: đóng băng / mở dần, trích đặc trưng, AdamW, lịch learning rate, AMP, TTA, phương án không có trọng số | 23–32 |
| 15 phút | Kiểm tra trước khi chạy dài: overfit một batch, dò learning rate, đường cong loss | 33–36 |
| 55 phút | Học viên làm Brain Anomaly Detection, ai xong làm Down the Rabbit Hole; Gabi's coloring book cho học viên khá; tắt AI và internet trừ cổng nộp | 37–43 |
| 20 phút | Chữa lỗi, kiến thức tự học, giao bài | 44–51 |

Slide 42 (cosine, K-means trên vector đặc trưng) chỉ cần cho Gabi's coloring book, bỏ qua nếu không ai làm tới bài này.

Nếu mạng lớp yếu, khung cho phép thay bằng bộ CIFAR-10 cắt nhỏ. Bộ này **chưa có trong repo**, giáo viên cần chuẩn bị trước buổi học.

## Bài luyện tập trên Nitro AI Judge

Buổi 3 dùng bài 1, 2 và 4. Bài 3 (văn bản) và bài 5 (âm thanh) chuyển sang Buổi 4.

Đã quét cả 41 cuộc thi trên `judge.nitro-ai.org/competitions` (ngày 15/12/2026) và đọc đề các bài ảnh, âm thanh, văn bản. Mọi bài chọn đều ở chế độ "Solve Tasks" (đã kết thúc, ai có tài khoản cũng nộp được). Học viên cần đăng nhập để tải dữ liệu.

| # | Bài | Cuộc thi | Link | Lý do xếp ở bậc này |
| --- | --- | --- | --- | --- |
| 1 | Brain Anomaly Detection | Cram School Easter Round | https://judge.nitro-ai.org/competitions/cram-school/cram-school-practice/2/view | ảnh xám, nhị phân; subtask 1 chỉ cần numpy (trừ ảnh trung bình) |
| 2 | Down the Rabbit Hole… | Cram School Intermediate 2 | https://judge.nitro-ai.org/competitions/cram-school/intermediate-2/1/view | 53 lớp, ảnh 128×128; augmentation phải giữ nhãn (lật/xoay có thể đổi lá); F1 weighted, đạt tối đa ở 0,75 |
| 3 | The Hieroglyph Hunter | PreIAIO (Nitro) | https://judge.nitro-ai.org/competitions/nitro/pre-iaio-2026/4/view | emoji → câu tiếng Anh; chỉ có vài cặp ví dụ, phải dùng mô hình pretrained (vector câu); vòng chuẩn bị IAIO |
| 4 | Gabi's coloring book | Algolymp PreONIA IX-X 2026 | https://judge.nitro-ai.org/competitions/algolymp/preonia-ix-x-2026/2/view | task 2 (80 điểm) không có nhãn, chấm ARI; phân cụm trên đặc trưng ResNet-18 dễ chia theo phong cách (vẽ/ảnh chụp) thay vì nội dung (voi/nhà) |
| 5 | Digit Tags | RISE Open Qualifier 2 | https://judge.nitro-ai.org/competitions/nitro/rise-2026-open-qualifier-2/2/view | âm thanh 15 s, 48 kHz, nhiễu trắng xen giữa; nhãn là cả chuỗi chữ số; chỉ 300 file có nhãn |

**Số liệu bảng xếp hạng chính thức** (chỉ tính người nộp trong giờ thi; "thử" = điểm > 0):

| Bài | Số người thử | Trung vị điểm | Số người đạt 100 |
| --- | --- | --- | --- |
| Brain Anomaly Detection | 30 | 100 | 22 (73%) |
| Down the Rabbit Hole | 11 | 100 | 9 (82%) |
| The Hieroglyph Hunter | 15 | 100 | 8 (53%) |
| Gabi's coloring book | 22 | 39 | 4 (18%) |
| Digit Tags | 22 | 7 | 3 (14%) |

Bài 1 và 2 gần bằng nhau theo số liệu; Rabbit Hole xếp sau vì có 53 lớp và người dự vòng Intermediate mạnh hơn vòng Easter (dành cho học sinh mới). Nếu học viên hỏi bài nào "dễ nhất", cứ nói hai bài đầu là khởi động.

Ứng viên đã xem nhưng không chọn: Smart Waste Classifier (dễ, gần giống bài 2); Pokédex (150 lớp, không có trọng số pretrained trong đề, thay được bài 2 cho học viên khá); The Grinch Incident (ảnh bị nhiễu, test khác train; trung vị 60,5 – hợp làm bài thêm); Lunar Craters (hồi quy từ ảnh, khá dễ); Dice Counting (cấm pretrained, test ngoài phân phối train – rất khó); Archivist's Cards (CLIP, khó); Star Observatory (ảnh + metadata, trung vị 20); Angry Birds (thiên lệch nền, đề tiếng Anh nhưng phức tạp); Spooky Disaster or Creepy Pizza (âm thanh nhưng là bài điền khuyết chuỗi số); các bài tiếng Romania; bài RL/tìm kiếm (thuộc Buổi 5).

Slide chỉ nêu lý thuyết và kỹ thuật liên quan, **không** hướng dẫn giải. Khi học viên hỏi, gợi ý bằng câu hỏi (ví dụ bài 4: "các cụm của em đang chia theo cái gì? xem thử 10 ảnh mỗi cụm"; bài 5: "nhìn ảnh phổ, đoạn nhiễu trắng trông khác đoạn có tiếng nói thế nào?").

Ghi chú đề:
- Bài 1: đề ghi subtask 2 "chấm bằng 2 x F1-score với các ngưỡng điểm", không nêu ngưỡng cụ thể; subtask 1 nộp vector cho **toàn bộ ảnh train**, file khá lớn (giới hạn 50 MB).
- Bài 2: phần chữ của đề ghi ngưỡng 0,3 → 0,9, còn bảng điểm ghi 0,4 / 0,74 / 0,75; slide dùng bảng điểm.
- Bài 4: thang accuracy trong đề viết theo 100 điểm dù task 1 chỉ 20 điểm; slide chỉ ghi mốc đạt điểm tối đa.
- Bài 5: metric mô tả là "similarity ratio căn các đoạn khớp dài nhất" – giống `difflib.SequenceMatcher.ratio()`; đề không ghi tên hàm, slide chỉ gợi ý dùng để tự chấm.

## Số liệu và code trên slide (đã chạy thử)

Môi trường kiểm tra ngày 16/12/2026: torch 2.15.0 và torchvision 0.29.2 bản CPU, Linux. Toàn bộ khối code Python trên slide chạy hết theo thứ tự trên ảnh giả lập 3 lớp. Hai điểm chưa kiểm tra được vì máy không có GPU và mạng resnet18 dùng trọng số ngẫu nhiên: AMP khi bật trên GPU NVIDIA, và việc tải trọng số pretrained thật.

- Slide 6–7: code OJIA chạy trên bảng giả lập cùng tên cột. Chưa có số liệu thật vì dữ liệu OJIA không nằm trong repo. Khi chữa bài, hỏi học viên tỷ lệ khách test có trong train để kết luận cách chia.
- Slide 8: bảng log là số minh họa, đã ghi rõ trên slide.
- Slide 11: 10 000 ảnh × 224 × 224 × 3 × 4 byte = 6,02 GB.
- Slide 12: 200/255 = 0,784; (0,784 − 0,485)/0,229 = 1,31.
- Slide 10: ảnh `I;16` có giá trị 300, 1000, 40000 qua `convert("L")` đều thành 255.
- Slide 14: ⌈5000/64⌉ = 79.
- Slide 19: −ln 0,9 = 0,105; −ln 0,5 = 0,693; −ln 0,1 = 2,303. Slide 33: ln 2 = 0,69; ln 10 = 2,30; ln 53 = 3,97.
- Slide 24: số tham số đếm từ torchvision: mobilenet_v3_small 2 542 856; efficientnet_b0 5 288 548; resnet18 11 689 512; resnet50 25 557 032.
- Slide 25: file trọng số `resnet18-f37072fd.pth` (URL của `ResNet18_Weights.DEFAULT`); `W.transforms()` = Resize 256, CenterCrop 224, mean/std ImageNet.
- Slide 26: resnet18 đóng băng, `fc` mới K = 10 → 513 × 10 = 5 130 tham số học được.
- Slide 30: 1e-8 ở float16 thành 0; 1e-8 × 65 536 = 6,55e-4 còn giữ được. 65 536 là hệ số ban đầu của `GradScaler`.
- Slide 34: trên ảnh giả lập 3 lớp, loss đi từ khoảng 1,2 xuống dưới 0,01 sau 200 bước.
- Slide 29, 35, 36: đường cong là hình minh họa.
- Slide 44: thông báo lỗi lấy từ lần chạy thật của bản 4 buổi, riêng `CUDA out of memory` và thông báo khác thiết bị là dạng phổ biến trên GPU NVIDIA. Trên Mac, thông báo khác thiết bị là "Tensor for argument input is on cpu but expected on mps".

### Số liệu của phần để dành (`slides/de_danh/`)

- định dạng `['[CLS]', 'a', 'lie', '[SEP]', '[PAD]', '[PAD]']` kiểm bằng tokenizer BERT dựng từ từ điển nhỏ.
- WAV 15 s, 48 kHz, int16 → 720 000 mẫu; resample 16 kHz → 240 000; `MelSpectrogram(16000, n_fft=1024, hop=256, n_mels=64)` trên 1 s → 1×64×63; trên 15 s → 1×64×938; hop 256/16000 = 16 ms.
- Faster R-CNN có 91 mã lớp COCO, trả `boxes`, `labels`, `scores`; DeepLabV3 trả `out` 1×21×H×W, lớp 15 là "person".
- IoU([0,0,4,4], [2,2,6,6]) = 4/28 = 0,1429, khớp `torchvision.ops.box_iou`.

## Chỉ tiêu giáo viên theo dõi (không ghi trên tài liệu học viên)

- Trên lớp: mọi học viên có bản nộp hợp lệ cho bài 1 (cả subtask 1) trong 60 phút, và đã overfit được một batch trước khi chạy dài.
- Tự học: viết lại vòng lặp huấn luyện có AMP, lịch learning rate và checkpoint từ trí nhớ dưới 25 phút; MNIST có điểm và thời gian chạy của hai phương án.
- Trước Buổi 4: mỗi học viên có bảng thời gian một epoch trên máy mang đi thi, và đã nạp được trọng số resnet18 khi ngắt mạng.
