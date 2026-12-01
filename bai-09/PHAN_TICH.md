# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | text: chuỗi, có thể thừa khoảng trắng | Số nguyên giờ từ 0 đến 23 | None nếu chuỗi sai định dạng, ngoài khoảng giờ/phút, hoặc thiếu số 0 ở đầu |
| `count_by_hour(times)` | times: list các chuỗi thời điểm | Tuple (list đúng 24 số nguyên, số dòng lỗi) | Dòng lỗi không làm chương trình dừng, chỉ cộng vào số dòng lỗi |
| `peak_hour_message(times)` | times: list các chuỗi thời điểm | Chuỗi thông báo giờ cao điểm, số đơn, số dòng lỗi | Hai khung giờ bằng nhau chọn giờ sớm hơn; không có đơn hợp lệ trả về "Chưa có đơn hàng hợp lệ." |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Mỗi đơn chỉ thuộc một trong 24 khung giờ nên chỉ cần đếm theo giờ, không cần lưu từng đơn. Danh sách trong kịch bản chạy thử ("20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40") cho các ô khác 0:

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

Ba dòng lỗi: "24:10", "07:60", "9:05".

## 3. Các bước kiểm tra trong parse_hour

1. Xóa khoảng trắng hai đầu bằng strip()
2. Kiểm tra độ dài đúng 5 ký tự
3. Kiểm tra ký tự vị trí 2 là dấu ":"
4. Kiểm tra hai ký tự giờ và hai ký tự phút đều là chữ số
5. Đổi sang số nguyên, kiểm tra giờ từ 0 đến 23 và phút từ 0 đến 59
6. Hợp lệ trả về giờ, ngược lại trả về None

Phải kiểm tra độ dài và dấu ":" trước khi gọi int() vì chuỗi thiếu ký tự hoặc đặt sai vị trí dấu phân cách sẽ làm int() báo ValueError và dừng chương trình.

## 4. Mã giả của peak_hour_message

1. counts, invalid = count_by_hour(times)
2. max_count = 0, peak_hour = None
3. Với hour chạy từ 0 đến 23: nếu counts[hour] > max_count thì cập nhật max_count và peak_hour
4. Nếu peak_hour là None: trả về "Chưa có đơn hàng hợp lệ. Bỏ qua N dòng lỗi."
5. Ngược lại: trả về "Giờ cao điểm: HH:00 - HH:59 (N đơn). Bỏ qua N dòng lỗi."

Chỗ bảo đảm chọn khung giờ sớm hơn khi bằng nhau là điều kiện counts[hour] > max_count: khi số đơn bằng nhau, ô duyệt sau không thay thế ô duyệt trước, mà vòng lặp đi từ giờ 0 nên giờ sớm hơn luôn được giữ.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

So với cách lưu tất cả các giờ rồi sắp xếp: cách đó tốn O(n) bộ nhớ để giữ từng đơn và O(n log n) thời gian sắp xếp. Cách 24 ô đếm chỉ duyệt danh sách một lần mất O(n) thời gian và dùng 24 ô cố định nên bộ nhớ phụ O(1), không đổi theo số đơn.

## 6. Thêm khung giờ vắng nhất

Chỉ cần duyệt 24 ô đếm một lần nữa, bỏ qua các ô bằng 0 và lấy ô nhỏ nhất (duyệt từ giờ 0 và chỉ cập nhật khi nhỏ hơn strict để giờ sớm hơn thắng khi bằng). Không cần lưu thêm gì, không cần đổi cấu trúc dữ liệu. Độ phức tạp không thay đổi: thời gian vẫn O(n) vì duyệt thêm 24 ô cố định, bộ nhớ phụ vẫn O(1).
