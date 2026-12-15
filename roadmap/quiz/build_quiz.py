"""Sinh quiz/data.js (ngân hàng trắc nghiệm Giai đoạn 0) cho quiz.html.
Mỗi câu: (chủ đề, mức, đề, code, đáp án đúng, [3 đáp án sai], giải thích, tự_kiểm)
- tự_kiểm=True: chạy `code`, stdout phải đúng bằng đáp án đúng (tránh sai đáp án).
Thứ tự đáp án được xáo bằng hạt giống cố định. Chạy: python3 build_quiz.py"""
import contextlib, io, json, os, random, sys
here = os.path.dirname(os.path.abspath(__file__))
PY, TOOL, AI, ML = "py", "tool", "ai", "ml"
D, T, K = "Dễ", "Trung bình", "Khó"
Q = []
def q(topic, lv, text, correct, wrong, why, code=None, auto=False):
    Q.append((topic, lv, text, code, correct, wrong, why, auto))
def out(topic, lv, code, correct, wrong, why):
    q(topic, lv, "Đoạn code sau in ra gì?", correct, wrong, why, code=code, auto=True)

# ---------------- Python: đoán kết quả (tự kiểm)
out(PY,D,"print(10 // 3, 10 % 3, -7 // 2)","3 1 -4",["3 1 -3","3.33 1 -3.5","3 1 -3.5"],"`//` là chia nguyên **làm tròn xuống**: -7 // 2 = -4 (không phải -3).")
out(PY,D,'print("3" * 3)',"333",["9","Lỗi TypeError","3 3 3"],"Nhân chuỗi với số nguyên là lặp chuỗi.")
out(PY,D,'print(bool(0), bool("0"), bool(""))',"False True False",["False False False","False True True","True True False"],'`"0"` là chuỗi không rỗng nên là `True`; chỉ `0`, `""`, `[]`, `None`... là `False`.')
out(PY,T,"print(round(2.5), round(3.5))","2 4",["3 4","2 3","3 3"],"Python làm tròn **về số chẵn gần nhất** khi đúng giữa (banker's rounding).")
out(PY,D,"a = [1, 2]\nb = a\nb.append(3)\nprint(a)","[1, 2, 3]",["[1, 2]","[3]","Lỗi"],"`b = a` không sao chép: hai tên cùng trỏ một list.")
out(PY,D,"a = [1, 2]\nb = a[:]\nb.append(3)\nprint(a)","[1, 2]",["[1, 2, 3]","[3]","[1, 2, [3]]"],"`a[:]` tạo bản sao nông nên `a` không đổi.")
out(PY,D,"print(len(set([3, 1, 3, 2, 1])))","3",["5","2","4"],"set loại trùng: {1, 2, 3}.")
out(PY,D,'s = "hello"\nprint(s[1:4], s[::-1])',"ell olleh",["hel olleh","ell hello","hell olleh"],"Cắt lát lấy chỉ số 1,2,3; `[::-1]` đảo chuỗi.")
out(PY,T,'d = {"a": 1, "b": 2}\nd["c"] = d.get("z", 0) + 5\nprint(d)',"{'a': 1, 'b': 2, 'c': 5}",["{'a': 1, 'b': 2}","{'a': 1, 'b': 2, 'c': 0}","KeyError"],"`get` với khóa không có trả về giá trị mặc định 0, không báo lỗi.")
out(PY,D,"print([x * x for x in range(5) if x % 2 == 0])","[0, 4, 16]",["[0, 1, 4, 9, 16]","[1, 9]","[0, 2, 4]"],"Chỉ lấy x chẵn: 0, 2, 4 rồi bình phương.")
out(PY,K,"def f(x, l=[]):\n    l.append(x)\n    return l\n\nprint(f(1), f(2))","[1, 2] [1, 2]",["[1] [2]","[1] [1, 2]","[2] [2]"],"Giá trị mặc định mutable chỉ tạo **một lần**, dùng chung cho mọi lần gọi. Cả hai lần trả về cùng một list.")
out(PY,T,"x = 10\n\ndef g():\n    x = 5\n\ng()\nprint(x)","10",["5","15","UnboundLocalError"],"`x = 5` trong hàm tạo biến cục bộ, biến toàn cục `x` không đổi.")
out(PY,D,"print(7 / 2, 7 // 2)","3.5 3",["3 3","3.5 3.5","3 3.5"],"`/` luôn trả về số thực.")
out(PY,D,'print("a,b,,c".split(","))',"['a', 'b', '', 'c']",["['a', 'b', 'c']","['a,b,,c']","['a', 'b', ' ', 'c']"],"Hai dấu phẩy liền nhau tạo ra chuỗi rỗng.")
out(PY,T,"t = (1, 2, 3)\ntry:\n    t[0] = 9\nexcept Exception as e:\n    print(type(e).__name__)","TypeError",["ValueError","IndexError","AttributeError"],"tuple bất biến: gán phần tử gây `TypeError`.")
out(PY,D,"for i in range(3):\n    print(i, end=' ')","0 1 2",["1 2 3","0 1 2 3","0, 1, 2"],"`range(3)` là 0,1,2; `end=' '` thay xuống dòng bằng khoảng trắng.")
out(PY,D,"print(sum(range(1, 11)))","55",["45","50","66"],"`range(1, 11)` là 1..10, tổng 55.")
out(PY,T,"print(sorted(['b', 'A', 'c']))","['A', 'b', 'c']",["['c', 'b', 'A']","['b', 'A', 'c']","['a', 'b', 'c']"],"So sánh theo mã ký tự: chữ hoa đứng trước chữ thường.")
out(PY,T,"words = ['aa', 'b', 'cccc']\nprint(sorted(words, key=len))","['b', 'aa', 'cccc']",["['aa', 'b', 'cccc']","['cccc', 'aa', 'b']","['b', 'cccc', 'aa']"],"`key=len` sắp theo độ dài tăng dần.")
out(PY,T,"print(list(zip([1, 2, 3], 'ab')))","[(1, 'a'), (2, 'b')]",["[(1, 'a'), (2, 'b'), (3, None)]","[(1, 2, 3), ('a', 'b')]","Lỗi"],"`zip` dừng khi dãy ngắn nhất hết.")
out(PY,T,"print(0.1 + 0.2 == 0.3)","False",["True","Lỗi","None"],"Số thực nhị phân có sai số nhỏ: 0.1 + 0.2 = 0.30000000000000004. So sánh bằng `abs(a-b) < 1e-9`.")
out(PY,D,"print(5 > 3 and not 2 > 4)","True",["False","None","Lỗi"],"`2 > 4` là False, `not False` là True, nên cả hai vế đúng.")
out(PY,D,"print(int(3.9), int(-3.9))","3 -3",["4 -4","3 -4","4 -3"],"`int` **cắt bỏ phần thập phân** (về 0), khác với `//` làm tròn xuống.")
out(PY,T,"i = 0\ns = 0\nwhile i < 5:\n    i += 1\n    if i == 3:\n        continue\n    s += i\nprint(s)","12",["15","10","9"],"Bỏ qua i = 3: 1 + 2 + 4 + 5 = 12.")
out(PY,T,'print([i for i, c in enumerate("abcab") if c == "a"])',"[0, 3]",["[1, 4]","['a', 'a']","[0, 1, 3]"],"`enumerate` cho cặp (chỉ số, ký tự).")
out(PY,T,"from collections import Counter\nprint(Counter('banana').most_common(1))","[('a', 3)]",["[('b', 1)]","[('n', 2)]","[('a', 2)]"],"'banana' có 3 chữ a, 2 chữ n, 1 chữ b.")
out(PY,T,"def fact(n):\n    return 1 if n <= 1 else n * fact(n - 1)\n\nprint(fact(5))","120",["24","60","720"],"5! = 120.")
out(PY,T,'print(f"{3.14159:.2f}|{7:03d}")',"3.14|007",["3.14159|7","3.1|007","3.14|7"],"`:.2f` giữ 2 chữ số thập phân; `:03d` đệm số 0 cho đủ 3 chữ số.")
out(PY,T,"print(max([3, 9, 2], key=lambda x: -x))","2",["9","3","-2"],"`key` đảo dấu nên 'lớn nhất theo -x' chính là số nhỏ nhất.")
out(PY,T,"print(any([0, '', None]), all([1, 'a']))","False True",["True True","False False","True False"],"`any` cần ít nhất một giá trị đúng; `all` cần tất cả đúng.")
out(PY,T,"s = '  Xin chào  '.strip().lower()\nprint(len(s))","8",["12","10","7"],"Sau `strip`: 'xin chào' gồm 8 ký tự (tính cả khoảng trắng giữa).")
out(PY,D,"print(2 ** 10 % 7)","2",["1","6","146"],"2**10 = 1024, 1024 % 7 = 2 (vì 7 × 146 = 1022). `**` được tính trước `%`.")
out(PY,T,"print(list(range(10, 0, -3)))","[10, 7, 4, 1]",["[10, 7, 4, 1, -2]","[10, 7, 4]","[9, 6, 3]"],"Bước -3 từ 10, dừng trước 0.")
out(PY,K,"x = [1, 2, 3]\nfor v in x:\n    if v == 2:\n        x.remove(v)\nprint(x)","[1, 3]",["[1, 2, 3]","[1]","[3]"],"Sửa list khi đang lặp rất dễ sai. Ở đây còn lại [1, 3] vì vòng lặp nhảy qua phần tử sau khi xóa. Hãy lặp trên bản sao.")
out(PY,K,"a = [1, 2, 3]\nb = [a, a]\nb[0].append(4)\nprint(b)","[[1, 2, 3, 4], [1, 2, 3, 4]]",["[[1, 2, 3, 4], [1, 2, 3]]","[[1, 2, 3], [1, 2, 3]]","[[1, 2, 3], 4]"],"Hai phần tử của `b` cùng là **một** list `a`.")
out(PY,T,"print('abc' < 'abd', [1, 2] < [1, 3], (2, 1) < (1, 9))","True True False",["True True True","False True False","True False False"],"So sánh từ điển: so từng phần tử từ trái sang.")
out(PY,T,"def tong(*args):\n    return sum(args)\n\nprint(tong(1, 2, 3), tong())","6 0",["6 None","Lỗi","3 0"],"`*args` gom đối số thành tuple; `sum(())` bằng 0.")

