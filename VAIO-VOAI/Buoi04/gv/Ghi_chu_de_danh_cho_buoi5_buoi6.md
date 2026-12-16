# Ghi chú để dành cho Buổi 5 và Buổi 6 (chỉ dành cho giáo viên)

Đây là ghi chú Buổi 4 của khung 4 buổi, giữ nguyên nội dung. Slide tương ứng đã chuyển vào `slides/de_danh/`, nên số trang dưới đây là số trang của bản cũ, và lịch buổi học dưới đây không còn dùng. Khi soạn Buổi 5 và Buổi 6, lấy lại từ đây danh sách bài Nitro, ghi chú đề và số liệu đã kiểm tra.

Lịch trình, thời lượng và mốc thời gian dưới đây **không** đưa vào slide hay tài liệu của học viên.

Slide: `slides/main.pdf` (59 trang). Biên dịch: `slides/build.sh`. Sơ đồ: `slides/diagrams/ve_so_do.py` sinh HTML, `xuat_pdf.py` xuất PDF (cần Chrome và mạng để tải font). Lưới, cây trò chơi, mạng Bayes, hành lang HMM vẽ thẳng bằng TikZ trong slide.

## Lịch buổi học (3 giờ online)

| Thời lượng | Hoạt động | Slide |
| --- | --- | --- |
| 5 phút | Mục tiêu, bốn họ thuật toán, khác biệt bài thuật toán / bài dự đoán | 3–5 |
| 10 phút | Chữa MNIST: so điểm và thời gian hai phương án | 6 |
| 30 phút | Live-code tìm đường: BFS, truy vết, UCS, A*, lập lại kế hoạch, trạng thái trừu tượng | 8–16 |
| 20 phút | Học viên làm bài 1 (Grid-Based Pathfinding) trên Nitro | 41 |
| 25 phút | Live-code tác tử và RL: bandit, MDP, Bellman, value iteration, Q-learning, ước lượng mô hình từ log | 18–25 |
| 20 phút | Học viên làm bài 3 (Markov Maze) | 43 |
| 15 phút | Đối kháng: minimax, ghi nhớ, alpha-beta, negamax (trình bày, live-code Nim) | 27–30 |
| 20 phút | Live-code suy luận xác suất: Bayes, liệt kê, Monte Carlo, HMM forward | 32–37 |
| 20 phút | Đọc đề, giới thiệu 5 bài, tự kiểm tra; chiến thuật 5 giờ; tự học, giao bài | 39–40, 46, 48–58 |

So với khung 4 buổi: ba bài "học viên làm có test case" (A*, value iteration, Bayes/HMM) được thay bằng bài Nitro có cổng chấm thật. Không tìm được bài Bayes/HMM nào trên Nitro (đã đọc hết 87 đề), nên phần suy luận xác suất chỉ có live-code; nếu muốn có bài chấm, dùng bài tự tạo theo khung cũ (so P(truy vấn | bằng chứng) sai số ≤ 0,001, Monte Carlo ≤ 0,02). Phần đối kháng không có trong lịch khung gốc nhưng cần cho bài 4 và bài tự học tic-tac-toe; nếu thiếu giờ, chỉ trình bày slide 27–29.

## Năm bài luyện tập trên Nitro AI Judge

Đã quét cả 41 cuộc thi trên `judge.nitro-ai.org/competitions` (3 trang, ngày 15/12/2026) và đọc toàn bộ 87 đề. Mọi bài chọn đều ở chế độ "Solve Tasks" (ai có tài khoản cũng nộp được); nút tải dữ liệu cần đăng nhập.

| # | Bài | Cuộc thi | Link | Lý do xếp ở bậc này |
| --- | --- | --- | --- | --- |
| 1 | Grid-Based Pathfinding | Bucharest Cram School Christmas Training Special | https://judge.nitro-ai.org/competitions/cram-school/christmas-special-2025/2/view | lưới ≤ 20×20 cho sẵn; BFS (30 điểm) rồi Dijkstra + truy vết (70 điểm) |
| 2 | ANPC: Agenția Națională de Protecție a Cercetătorilor | ROAI 2025 – Local Stage (vòng địa phương Romania) | https://judge.nitro-ai.org/competitions/roai-2025/oaia/3/view | tìm kiếm trên trạng thái trừu tượng (qua sông có đảo); phải tự mô hình trạng thái và luật an toàn; n tới 8 thì số trạng thái lớn |
| 3 | Markov Maze | Algolymp PreONIA XI-XII 2026 | https://judge.nitro-ai.org/competitions/algolymp/preonia-xi-xii-2026/1/view | MDP 6×6 có trượt 0,8/0,1/0,1; value iteration ra V (MSE) và chính sách (accuracy) |
| 4 | Vector War | PreIAIO (Nitro Association) | https://judge.nitro-ai.org/competitions/nitro/pre-iaio-2026/2/view | trò chơi hai người, minimax có ghi nhớ; ba mức kết quả (thắng ngay / thắng điểm / hòa) |
| 5 | The Stochastic Rift | CEOAI 2026 – Practice Round 1 | https://judge.nitro-ai.org/competitions/ceoai/ceoai-2026-practice-1/1/view | MDP không biết P, R; chỉ có ~6 000 dòng log thưa, nhiễu; γ = 0,99; điểm theo mũ 4 của MSE |

