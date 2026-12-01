# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders)                  | Kết quả đúng     | Kết quả của mã AI  | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2)            |
| --- | ----------------------------------------------- | -------------------- | ---------------------- | ------------ | ----------------------------------------- |
| 1   | `["KH01", "KH02", "KH01", "KH03", "KH01"]`, 2 | ["KH01"]             | ["KH01"]               | Đúng       | ["KH01"] / ["KH01"]                      |
| 2   | `["KH01", "KH02", "KH01", "KH02"], 2`         | ["KH01", "KH02"]     | []                     | Sai          | ["KH01", "KH02"]/["KH01", "KH02"]         |
| 3   | `["KH03", "KH01", "KH03", "KH01"], 2`         | ["KH01", "KH03"]     | [] / ["KH03", "KH01"] | Sai          | ["KH01", "KH03"]/["KH01", "KH03"]         |
| 4   | [], 2                                           | []                   | []                     | Đúng       | []/[]                                     |
| 5   | `["KH02", "KH01"], 1`                         | `["KH02", "KH01"]` | []                     | Đúng       | `["KH02", "KH01"]`/`["KH02", "KH01"]` |
| 6   | `["KH02", "KH01"]`, 0                         | `["KH02", "KH01"]` | `["KH02", "KH01"]`   | Sai          | `["KH02", "KH01"]`/`["KH02", "KH01"]` |

## 2. Các lỗi tìm được


| Lỗi | Bộ dữ liệu làm lộ lỗi                                 | Dòng lệnh gây lỗi                 | Nguyên nhân                                                                                                                                                                                           |
| ---- | ----------------------------------------------------------- | ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | 2                                                           | `if buyers.count(b) > min_orders `  | Đề bài yêu cầu "từ min_orders" đơn trở lên nhưng AI dùng lớn hơn hẳn, làm bỏ sót toàn bộ số khách đạt được đúng mốc min_orders                                            |
| 2    | 3                                                           | `return result`                     | Đề bài yêu cầu "Xếp tăng dần theo mã" nhưng AI trả về danh sách theo thứ tự xuất hiện trong buyer ["KH03", "KH01"] thay vì ["KH01", "KH03"]                                           |
| 3    | kịch bản 50.000 đơn của 50.000 khách hàng khác nhau | `for b in buyers + buyers.count(b)` | AI nhận định sai với độ phức tạp ở đây là O(n) và bộ nhớ phụ là O(1) trong khi thuật toán này chạy tốn O(n^2) thời gian cũng như O(n) bộ nhớ phụ gây treo máy hoặc chậm |

### Chạy tay lỗi 1

+ Đầu vào: buyer = ["KH01", "KH02", "KH01", "KH02"], min_orders = 2
+ Lần lặp bới b = "KH01": buyer.count("KH01) trả về 2. Điều kiện cho ra kết quả False khiến không thể thêm được "KH01"
+ Tương tự với mã "KH02"

### Chạy tay lỗi 2

+ Đầu vào: buyer = ["KH03", "KH01", "KH03", "KH01"], min_orders = 1
+ Lần lặp 1 b = "KH03": Được lặp lại 2 lần thỏa mãn, thêm vào result
+ Lần 2 b = "KH01": Thỏa mãn điều kiện và cũng thêm vào result
+ Sau khi kết thúc vòng lặp hàm trả về danh sách là ["KH03", "KH01"] => Bị ngược thứ tự tăng dần

### Chạy tay lỗi 3

+ Với n = 5 khách hàng khác nhau với: ["KH01", "KH02", "KH03", "KH04", "KH05"], min_orders = 1:
+ Mỗi bước lặp b, hàm buyer.count đều phải duyệt từ đầu đến cuối phần từ, đồng thời phải so sánh b có trong result chưa, tốn thời gian

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: với n đơn của n khách hàng khác nhau thì mỗi phần từ trong n đơn, count() duyệt toàn bộ n phần tử trong buyer tổng cộng n^2 so sánh

Số lần so sánh của `in result`: Khi n khách đều đạt diều kiện, result tăng lên từ 0 lên n - 1 phần tử bên trong tổng cộng  n (n -1) / 2 lần được so sánh

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(n)

Thời gian đo với 50.000 đơn: 42.1464 giây (Python ..., máy ...)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI                      | Quyết định (giữ / sửa / loại bỏ) | Lý do                                                                                                                                                                  |
| -------------------------------------------- | --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Vòng lặp `for b in buyers`               | Giữ                                    | Vẫn cần phải duyệt qua từng phần tử để kiểm tra từng khách hàng                                                                                            |
| `buyers.count(b) > min_orders`             | Sửa                                    | Đổi dấu > thành >= để lấy khách hàng từ min_orders đơn trở lên                                                                                            |
| `b not in result` và `append`           | Giữ                                    | Ở ham 1 diwux lại để lọc mã trùng của khách hàng khi trả về, ở hàm 2 loại bỏ vì dùng từ điển hoặc sắp xếp đã tự gom nhóm nhóm từng khách |
| Giá trị trả về `result`                | Sửa                                    | Sửa thành return sorted(result) để đảm bảo danh sách mã trả về được sắp xếp tăng đần đúng với yêu cầu                                           |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Sửa                                    | Nhận định sai khi kỹ thuật thuật toán này có độ phức tạp là O(n^2 ) với bộ nhớ phụ sẽ là O(n)                                                       |

## 5. Giải pháp thứ hai

Ý tưởng: Sử dụng cấu trúc từ điển để đếm tần suất mua hàng của khách hàng trong đúng 1 lượt duyệt duy nhất. Sau đó lọc ra các mã khách hàng >= min_orders và dùng sorted() để sắp xếp tăng dần O(kLog(k)) với k <= n là số khách thân thiết 

Mã giả:

HÀM loyal_customers_fast(buyers, min_orders):
    TẠO từ điển counts rỗng
    VỚI MỖI mã khách b TRONG buyers:
        counts[b] <- counts.get(b, 0) + 1

    TẠO danh sách loyal gồm các khóa b trong counts sao cho counts[b] >= min_orders
    TRẢ VỀ sorted(loyal)

| Tiêu chí                              | Mã AI đã sửa                                                       | Giải pháp thứ hai                     |
| --------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------- |
| Thời gian (Big-O)                      | O(n^2)                                                                 | O(nLogn)                                 |
| Bộ nhớ phụ (Big-O)                   | O(n)                                                                   | O(n)                                     |
| Thời gian đo với 50.000 đơn        | Chậm (từ 15 - 25 giây)                                              | Nhanh (từ 0.001  - 0.003 giấy)        |
| Dễ đọc                               | Dễ đọc, ngắn gọn                                                  | Rõ ràng, rành mạch và dễ bảo trì |
| Phù hợp với 100 đơn / 50.000 đơn | Chỉ dùng được cho 100 đơn, treo khi số đơn hơn 50.000 đơn | Phù hợp cho cả 2                      |

Giải pháp chọn cho báo cáo quý và lý do:

Chọn giải pháp 2 vì thực tế báo cáo không có  ít đến vậy, và số lượng đơn hàng có thể đạt được hàng chục hoặc hàng trăm nghìn đơn hàng, thuật toán O(nlogn) Xử lý trong tức thì tránh được tình trạng tắc nghẽn hệ thống như AI đề cập