# ---------------- Python: khái niệm
q(PY,D,"Khác biệt chính giữa `print` và `return` trong một hàm là gì?","`return` trả giá trị về cho chỗ gọi hàm; `print` chỉ hiển thị ra màn hình",["`print` trả giá trị về, `return` chỉ hiển thị","Hai lệnh giống nhau, chỉ khác tên","`return` chỉ dùng được ở vòng lặp"],"Hàm không có `return` sẽ trả về `None`, dù bên trong có `print`.")
q(PY,D,"Khi đọc thông báo lỗi (traceback) của Python, nên đọc dòng nào đầu tiên để biết loại lỗi?","Dòng cuối cùng",["Dòng đầu tiên","Dòng ở giữa","Không dòng nào có loại lỗi"],"Traceback đọc từ dưới lên: dòng cuối nêu loại lỗi và thông điệp, các dòng trên cho biết nơi xảy ra.")
q(PY,D,"Kiểu của giá trị `row['toan']` khi đọc file CSV bằng `csv.DictReader` là gì?","str (chuỗi)",["int","float","Phụ thuộc vào nội dung ô"],"CSV luôn đọc ra chuỗi. Phải ép kiểu `float(row['toan'])` trước khi tính toán.")
q(PY,T,"Lệnh nào mở file có chữ tiếng Việt an toàn nhất?","open('f.txt', encoding='utf-8')",["open('f.txt', 'rb', encoding='ascii')","open('f.txt', mode='x')","open('f.txt').utf8()"],"Chỉ định `encoding='utf-8'` để tránh lỗi font/ký tự trên Windows.")
q(PY,T,"Lỗi `UnboundLocalError` thường xuất hiện khi nào?","Trong hàm vừa đọc vừa gán một biến cùng tên với biến toàn cục",["Khi chia cho 0","Khi chỉ số list vượt giới hạn","Khi import thiếu thư viện"],"Chỉ cần có phép gán trong hàm là Python coi biến đó là cục bộ cho cả hàm.")
q(PY,D,"Dùng cấu trúc dữ liệu nào để lưu cặp tên → điểm và tra cứu nhanh theo tên?","dict",["tuple","set","str"],"dict ánh xạ khóa → giá trị, tra cứu trung bình O(1).")
q(PY,T,"Khác biệt giữa `==` và `is` là gì?","`==` so sánh giá trị, `is` so sánh xem có cùng một đối tượng không",["Hai toán tử hoàn toàn giống nhau","`is` so sánh giá trị, `==` so sánh địa chỉ","`is` chỉ dùng cho số"],"`[1] == [1]` là True nhưng `[1] is [1]` là False.")
q(PY,D,"Lệnh `assert x > 0` làm gì khi `x = -1`?","Gây ra `AssertionError`",["In ra False","Bỏ qua và chạy tiếp","Gán x = 0"],"`assert` dùng để kiểm tra nhanh điều kiện, sai thì dừng chương trình.")
q(PY,T,"Cách nào nhanh và đúng để đếm tần suất từng phần tử trong list?","`collections.Counter(lst)`",["`lst.count()` không đối số","`set(lst).sum()`","`sorted(lst).len()`"],"`Counter` trả về dict-like {phần tử: số lần}.")
q(PY,T,"List comprehension `[x for x in lst if x > 0]` làm gì?","Tạo list mới chứa các phần tử dương của `lst`",["Xóa phần tử âm khỏi `lst` ngay tại chỗ","Trả về True/False","Đếm số phần tử dương"],"List comprehension luôn tạo list mới, không sửa list gốc.")
q(PY,K,"Vì sao không nên dùng `def f(x, l=[])`?","Giá trị mặc định mutable được dùng chung giữa các lần gọi",["Cú pháp sai, Python không chạy","Chậm hơn `l=None`","List mặc định luôn rỗng và không thay đổi được"],"Cách chuẩn: `def f(x, l=None): if l is None: l = []`.")
q(PY,T,"Muốn lặp qua cả chỉ số và giá trị của list, nên dùng?","`enumerate(lst)`",["`range(lst)`","`zip(lst)`","`lst.index()`"],"`for i, v in enumerate(lst):`")
q(PY,D,"`x = input()` trả về kiểu gì nếu người dùng nhập 42?","str",["int","float","bool"],"`input()` luôn trả về chuỗi; dùng `int(input())` nếu cần số.")

