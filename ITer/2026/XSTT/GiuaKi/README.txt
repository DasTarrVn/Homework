================================================================================
         BÁO CÁO GIỮA KỲ - XÁC SUẤT VÀ THỐNG KÊ ỨNG DỤNG CHO CNTT
================================================================================
Họ và tên sinh viên : Nguyễn Văn Đức Anh
Mã số sinh viên     : 52500029
Giảng viên hướng dẫn: CN. Dương Trọng Chí
================================================================================

I. CẤU TRÚC THƯ MỤC NỘP BÀI

- 52500029.docx / 52500029.pdf : File báo cáo tiểu luận hoàn chỉnh.
- 52500029/
+ Cau1.py                      : Mã nguồn giải bài toán Câu 1.
+ Cau2.py                      : Mã nguồn giải bài toán Câu 2 (kèm thư mục Cau2/).
+ Cau3.py                      : Mã nguồn giải bài toán Câu 3 (kèm thư mục Cau3/).
+ Cau4.py                      : Mã nguồn giải bài toán Câu 4.
+ Cau5.py                      : Mã nguồn giải bài toán Câu 5 (kèm thư mục Cau5/).
- README.txt                   : Tài liệu tóm tắt mã nguồn và hướng dẫn thực thi.

--------------------------------------------------------------------------------
II. TÓM TẮT NỘI DUNG VÀ KẾT QUẢ TỪNG BÀI TẬP

1. BÀI TẬP 1 (File: Cau1.py) - Mô hình phân loại Gaussian Naive Bayes
   - Thư viện phụ thuộc: numpy, scikit-learn (sklearn.naive_bayes.GaussianNB).
   - Quy trình xử lý:
     + Khởi tạo và khớp (fit) mô hình GaussianNB trên tập huấn luyện X_train 
       (12 mẫu, 2 đặc trưng số học) và nhãn nhị phân y_train.
     + Suy diễn nhãn phân lớp cho 4 mẫu kiểm thử trong X_test bằng hàm predict().
     + Trích xuất ma trận xác suất hậu nghiệm ứng với từng lớp bằng predict_proba()
       và đánh giá độ chính xác tổng thể (Accuracy) so với y_test.
   - Kết quả đầu ra: 
     + In ra Terminal tọa độ từng mẫu kiểm thử, nhãn thực tế, nhãn dự đoán, xác 
       suất hậu nghiệm của lớp 0 và lớp 1 (làm tròn 6 chữ số thập phân) cùng độ 
       chính xác tổng thể đạt 100.00%.

2. BÀI TẬP 2 (File: Cau2.py) - Khảo sát và mô phỏng 5 phân phối xác suất
   - Thư viện phụ thuộc: numpy, scipy (scipy.stats), matplotlib.
   - Quy trình xử lý:
     + Cố định bộ sinh số giả ngẫu nhiên default_rng(100) để đảm bảo tính tái lập.
     + Thiết lập tham số, tính xác suất lý thuyết (qua các hàm cdf, pmf, pdf) và 
       sinh 1.000 mẫu ngẫu nhiên (rvs) cho 5 quy luật phân phối: Chuẩn (loc=0, 
       scale=1), Nhị thức (n=10, p=0.5), Poisson (mu=4), Hình học (p=0.3) và 
       Mũ (tốc độ lambda=2, scale=0.5).
     + Thiết kế lưới đồ thị 2x3 đối sánh trực tiếp tần suất mẫu thực nghiệm với 
       đường cong mật độ/khối xác suất lý thuyết.
   - Kết quả đầu ra:
     + Xuất ra Terminal 5 giá trị xác suất đặc trưng của 5 phân phối.
     + Hiển thị và tự động xuất biểu đồ độ phân giải cao tại "Cau2/cau2_do_thi.png".