**Số liệu bảng xếp hạng chính thức** (trang `/leaderboard/complete`, chỉ tính người nộp trong giờ thi; "thử" = điểm > 0):

| Bài | Số người thử | Trung vị điểm | Số người đạt 100 |
| --- | --- | --- | --- |
| Grid-Based Pathfinding | 14 | 100 | 11 (79%) |
| ANPC | 229 | 100 | 206 (90%) |
| Markov Maze | 26 | 100 | 21 (81%) |
| Vector War | 23 | 86 | 9 (39%) |
| The Stochastic Rift | 4 | 61 | 0 |

Theo số liệu, ANPC dễ nhất, nhưng đó là vòng địa phương Romania có hơn 500 thí sinh, nhiều người biết sẵn bài qua sông kinh điển, nên số liệu không so trực tiếp với vòng Christmas Training (vòng dành cho học sinh khá). Thứ tự trên slide theo mức khái niệm: lưới cho sẵn → tự định nghĩa trạng thái → thêm xác suất → thêm đối thủ → không biết mô hình. Bài 1–3 là phần cốt lõi; bài 4–5 dành cho học viên khá.

Ứng viên đã xem nhưng không chọn: Pixel Quest (AICC Round 8; RL từ ảnh 64×64 trong môi trường gymnasium riêng, cần CNN + RL, trung vị 40, không ai đạt 100 – quá nặng cho một buổi, hợp làm bài thêm cho học viên rất khá); Meaning of Life, The Hidden Noise (đại số tuyến tính, không thuộc chủ đề); Project KRAKEN (học hình học từ bóng 5 chiều); Artsa Min (phân cụm + truy hồi văn bản); các bài dự đoán còn lại thuộc Buổi 1–3. Không có bài mạng Bayes / HMM / CSP / suy diễn logic nào.

Slide chỉ nêu lý thuyết và kỹ thuật liên quan, **không** hướng dẫn giải. Khi học viên hỏi, gợi ý bằng câu hỏi, ví dụ:
- Bài 1: "có ô chi phí 0 thì heuristic Manhattan còn chấp nhận được không?"
- Bài 2: "một trạng thái cần ghi những gì? với n = 3 em đếm được bao nhiêu trạng thái hợp lệ?"
- Bài 3: "ô 35 và ô vật cản ghi V bằng bao nhiêu – xem sample_output"
- Bài 4: "trạng thái của ván cần những thông tin nào? có thông tin nào suy ra được từ thông tin khác không?"
- Bài 5: "một cặp (s, a) chỉ xuất hiện 1 lần với phần thưởng 300 – em tin con số đó bao nhiêu?"

Ghi chú đề:
- Bài 1: tiêu đề cột trong đề là `SubpunctID, datapointID, answer` (không phải `subtaskID`) – học viên nên làm theo sample output. Đề không nói toạ độ S, T là (hàng, cột) hay (x, y); file mẫu trong Train Data giúp kiểm tra. Ô có chi phí 0 làm Manhattan không còn là heuristic chấp nhận được.
- Bài 2: đề có bản tiếng Romania, Anh, Hungary trên cùng trang. Đề không định nghĩa rõ "một lần di chuyển" (một lần chèo qua một đoạn bờ–đảo hay cả quãng) và luật có áp dụng trên thuyền không; Subtask 1 (n = 3) là dịp kiểm tra cách hiểu. Không rõ có n nào vô nghiệm không (đề chỉ nói đáp án là số tự nhiên).
- Bài 3: đề gọi chiều lệch là "clockwise / counterclockwise" so với hướng định đi; đề ghi mọi bước không vào đích bị −0,01; hiểu tự nhiên là kể cả bước đâm tường đứng yên. Phải có dòng cho mọi ô 0–35 ở Subtask 1.
- Bài 4: không xem được kích thước N trong dữ liệu khi chưa đăng nhập; nhắc học viên ước lượng số trạng thái (2^N) trước khi chạy.
- Bài 5: đề nói baseline (MSE 4 000) là mức của "tác tử ngây thơ tin hoàn toàn thống kê thô hoặc code mô phỏng có sẵn"; có starter kit (PDF + notebook baseline). Giới hạn 30 phút trên 1 lõi CPU.