# ---------------- Terminal & Git
q(TOOL,D,"Lệnh nào in ra thư mục làm việc hiện tại?","pwd",["ls","cd ~","whoami"],"`pwd` = print working directory.")
q(TOOL,D,"Lệnh nào liệt kê cả file ẩn kèm chi tiết?","ls -la",["ls -r","cat -a","dir --hide"],"`-l` là dạng chi tiết, `-a` hiển thị cả file bắt đầu bằng dấu chấm.")
q(TOOL,T,'Lệnh `grep -rn "ERROR" logs/` làm gì?',"Tìm đệ quy dòng chứa ERROR trong thư mục logs/ và in số dòng",["Xóa mọi dòng chứa ERROR","Đổi tên thư mục logs thành ERROR","Đếm số file trong logs/"],"`-r` đệ quy, `-n` hiện số dòng.")
q(TOOL,D,"Lệnh nào kiểm tra tình trạng GPU NVIDIA (bộ nhớ, tiến trình)?","nvidia-smi",["htop","ps aux","lscpu"],"`htop` chủ yếu cho CPU/RAM. GPU dùng `nvidia-smi`.")
q(TOOL,T,"Lệnh `chmod +x run.sh` có tác dụng gì?","Cho phép thực thi file run.sh",["Xóa file run.sh","Mở file bằng trình soạn thảo","Nén file run.sh"],"`x` là quyền execute.")
q(TOOL,D,"Trong Git, thứ tự thao tác đúng để lưu một thay đổi vào lịch sử là?","`git add` rồi `git commit`",["`git commit` rồi `git add`","`git push` rồi `git init`","`git log` rồi `git diff`"],"`add` đưa thay đổi vào vùng staging, `commit` ghi nó vào lịch sử.")
q(TOOL,T,"`git restore file.py` (chưa add) làm gì?","Bỏ các thay đổi chưa commit, đưa file về bản commit gần nhất",["Xóa file khỏi lịch sử","Tạo commit mới","Đẩy file lên GitHub"],"Cẩn thận: thay đổi chưa commit sẽ mất.")
q(TOOL,D,"Lệnh nào xem các commit trước đó, mỗi commit một dòng?","git log --oneline",["git status","git diff","git init"],"`git status` xem trạng thái hiện tại, `git diff` xem khác biệt.")
q(TOOL,T,"`git diff` (không đối số) so sánh cái gì với cái gì?","Thư mục làm việc với vùng staging",["Hai nhánh bất kỳ","Commit đầu tiên với commit cuối","Máy bạn với máy chủ từ xa"],"Muốn xem phần đã `add`: `git diff --staged`.")
q(TOOL,T,"Mục đích của file `.gitignore` là gì?","Liệt kê file/thư mục Git không theo dõi (ví dụ dữ liệu lớn, `.env`)",["Lưu mật khẩu an toàn","Tăng tốc độ commit","Xóa file khỏi máy"],"Không commit dữ liệu lớn, khóa API và file sinh tự động.")
q(TOOL,D,"Để kết nối tới máy chủ GPU từ xa bằng dòng lệnh thường dùng giao thức nào?","SSH",["FTP","SMTP","HTML"],"`ssh user@host` mở phiên terminal an toàn trên máy từ xa.")
q(TOOL,T,"Lệnh `pip install numpy` thực hiện việc gì?","Cài thư viện numpy từ PyPI",["Gỡ numpy","Tạo notebook mới","Cập nhật Python"],"Trong Colab/Jupyter dùng `!pip install ...`.")
q(TOOL,T,"Google Colab và Jupyter Notebook khác nhau chủ yếu ở điểm nào?","Colab chạy trên đám mây của Google (có thể dùng GPU miễn phí có giới hạn); Jupyter thường chạy trên máy của bạn",["Colab không chạy được Python","Jupyter chỉ chạy được C++","Hai cái hoàn toàn trùng nhau"],"Cả hai dùng định dạng `.ipynb`.")
q(TOOL,K,"Lệnh nào **nguy hiểm** nhất và không thể hoàn tác trên Linux?","rm -rf thư_mục",["ls thư_mục","cd thư_mục","mkdir thư_mục"],"`rm` không có thùng rác. Luôn kiểm tra đường dẫn trước khi chạy `rm -r`.")

