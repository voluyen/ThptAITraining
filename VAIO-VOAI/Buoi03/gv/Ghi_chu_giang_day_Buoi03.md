# Ghi chú giảng dạy – Buổi 3 (chỉ dành cho giáo viên)

Lịch trình, thời lượng và mốc thời gian dưới đây **không** đưa vào slide hay tài liệu của học viên.

Slide: `slides/main.pdf` (62 trang). Biên dịch: `slides/build.sh`. Sơ đồ: `slides/diagrams/ve_so_do.py` sinh HTML, `xuat_pdf.py` xuất PDF (cần Chrome và mạng để tải font).

## Lịch buổi học (3 giờ online)

| Thời lượng | Hoạt động | Slide |
| --- | --- | --- |
| 5 phút | Mục tiêu, bốn nhóm kỹ thuật, từ vựng học sâu | 2–4 |
| 15 phút | Chữa bài: log thí nghiệm, notebook phân cụm | 5–6 |
| 45 phút | Live-code pipeline ảnh: tensor, `Dataset`/`DataLoader`, transforms, CNN, loss, optimizer, vòng lặp train/val, checkpoint, file nộp, kiểm tra nhỏ | 7–23, 25 |
| 20 phút | Live-code transfer learning: resnet18, đóng băng / mở dần, trích đặc trưng + LR, TTA | 26–33 |
| 20 phút | Live-code Transformer cho văn bản: tokenizer, fine-tune, ước lượng thời gian, vector câu, chạy offline | 34–40 |
| 10 phút | Âm thanh: waveform, ảnh phổ mel (trình bày, không live-code) | 41–45 |
| 45 phút | Học viên làm bài 1 (Brain Anomaly), ai xong làm bài 2 (Rabbit Hole); tắt AI và internet trừ cổng nộp | 46–53 |
| 20 phút | Chữa lỗi (slide 24), kiến thức tự học, giao bài | 24, 54–61 |

So với khung 4 buổi: phần "học viên làm phân loại ảnh có bấm giờ" dùng hai bài Nitro (bài 1–2) thay cho bộ CIFAR-10 cắt nhỏ, vì có cổng chấm thật và ngưỡng điểm. Nếu mạng lớp yếu, vẫn có thể dùng CIFAR-10 cắt nhỏ như kế hoạch cũ. Phần âm thanh không live-code nhưng cần cho bài 5 và bài tự học.

## Năm bài luyện tập trên Nitro AI Judge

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

Ứng viên đã xem nhưng không chọn: Smart Waste Classifier (dễ, gần giống bài 2); Pokédex (150 lớp, không có trọng số pretrained trong đề, thay được bài 2 cho học viên khá); The Grinch Incident (ảnh bị nhiễu, test khác train; trung vị 60,5 – hợp làm bài thêm); Lunar Craters (hồi quy từ ảnh, khá dễ); Dice Counting (cấm pretrained, test ngoài phân phối train – rất khó); Archivist's Cards (CLIP, khó); Star Observatory (ảnh + metadata, trung vị 20); Angry Birds (thiên lệch nền, đề tiếng Anh nhưng phức tạp); Spooky Disaster or Creepy Pizza (âm thanh nhưng là bài điền khuyết chuỗi số); các bài tiếng Romania; bài RL/tìm kiếm (thuộc Buổi 4).

Slide chỉ nêu lý thuyết và kỹ thuật liên quan, **không** hướng dẫn giải. Khi học viên hỏi, gợi ý bằng câu hỏi (ví dụ bài 4: "các cụm của em đang chia theo cái gì? xem thử 10 ảnh mỗi cụm"; bài 5: "nhìn ảnh phổ, đoạn nhiễu trắng trông khác đoạn có tiếng nói thế nào?").

