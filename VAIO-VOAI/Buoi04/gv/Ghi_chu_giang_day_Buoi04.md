# Ghi chú giảng dạy – Buổi 4 (chỉ dành cho giáo viên)

Lịch trình, thời lượng và mốc thời gian dưới đây **không** đưa vào slide hay tài liệu của học viên.

Slide: `slides/main.pdf` (51 trang theo số ở chân trang, không tính trang mục lục đầu mỗi phần). Biên dịch: `slides/build.sh`. Sơ đồ: `slides/diagrams/ve_so_do.py` sinh HTML, `xuat_pdf.py` xuất PDF (cần Chrome và mạng để tải font).

Bản 4 buổi của deck này dạy tìm kiếm, tác tử và suy luận xác suất. Các phần đó nằm ở `slides/de_danh/`: các file `*_cho_buoi5.tex` dùng cho Buổi 5, `chien_thuat_cho_buoi6.tex` dùng cho Buổi 6. Ghi chú đi kèm: `gv/Ghi_chu_de_danh_cho_buoi5_buoi6.md`.

## Lịch buổi học (3 giờ online, theo khung 7 buổi)

Giáo viên giới thiệu bằng slide, không chạy notebook trên lớp.

| Thời lượng | Hoạt động | Slide |
| --- | --- | --- |
| 5 phút | Mục tiêu, các kỹ thuật mới, từ vựng | 3–5 |
| 10 phút | Chữa MNIST: so điểm và thời gian của fine-tune và trích đặc trưng | 6–7 |
| 45 phút | Baseline văn bản: NFC, link, emoji, teencode; TF-IDF theo từ và ký tự; Naive Bayes, LogisticRegression, LinearSVC; F1 nhiều lớp; blending; file nộp | 8–21 |
| 30 phút | Transformer và vector câu: khi nào đáng dùng, chọn mô hình, chạy không có mạng, tokenizer, văn bản dài, fine-tune, ước lượng thời gian, phương án CPU | 22–30 |
| 15 phút | Âm thanh: tần số lấy mẫu, cùng độ dài và âm lượng, ảnh phổ mel, CNN của Buổi 3 | 31–34 |
| 55 phút | Học viên làm bài theo độ khó tăng dần: Gigel & LLMs (1 sao), COVID-19 (2 sao), The Hieroglyph Hunter (3 sao), Digit Tags (5 sao); tắt AI và internet trừ cổng nộp | 35–42 |
| 20 phút | Chữa lỗi, đo tác dụng của NFC, kiến thức tự học, giao bài | 43–50 |

Nếu thiếu giờ: bỏ qua slide 16 (văn bản và cột số, hai bài đầu không bắt buộc cần tới) và slide 24 (bảng mô hình, học viên đọc ở nhà). Slide 40 (tìm câu gần nghĩa) chỉ cần cho Hieroglyph Hunter. Slide 47–48 (cửa sổ trượt, CTC, tăng cường dữ liệu) chủ yếu cho Digit Tags.

Lúc học viên làm bài phải tắt internet, nên ai muốn thử vector câu hay Transformer cần tải mô hình về **trước buổi học**. Nhắc học viên chạy đoạn "lúc còn mạng" ở slide 25 trong phần tự học của Buổi 3. Bài Gigel & LLMs và COVID-19 không cần mô hình pretrained để có baseline.

## Bài luyện tập trên Nitro AI Judge

Chọn từ các cuộc thi đã kết thúc, ở chế độ "Solve Tasks" (ai có tài khoản cũng nộp được). Học viên cần đăng nhập để tải dữ liệu.

| # | Bài | Cuộc thi | Link | Lý do xếp ở bậc này |
| --- | --- | --- | --- | --- |
| 1 | Gigel & LLMs | Cram School Beginner 2 | https://judge.nitro-ai.org/competitions/cram-school/cram-school-educational-2/2/view | một subtask phân loại văn bản khoảng 2 500 mẫu; đạt tối đa ở F1 0,8 |
| 2 | COVID-19 | Cram School Intermediate 2 | https://judge.nitro-ai.org/competitions/cram-school/intermediate-2/2/view | tweet nhiễu, nhiều lớp cảm xúc; subtask 1 chỉ đếm theo ngày |
| 3 | The Hieroglyph Hunter | PreIAIO (Nitro) | https://judge.nitro-ai.org/competitions/nitro/pre-iaio-2026/4/view | emoji → câu tiếng Anh; chỉ có vài cặp ví dụ, phải dùng vector câu pretrained |
| 4 | Digit Tags | RISE Open Qualifier 2 | https://judge.nitro-ai.org/competitions/nitro/rise-2026-open-qualifier-2/2/view | âm thanh 15 giây, 48 kHz, nhiễu trắng xen giữa; nhãn là cả chuỗi chữ số; chỉ 300 file có nhãn |

Số liệu bảng xếp hạng chính thức (ghi ngày 15/12/2026): Hieroglyph Hunter 15 người thử, trung vị 100, 8 người đạt 100; Digit Tags 22 người thử, trung vị 7, 3 người đạt 100. Digit Tags khó hơn hẳn ba bài còn lại, nên giao làm bài tự học dài.

**Độ khó trên slide (1–5 sao, cùng một thang cho mọi buổi):** Gigel & LLMs 1, COVID-19 2, The Hieroglyph Hunter 3, Digit Tags 5. Đây là đánh giá của người soạn, không phải số liệu của Nitro: dựa vào số liệu ở trên, cấp của cuộc thi và số kỹ thuật phải kết hợp. Slide không gắn bài với loại học viên; mọi học viên làm theo thứ tự độ khó tăng dần.