# ---------------- Tổng quan AI
q(AI,D,"Trong khung PEAS, chữ P là viết tắt của?","Performance measure (thước đo hiệu năng)",["Planning","Perception","Probability"],"PEAS: Performance, Environment, Actuators, Sensors.")
q(AI,D,"Với robot hút bụi, **cảm biến (Sensors)** nào sau đây hợp lý?","Cảm biến bụi, cảm biến va chạm",["Bàn chải","Số mét vuông sạch","Pin sạc"],"Bàn chải là bộ chấp hành (actuator); \"số mét vuông sạch\" là thước đo hiệu năng.")
q(AI,T,"Tác tử phản xạ đơn giản (simple reflex agent) quyết định dựa vào?","Chỉ cảm nhận hiện tại, theo luật điều kiện–hành động",["Toàn bộ lịch sử cảm nhận","Mô hình dự đoán tương lai","Hàm tiện ích tính trên mọi kết quả"],"Nó không có bộ nhớ nên dễ lặp vô hạn trong môi trường quan sát một phần.")
q(AI,T,"Tác tử có **mô hình nội tại (model-based)** hơn tác tử phản xạ đơn giản ở điểm nào?","Nó nhớ trạng thái để suy luận về phần môi trường không quan sát được",["Nó không cần cảm biến","Nó luôn tìm được lời giải tối ưu","Nó không cần luật hành động"],"Trạng thái nội tại cập nhật theo cảm nhận và hành động.")
q(AI,T,"Môi trường **xác định (deterministic)** nghĩa là?","Trạng thái kế tiếp hoàn toàn được quyết định bởi trạng thái hiện tại và hành động",["Tác tử quan sát được toàn bộ môi trường","Môi trường không đổi khi tác tử suy nghĩ","Chỉ có một tác tử"],"Quan sát đầy đủ, tĩnh và đơn tác tử là các trục khác.")
q(AI,T,"Cờ vua thuộc loại môi trường nào theo các trục quan sát, tính xác định, số tác tử?","Quan sát đầy đủ, xác định, nhiều tác tử (đối kháng)",["Quan sát một phần, ngẫu nhiên, một tác tử","Quan sát đầy đủ, ngẫu nhiên, một tác tử","Quan sát một phần, xác định, không có tác tử"],"Poker mới là quan sát một phần (không thấy bài đối thủ).")
q(AI,T,"Xe tự lái trên đường phố là môi trường?","Quan sát một phần, ngẫu nhiên, động, liên tục, nhiều tác tử",["Quan sát đầy đủ, xác định, tĩnh","Rời rạc và tĩnh","Một tác tử và xác định"],"Giao thông thay đổi theo thời gian và có nhiều tác tử khác.")
q(AI,K,"Thế nào là tác tử **duy lý (rational)** theo AIMA?","Chọn hành động kỳ vọng tối đa hóa thước đo hiệu năng dựa trên hiểu biết hiện có",["Luôn chọn hành động cho kết quả tốt nhất thực tế","Biết trước mọi kết quả của hành động","Hành xử giống con người"],"Duy lý không có nghĩa là toàn tri: tác tử chỉ cần tối ưu kỳ vọng trên thông tin có.")
q(AI,T,"Turing test kiểm tra điều gì?","Máy có thể khiến người hỏi không phân biệt được nó với người không",["Máy có thể giải mọi bài toán","Máy có ý thức thật sự","Máy có tốc độ tính toán nhanh"],"Phép thử chỉ đo hành vi trò chuyện, không chứng minh hiểu biết hay ý thức.")
q(AI,D,"\"Mùa đông AI\" (AI winter) là gì?","Giai đoạn kỳ vọng và kinh phí cho AI giảm mạnh sau khi kết quả không đạt hứa hẹn",["Mô hình AI chỉ chạy được vào mùa đông","Một thuật toán tối ưu","Một loại GPU"],"Có hai đợt lớn: giữa thập niên 1970 và cuối 1980 đến đầu 1990.")
q(AI,D,"Quan hệ nào đúng giữa AI, Machine Learning (ML) và Deep Learning (DL)?","DL ⊂ ML ⊂ AI",["AI ⊂ ML ⊂ DL","ML ⊂ DL ⊂ AI","Ba thứ không liên quan"],"Deep Learning là một nhánh của ML (mạng nơ-ron nhiều tầng), ML là một nhánh của AI.")
q(AI,D,"Bài toán phân loại thư rác là loại học nào?","Học có giám sát (phân loại)",["Học không giám sát (phân cụm)","Học tăng cường","Tối ưu tổ hợp"],"Dữ liệu có nhãn spam / không spam.")
q(AI,D,"Gom khách hàng thành các nhóm giống nhau mà **không có nhãn** là bài toán?","Phân cụm (học không giám sát)",["Hồi quy","Phân loại có giám sát","Dịch máy"],"Ví dụ: K-means.")
q(AI,D,"Dự đoán giá nhà theo diện tích là bài toán?","Hồi quy",["Phân loại nhị phân","Phân cụm","Sinh ảnh"],"Đầu ra là số thực liên tục.")
q(AI,T,"Vì sao phải chia dữ liệu thành tập huấn luyện, kiểm định (validation) và kiểm tra (test)?","Để đánh giá mô hình trên dữ liệu chưa thấy và chọn siêu tham số mà không rò rỉ thông tin",["Để tăng số lượng mẫu","Để mô hình học nhanh hơn","Chỉ để dễ lưu trữ"],"Tập test chỉ dùng một lần cuối để báo cáo.")
q(AI,T,"Hiện tượng **overfitting** là gì?","Mô hình rất tốt trên tập huấn luyện nhưng kém trên dữ liệu mới",["Mô hình kém trên cả huấn luyện lẫn dữ liệu mới","Mô hình huấn luyện quá nhanh","Mô hình có quá ít tham số"],"Kém trên cả hai gọi là underfitting.")
q(AI,K,"Tập dữ liệu có 95% mẫu là lớp A. Mô hình luôn đoán A có accuracy bao nhiêu và vì sao nó vô dụng?","95%, nhưng recall của lớp còn lại bằng 0",["50%, vì chỉ đoán một lớp","100%, vì lớp A chiếm đa số","5%, vì bỏ sót lớp B"],"Accuracy đánh lừa khi dữ liệu mất cân bằng; hãy dùng precision, recall, F1.")
q(AI,T,"Precision đo điều gì?","Trong các mẫu mô hình dự đoán là dương, bao nhiêu phần trăm thật sự dương",["Trong các mẫu thật sự dương, bao nhiêu được tìm ra","Tỉ lệ dự đoán đúng trên toàn bộ","Tỉ lệ mẫu âm"],"Precision = TP / (TP + FP). Recall = TP / (TP + FN).")
q(AI,T,"Một xét nghiệm bệnh nặng cần hạn chế bỏ sót người bệnh. Nên ưu tiên chỉ số nào?","Recall",["Precision","Accuracy","Số tham số mô hình"],"Bỏ sót (FN) rất nguy hiểm nên muốn recall cao.")
q(AI,T,"Hàm mất mát (loss) dùng để làm gì khi huấn luyện?","Đo mức sai lệch giữa dự đoán và nhãn để tối ưu tham số",["Chia dữ liệu thành các tập","Tăng độ phân giải ảnh","Chọn ngôn ngữ lập trình"],"Gradient descent giảm loss bằng cách đi ngược hướng gradient.")
q(AI,K,"Learning rate quá lớn trong gradient descent thường gây ra?","Loss dao động hoặc tăng, không hội tụ",["Hội tụ nhanh và chính xác hơn","Loss luôn bằng 0","Không ảnh hưởng gì"],"Bước nhảy quá lớn vượt qua điểm cực tiểu. Quá nhỏ thì hội tụ rất chậm.")
q(AI,T,"Hàm softmax có tính chất nào sau đây?","Biến vector điểm số thành các xác suất không âm có tổng bằng 1",["Đầu ra có thể âm","Tổng đầu ra bằng số lớp","Chỉ dùng được cho hồi quy"],"Dùng ở tầng cuối của bài toán phân loại nhiều lớp.")
q(AI,T,"Trong KNN, tăng k rất lớn (gần bằng số mẫu) thường dẫn đến?","Mô hình quá đơn giản (underfitting), gần như luôn đoán lớp đa số",["Overfitting nặng","Mô hình không cần dữ liệu","Độ chính xác luôn tăng"],"k = 1 thường overfit, k quá lớn underfit.")
q(AI,T,"Vì sao nên chuẩn hóa (scale) đặc trưng trước khi dùng KNN hoặc gradient descent?","Để các đặc trưng có thang đo chênh lệch lớn không lấn át khoảng cách và gradient",["Để dữ liệu ít hơn","Để đổi nhãn thành số","Không cần thiết"],"Ví dụ: tuổi (0–100) và thu nhập (0–10⁹) khác thang rất xa.")
q(AI,D,"Neuron nhân tạo tính đầu ra như thế nào?","Tổng có trọng số của đầu vào cộng bias, rồi qua hàm kích hoạt",["Chỉ cộng các đầu vào","Chỉ lấy giá trị lớn nhất","Sắp xếp các đầu vào"],"y = f(w·x + b).")
q(AI,T,"Tại sao mạng nơ-ron cần hàm kích hoạt phi tuyến (như ReLU)?","Không có nó, nhiều tầng tuyến tính chồng lại vẫn chỉ là một phép biến đổi tuyến tính",["Để tăng số tầng","Để chạy trên CPU","Để giảm bộ nhớ"],"Phi tuyến giúp mạng biểu diễn được hàm phức tạp.")
q(AI,T,"CNN đặc biệt phù hợp với dạng dữ liệu nào?","Ảnh (dữ liệu dạng lưới có cấu trúc không gian)",["Bảng tính không có cấu trúc","Chỉ văn bản dài","Chỉ dữ liệu âm thanh thô"],"Tích chập chia sẻ trọng số và khai thác tính cục bộ của ảnh.")
q(AI,T,"Thư viện nào thường dùng để xây dựng và huấn luyện mạng nơ-ron trong các cuộc thi AI hiện nay?","PyTorch",["Matplotlib","Pandas","Requests"],"Matplotlib để vẽ, Pandas để xử lý bảng.")
q(AI,K,"Quy tắc đạo đức: một mô hình tuyển dụng cho kết quả khác nhau theo giới tính. Đây thuộc vấn đề nào?","Thiên lệch (bias) và công bằng (fairness) của mô hình",["Underfitting","Tràn bộ nhớ GPU","Lỗi cú pháp"],"Thiên lệch thường đến từ dữ liệu huấn luyện; cần kiểm tra theo từng nhóm.")

# ---------------- Sinh dữ liệu
def check(code, correct):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {"__name__": "__quiz__"})
    got = buf.getvalue().strip()
    return got == correct, got
rng = random.Random(2027)
data, bad = [], 0
for i, (topic, lv, text, code, correct, wrong, why, auto) in enumerate(Q, 1):
    if auto:
        ok, got = check(code, correct)
        if not ok:
            bad += 1; print("SAI ĐÁP ÁN câu", i, repr(correct), "thực tế", repr(got))
    assert len(wrong) == 3 and correct not in wrong, i
    opts = [correct] + wrong
    rng.shuffle(opts)
    data.append(dict(id=i, t=topic, l=lv, q=text, c=code, o=opts, a=opts.index(correct), e=why))
if bad: sys.exit(1)
with open(os.path.join(here, "data.js"), "w", encoding="utf-8") as f:
    f.write("window.QUIZ=" + json.dumps(data, ensure_ascii=False) + ";\n")
from collections import Counter
print("Đã tạo", len(data), "câu;", dict(Counter(d["t"] for d in data)), "; vị trí đáp án:", dict(Counter(d["a"] for d in data)))