## Số liệu và code trên slide (đã chạy thử)

Toàn bộ code trên slide được gom và chạy trong một script kiểm tra (Python 3, numpy; seed cố định). Mọi khối code Python trên slide đều qua `ast.parse`.

- Slide 8–14 (lưới 5×6, S = (0,0), T = (4,5)): BFS ra 9 bước, chi phí 17, duyệt 25 ô; UCS chi phí 9, duyệt 24; A* (Manhattan) chi phí 9, duyệt 20.
- Slide 15: đi theo đường A*, tới (2,1) thì (2,2) bị chặn; kế hoạch mới từ (2,1) tốn 8; tổng đã đi 11; nếu biết trước bản đồ, tối ưu là 9.
- Slide 16: bình 4 lít + 3 lít, đong 2 lít: BFS ra 6 bước.
- Slide 19: bandit 3 tay (0,2 / 0,5 / 0,7), 2 000 lượt, seed 0: ε = 0,1 kéo tay 3 1 787 lần; UCB (c = 2) 1 746 lần.
- Slide 21–23: lưới 4×4 (vật cản ô 5, hố ô 7 = −1, đích ô 15 = +1, bước −0,04, γ = 0,9, trượt 0,8/0,1/0,1): value iteration hội tụ sau 29 vòng (tol 1e−8); bảng V và chính sách trên slide 23 lấy từ lần chạy này. Kiểm tra Bellman ô 14: 0,8 + 0,0813 + 0,0668 = 0,948.
- Slide 24: Q-learning 20 000 tập, α = 0,1, ε = 0,2, seed 0: chính sách khớp 12/13 ô; max Q(0) = 0,331 so với V(0) = 0,306.
- Slide 25: 3 000 dòng log ngẫu nhiên, seed 1: N(0, phải) = 49, P̂(ô 1 | 0, phải) = 0,837.
- Slide 28: Nim 1–3 que: người đi đầu thua khi n ∈ {4, 8}.
- Slide 29: cây [[3,12,8],[2,4,6],[14,5,2]]: giá trị 3, xem 7/9 lá (bỏ 4 và 6).
- Slide 32: P(cửa | báo cửa) = 0,54 / 0,62 = 0,871.
- Slide 34–35: P(Mưa | Ướt) liệt kê = 0,1604 / 0,4484 = 0,3577; Monte Carlo 100 000 mẫu, seed 0: giữ 44 607 mẫu, ước lượng 0,3592.
- Slide 37: HMM hành lang 5 ô, cửa ở 0, 2, 4: sau "cửa" [0,290 0,065 0,290 0,065 0,290]; sau "tường" [0,013 0,443 0,025 0,443 0,077]; sau "cửa" [0,003 0,026 0,428 0,029 0,514].
- Slide 53: số lời giải N-hậu: n = 4 → 2, n = 6 → 4, n = 8 → 92.
- Slide 54: SA 8 hậu, seed 0–4: tìm được lời giải sau 921, 711, 1 793, 69, 308 bước.
- Slide 55: suy diễn tiến từ {quạt quay, màn hình đen, tiếng bíp} ra lỗi màn hình rồi lỗi RAM.
- Slide 6 và 30 (bảng MNIST, các mức ưu tiên): không có số liệu thật, chỉ là khung câu hỏi.

## Chỉ tiêu giáo viên theo dõi (không ghi trên tài liệu học viên)

- Trên lớp: mọi học viên có bản nộp đạt điểm tối đa Subtask 1 của bài 1 (BFS) và đã chạy được value iteration cho bài 3.
- Tự học: viết lại A* từ trí nhớ dưới 15 phút; hoàn thành bài 2 và bài 3; ai khá làm bài 4–5.
- Thi thử 5 giờ ít nhất 3 ngày trước ngày thi (10/01/2027), có trang rút kinh nghiệm.
