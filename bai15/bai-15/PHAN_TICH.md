PHẢN BIỆN MÃ AI: BÁO CÁO KHÁCH HÀNG THÂN THIẾT
1. Các bộ dữ liệu thử
Bộ	Dữ liệu (buyers, min_orders)	Kết quả đúng	Kết quả mã AI	Đúng/Sai	Sau khi sửa (hàm 1 / hàm 2)
1	(["KH01","KH01"], 2)	["KH01"]	[]	Sai	["KH01"] / ["KH01"]
2	(["KH01","kh01 "], 2)	["KH01"]	[]	Sai	["KH01"] / ["KH01"]
3	(["KH09","KH02","KH09","KH02"], 1)	["KH02","KH09"]	["KH09","KH02"]	Sai	["KH02","KH09"] / ["KH02","KH09"]
4	([" kh03","KH03 ","kh03"], 3)	["KH03"]	[]	Sai	["KH03"] / ["KH03"]
5	(["KH01","KH02"], 2)	[]	[]	Đúng	[] / []
6	([], 2)	[]	[]	Đúng	[] / []
2. Các lỗi tìm được
Lỗi	Bộ dữ liệu	Dòng lệnh gây lỗi	Nguyên nhân
1	Bộ 1	buyers.count(b) > min_orders	Dùng > thay vì >=, bỏ sót khách có đúng số đơn tối thiểu.
2	Bộ 2	buyers.count(b)	Không chuẩn hóa mã khách trước khi đếm.
3	Bộ 3	return result	Không sắp xếp kết quả theo thứ tự tăng dần.
Chạy tay lỗi 1

Dữ liệu: ["KH01", "KH01"], ngưỡng 2.

buyers.count("KH01") = 2.
Điều kiện 2 > 2 là False.
Kết quả AI: [].
Kết quả đúng: ["KH01"].
Chạy tay lỗi 2

Dữ liệu: ["KH01", "kh01 "], ngưỡng 2.

"KH01" xuất hiện 1 lần.
"kh01 " xuất hiện 1 lần.
AI coi đây là hai mã khác nhau.
Sau chuẩn hóa, cả hai đều thành "KH01".

Kết quả đúng: ["KH01"].

Chạy tay lỗi 3

Dữ liệu: ["KH09", "KH02", "KH09", "KH02"], ngưỡng 1.

KH09 được thêm trước.
KH02 được thêm sau.
AI trả về ["KH09", "KH02"].

Kết quả đúng: ["KH02", "KH09"].

3. Độ phức tạp thật của mã AI

Với n đơn và n khách khác nhau:

Số lần gọi count(): n lần.
Mỗi lần count() duyệt n phần tử.
Tổng số lần so sánh của count(): n².
b not in result có thể thực hiện tối đa n(n-1)/2 phép so sánh.

Kết luận:

Thời gian: O(n²).
Bộ nhớ phụ: O(n) vì list result có thể chứa tối đa n phần tử.

Với 50.000 đơn và 25.000 khách khác nhau, số lần so sánh của count() là khoảng 2.500.000.000.

Thời gian đo với 50.000 đơn: ... giây.

Môi trường: Python ..., máy ...

4. Nhật ký giữ – sửa – loại bỏ
Phần trong mã AI	Quyết định	Lý do
Vòng lặp for b in buyers	Giữ	Duyệt từng đơn hàng.
buyers.count(b) > min_orders	Sửa	Chuẩn hóa mã và đổi > thành >=.
b not in result và append	Sửa	Dùng mã đã chuẩn hóa để tránh trùng.
Giá trị trả về result	Sửa	Sắp xếp tăng dần trước khi trả về.
Giải thích O(n), bộ nhớ O(1)	Loại bỏ	Độ phức tạp thực tế là O(n²), bộ nhớ O(n).
5. Giải pháp thứ hai

Ý tưởng:

Chuẩn hóa mã khách bằng strip().upper().
Sắp xếp danh sách mã đã chuẩn hóa.
Duyệt các mã giống nhau liên tiếp để đếm số đơn.
Nếu số đơn >= min_orders, thêm mã vào kết quả.

Mã giả:

text
Tạo danh sách mã đã chuẩn hóa và sắp xếp
result = []
i = 0

Trong khi i < độ dài danh sách:
    Đếm số mã giống nhau liên tiếp
    Nếu số lượng >= min_orders:
        Thêm mã vào result
    Chuyển sang nhóm mã tiếp theo

Trả về result

So sánh hai giải pháp
Tiêu chí	Mã AI đã sửa	Giải pháp thứ hai
Thời gian (Big-O)	O(n²)	O(n log n)
Bộ nhớ phụ	O(n)	O(n)
Thời gian đo 50.000 đơn	... giây	... giây
Dễ đọc	Dễ hiểu	Dễ hiểu
Phù hợp với 100 đơn	Phù hợp	Phù hợp
Phù hợp với 50.000 đơn	Chậm	Phù hợp hơn
Giải pháp chọn cho báo cáo quý

Chọn loyal_customers_fast vì có độ phức tạp thời gian O(n log n), nhanh hơn cách dùng count() với dữ liệu lớn. Giải pháp không sử dụng set, dict hay collections và không làm thay đổi danh sách đầu vào.