Trang bài luyện tập chỉ nêu đề, lý thuyết và kỹ thuật liên quan, **không** hướng dẫn giải. Khi học viên hỏi, gợi ý bằng câu hỏi:

- Gigel & LLMs: "lớp nào kéo F1 xuống? đọc thử 10 văn bản của lớp đó bị đoán sai".
- COVID-19: "chữ hoa, @tên và đường link có giúp phân biệt cảm xúc không? em đo bằng cách nào?".
- Hieroglyph Hunter: "in token của một chuỗi emoji ra, mô hình đang nhìn thấy gì?".
- Digit Tags: "nhìn ảnh phổ, đoạn nhiễu trắng trông khác đoạn có tiếng nói thế nào?".

Ghi chú đề:

- Tweet COVID-19 là tiếng Anh, nên chuẩn hóa NFC gần như không làm điểm thay đổi. Ngôn ngữ của Gigel & LLMs chưa xem được vì cần đăng nhập, giáo viên kiểm tra trước buổi học. Muốn học viên thấy tác dụng, cho chạy `ty_le_biet` (slide 45) trên vài câu tiếng Việt, một nửa đổi sang NFD.
- COVID-19: thang F1 trong đề viết theo 0–100.
- Digit Tags: metric mô tả giống `difflib.SequenceMatcher.ratio()`, đề không ghi tên hàm. Slide chỉ gợi ý dùng để tự chấm.

## Số liệu và code trên slide (đã chạy thử)

Môi trường kiểm tra ngày 16/12/2026: torch 2.16.0 và torchaudio 2.11.1 bản CPU, transformers 5.27.1, scikit-learn 1.10.0, Linux. Toàn bộ khối code Python trên slide đã chạy hết, trên văn bản tiếng Việt tự sinh và file WAV giả lập. Mô hình dùng để thử là `paraphrase-multilingual-MiniLM-L12-v2` thật. Riêng slide 25 chỉ chạy phần tải và lưu, chưa thử bằng cách ngắt mạng hẳn.

Chưa kiểm tra: fine-tune trên GPU; PhoBERT (giới hạn 256 token và yêu cầu tách từ ghi theo tài liệu của mô hình); điểm thật trên các bài Nitro, vì tải dữ liệu cần đăng nhập.

- Slide 6: √(0,992 × 0,008 / 8 400) = 0,00097. 8 400 là 20% của 42 000 ảnh MNIST.
- Slide 7: số liệu minh họa, đã ghi rõ trên slide.
- Slide 9: "tốt" NFC dài 3, NFD dài 5. `TfidfVectorizer` mặc định tách "sản phẩm tốt" dạng NFD thành "sa", "pha", "to", vì dấu rời không khớp `\w`, còn các mảnh một ký tự bị bỏ.
- Slide 10: ba ví dụ trong bảng là kết quả thật của `lam_sach`.
- Slide 13: kiểm bằng `TfidfVectorizer()` mặc định; idf 1,288 và 1,693; trọng số trong d1 là 0,474 / 0,623 / 0,623.
- Slide 14: `char_wb`, chuỗi 2–3 ký tự: "không" có 11 chuỗi, chung 10 với "khôngg", chung 6 với "khong". Bản cũ ghi "tốt" và "tôt" chung nhiều chuỗi con là không đúng (chỉ 2 trên 7), đã bỏ.
- Slide 17: kiểm bằng `MultinomialNB()`: P(khen | "pin đẹp") = 0,524.
- Slide 19: accuracy 0,900; F1 weighted 0,853; F1 macro 0,474.
- Slide 20: 66 bộ trọng số bước 0,1 có tổng bằng 1.
- Slide 24: dung lượng là kích thước file trọng số trên Hugging Face: 471, 542, 540, 1 116 và 91 MB.
- Slide 26: token in ra từ mô hình trên. Ký tự đầu từ thật là `▁` (U+2581), slide in bằng `_` vì font không có.
- Slide 29: số giây mỗi batch là minh họa; 8 000 / 16 × 3 = 1 500 batch.
- Slide 32: RMS (0,3; −0,4) = 0,354.
- Slide 33–34: 1 giây ở 16 kHz cho ảnh phổ 64 × 63; 2 giây cho 64 × 126.
- Slide 31: `torchaudio.load` bản 2.11 báo lỗi nếu không cài thêm `torchcodec`, nên slide dùng `scipy` và `soundfile`.
- Slide 43: thông báo lấy từ lần chạy thật, riêng `device-side assert triggered` là dạng phổ biến trên GPU NVIDIA. Văn bản quá dài ở mô hình kiểu BERT báo `expanded size of the tensor`, ở mô hình kiểu RoBERTa thường báo `index out of range in self`.
- Slide 47: file 15 giây, cửa sổ 0,5 giây, trượt 0,25 giây cho 59 đoạn. Độ phẳng phổ trên dữ liệu giả lập: nhiễu trắng khoảng 0,57, âm 440 Hz gần 0.

## Chỉ tiêu giáo viên theo dõi (không ghi trên tài liệu học viên)

- Trên lớp: mọi học viên có bản nộp hợp lệ cho Gigel & LLMs trong 30 phút đầu, bằng TF-IDF và mô hình tuyến tính trên CPU.
- Tự học: viết lại baseline TF-IDF có NFC từ trí nhớ dưới 15 phút.
- Trước Buổi 5: nhận đủ notebook văn bản kèm điểm CV của từng mô hình và bản blend; mỗi học viên đã nạp được một mô hình vector câu khi ngắt mạng.