3. BÀI TẬP 3 (File: Cau3.py) - Xấp xỉ hằng số Pi bằng phương pháp Monte Carlo
   - Thư viện phụ thuộc: numpy, pandas, matplotlib.
   - Quy trình xử lý:
     + Xác định tọa độ tâm đường tròn I(a, b) = (2, 9) từ 2 chữ số cuối của 
       MSSV 52500029, bán kính R = 0.5 (đường kính bằng 1).
     + Ứng dụng kỹ thuật Vector hóa của NumPy để phát sinh các điểm phân bố đều 
       trong hình vuông cạnh bằng 1 và kiểm tra điều kiện nội tiếp qua các mốc 
       kích thước mẫu n = [100, 1000, 10000, 100000].
     + Trích xuất 2.000 điểm đại diện (slicing [:2000] ở mốc n=10000) để tối ưu 
       hóa hiển thị trên biểu đồ phân tán (Scatter plot) và vẽ đồ thị sự hội tụ 
       của sai số tuyệt đối theo thang đo logarith (log scale).
   - Kết quả đầu ra:
     + Xuất bảng tổng hợp Pandas DataFrame trên Terminal gồm: Số lượng điểm n, 
       Số điểm trong tròn, Giá trị Pi ước tính và Sai số tuyệt đối.
     + Hiển thị và lưu đồ thị minh họa tại "Cau3/cau3_do_thi.png".

4. BÀI TẬP 4 (File: Cau4.py) - Kiểm chứng tính không chệch của phương sai mẫu
   - Thư viện phụ thuộc: numpy, random.
   - Quy trình xử lý:
     + Khởi tạo tham số từ 4 chữ số cuối của MSSV 52500029 (0029 -> a = 0, b = 29).
     + Sinh tổng thể 30.000 phần tử tuân theo phân phối chuẩn N(0, 29^2) và tính 
       phương sai tổng thể tham chiếu sigma^2 (với ddof=0).
     + Thực hiện vòng lặp 1.000 lần rút mẫu ngẫu nhiên độc lập, mỗi mẫu gồm đúng 
       n = 50 phần tử. Tính song song phương sai mẫu có hiệu chỉnh Bessel S^2 
       (ddof=1) và phương sai mẫu chưa hiệu chỉnh S_n^2 (ddof=0).
   - Kết quả đầu ra:
     + Xuất ra Terminal phương sai tổng thể sigma^2, phương sai mẫu lần cuối, 
       kỳ vọng thực nghiệm E[S^2], độ lệch tuyệt đối |E[S^2] - sigma^2|, kỳ vọng 
       E[S_n^2] và tỷ lệ đối chứng E[S_n^2] / E[S^2] = 0.98 (tương ứng 49/50).

5. BÀI TẬP 5 (File: Cau5.py) - Mối quan hệ tiệm cận giữa Nhị thức và Poisson
   - Thư viện phụ thuộc: numpy, scipy (binom, poisson), matplotlib.
   - Quy trình xử lý:
     + Thiết lập bộ tham số thỏa mãn điều kiện sự kiện hiếm: n = 100 phép thử, 
       xác suất thành công p = 0.04 và hệ số cường độ Poisson lambda = n * p = 4.0.
     + Sinh đồng thời 1.000 mẫu ngẫu nhiên cho mỗi phân phối (seed = 42).
     + Tính toán hàm khối xác suất lý thuyết (PMF), tần suất thực nghiệm, kỳ vọng 
       mẫu và phương sai mẫu trên miền k thuộc [0, 14].
   - Kết quả đầu ra:
     + In ra Terminal giá trị lambda, trung bình mẫu và phương sai mẫu của cả 
       hai phân phối để đối chiếu mức độ tương đồng.
     + Hiển thị và lưu biểu đồ cột kép kết hợp đường lý thuyết tại "Cau5/cau5_do_thi.png".

--------------------------------------------------------------------------------
III. HƯỚNG DẪN CÀI ĐẶT MÔI TRƯỜNG VÀ CHẠY CHƯƠNG TRÌNH

1. Yêu cầu môi trường:
   - Python phiên bản 3.8 trở lên.
   - Cài đặt đầy đủ các thư viện khoa học dữ liệu bằng lệnh sau trên Terminal 
     hoặc Command Prompt:
     pip install numpy scipy scikit-learn matplotlib pandas

2. Lưu ý về thư mục lưu ảnh đồ thị:
   - Các tập tin Cau2.py, Cau3.py và Cau5.py có lệnh tự động xuất ảnh đồ thị vào 
     các thư mục con tương ứng ("Cau2/", "Cau3/", "Cau5/"). Đảm bảo các thư mục 
     này đã tồn tại cùng cấp với file code trước khi chạy (hoặc tạo nhanh bằng 
     lệnh: mkdir Cau2 Cau3 Cau5).

3. Lệnh thực thi từng bài tập:
   Mở Terminal / Command Prompt tại thư mục chứa mã nguồn và chạy lần lượt:

   python Cau1.py
   python Cau2.py
   python Cau3.py
   python Cau4.py
   python Cau5.py
================================================================================