Ghi chú đề:
- Bài 1: đề ghi subtask 2 "chấm bằng 2 x F1-score với các ngưỡng điểm", không nêu ngưỡng cụ thể; subtask 1 nộp vector cho **toàn bộ ảnh train**, file khá lớn (giới hạn 50 MB).
- Bài 2: phần chữ của đề ghi ngưỡng 0,3 → 0,9, còn bảng điểm ghi 0,4 / 0,74 / 0,75; slide dùng bảng điểm.
- Bài 4: thang accuracy trong đề viết theo 100 điểm dù task 1 chỉ 20 điểm; slide ghi "(thang trong đề)".
- Bài 5: metric mô tả là "similarity ratio căn các đoạn khớp dài nhất" – giống `difflib.SequenceMatcher.ratio()`; đề không ghi tên hàm, slide chỉ gợi ý dùng để tự chấm.

## Số liệu và code trên slide (đã chạy thử)

Môi trường kiểm tra: torch 2.15.0, torchvision 0.29.2, torchaudio 2.11.1, transformers 5.27.1, scikit-learn 1.6.1 (venv tạm, macOS, thiết bị `mps`). Toàn bộ pipeline ảnh (Dataset → DataLoader → train 3 epoch → checkpoint → submission → TTA → trích đặc trưng resnet18 + LR) chạy hết trên ảnh giả lập 3 lớp.

- Slide 9: 10 000 ảnh × 224 × 224 × 3 × 4 byte = 6,02 GB.
- Slide 10: ⌈5000/64⌉ = 79.
- Slide 14: `CNNNho(10)` có 25 578 tham số; batch 64×3×32×32 → thân 64×32×8×8 → đầu ra 64×10.
- Slide 15: −ln 0,9 = 0,105; −ln 0,1 = 2,303; ln 10 = 2,303.
- Slide 24: mọi thông báo lỗi lấy từ lần chạy thật (64×8192 khi đưa ảnh 64×64 vào mạng thiết kế cho 32×32). Thông báo khác thiết bị trên GPU NVIDIA là dạng phổ biến "Expected all tensors to be on the same device…"; trên Mac đo được "Tensor for argument input is on cpu but expected on mps".
- Slide 27: số tham số đếm từ torchvision: mobilenet_v3_small 2 542 856; efficientnet_b0 5 288 548; resnet18 11 689 512; resnet50 25 557 032.
- Slide 28: file trọng số `resnet18-f37072fd.pth` (URL của `ResNet18_Weights.DEFAULT`); `W.transforms()` = Resize 256, CenterCrop 224, mean/std ImageNet.
- Slide 29: resnet18 đóng băng, `fc` mới K = 10 → 5 130 tham số học được.
- Slide 35: định dạng `['[CLS]', 'a', 'lie', '[SEP]', '[PAD]', '[PAD]']` kiểm bằng tokenizer BERT dựng từ từ điển nhỏ.
- Slide 41–43: WAV 15 s, 48 kHz, int16 → 720 000 mẫu; resample 16 kHz → 240 000; `MelSpectrogram(16000, n_fft=1024, hop=256, n_mels=64)` trên 1 s → 1×64×63; trên 15 s → 1×64×938; hop 256/16000 = 16 ms.
- Slide 56–57: Faster R-CNN có 91 mã lớp COCO, trả `boxes`, `labels`, `scores`; DeepLabV3 trả `out` 1×21×H×W, lớp 15 là "person".
- Slide 58: IoU([0,0,4,4], [2,2,6,6]) = 4/28 = 0,1429, khớp `torchvision.ops.box_iou`.
- Slide 5, 19: bảng log và đường cong loss là ví dụ minh họa, đã ghi rõ trên slide.

## Chỉ tiêu giáo viên theo dõi (không ghi trên tài liệu học viên)

- Trên lớp: mọi học viên có bản nộp hợp lệ cho bài 1 (cả subtask 1) và đã chạy được vòng lặp huấn luyện cho bài 2.
- Tự học: viết lại vòng lặp huấn luyện từ trí nhớ dưới 25 phút; MNIST có điểm và thời gian chạy của hai phương án.
- Trước Buổi 4: mỗi học viên có bảng thời gian một epoch trên máy mang đi thi, và đã nạp được trọng số resnet18 khi ngắt mạng.
