# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `text: str` | Số nguyên `0..23` (vd `"20:15"` -> `20`) | Bẫy 1 (`" 09:05 "`): trả `9` sau khi `strip()`. Bẫy 2 (`"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""`): trả `None`. |
| `count_by_hour(times)` | `times: list[str]` | Bộ `(counts, invalid)` gồm list 24 số nguyên và số dòng lỗi | Bẫy 1: vẫn cộng vào ô giờ tương ứng. Bẫy 2: tăng `invalid`, không báo lỗi dừng chương trình. Bẫy 5 (rỗng/toàn lỗi): list 24 số `0` và `invalid = len(times)`. |
| `peak_hour_message(times)` | `times: list[str]` | `"Giờ cao điểm: HH:00 - HH:59 (k đơn). Bỏ qua m dòng lỗi."` | Bẫy 3 (bằng nhau): lấy giờ nhỏ hơn (`08:00 - 08:59`). Bẫy 4 (`0..9`): đệm số `0` thành `00`, `08`. Bẫy 5 (0 đơn hợp lệ): `"Chưa có đơn hàng hợp lệ. Bỏ qua m dòng lỗi."`. |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Một ngày chỉ có đúng 24 khung giờ (`0` đến `23`), và bài toán chỉ cần biết tổng số đơn theo từng khung giờ chứ không cần lưu từng đơn lẻ. Vì vậy chỉ cần mảng `counts` gồm 24 ô, mỗi lần đọc được giờ `h` thì tăng `counts[h]` lên 1, sau cùng tìm ô có giá trị lớn nhất.

Các ô khác 0 sau khi chạy danh sách mẫu (`24:10`, `07:60`, `9:05` bị loại, `invalid = 3`):

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

(Các ô giờ còn lại đều bằng `0`.)

## 3. Các bước kiểm tra trong parse_hour

1. Kiểm tra `text` là chuỗi (`str`), sau đó cắt khoảng trắng hai đầu: `s = text.strip()`.
2. Kiểm tra độ dài `len(s) == 5` và ký tự giữa `s[2] == ":"`.
3. Kiểm tra 2 ký tự giờ `s[:2]` và 2 ký tự phút `s[3:]` đều là chữ số ASCII (`0`-`9`).
4. Chuyển sang `int`: `hour = int(s[:2])`, `minute = int(s[3:])`, kiểm tra `hour <= 23` và `minute <= 59`. Đạt hết thì trả về `hour`, sai ở bước nào thì trả về `None`.

Phải kiểm tra độ dài, dấu `:` và ký tự số trước khi gọi `int()` để tránh văng `ValueError` với chuỗi chữ/rỗng (`"ab:cd"`, `""`), đồng thời chặn những chuỗi `int()` vẫn đọc được nhưng sai định dạng như `"+1:05"` hoặc `"9:05"`.

## 4. Mã giả của peak_hour_message

```text
counts, invalid = count_by_hour(times)
best_hour = 0
max_orders = 0

for h = 0 .. 23:
    if counts[h] > max_orders:
        max_orders = counts[h]
        best_hour = h

if max_orders == 0:
    return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
return f"Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 ({max_orders} đơn). Bỏ qua {invalid} dòng lỗi."
```

Chỗ đảm bảo chọn khung giờ sớm hơn khi bằng nhau: vòng `for` duyệt `h` tăng dần từ `0` đến `23` và điều kiện cập nhật là `counts[h] > max_orders` (so sánh lớn hơn hẳn, không dùng `>=`), nên giờ đến sau có số đơn bằng `max_orders` sẽ không ghi đè `best_hour`.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | `O(1)` | `O(1)` |
| `count_by_hour` | `O(n)` | `O(1)` |
| `peak_hour_message` | `O(n)` | `O(1)` |

So với cách lưu tất cả các giờ rồi sắp xếp: cách lưu vào list rồi sắp xếp tốn `O(n log n)` thời gian và `O(n)` bộ nhớ phụ. Với hàng trăm nghìn đơn mỗi ngày, cách 24 ô đếm nhanh hơn vì chỉ duyệt đúng 1 lượt `O(n)` và luôn giữ bộ nhớ phụ ở mức cố định `O(1)`.

## 6. Thêm khung giờ vắng nhất

Không cần sửa `count_by_hour`, vẫn dùng lại mảng 24 ô đếm. Ở bước duyệt 24 ô trong `peak_hour_message` (hoặc một hàm riêng dùng `counts`), chỉ cần thêm 2 biến `quiet_hour` và `min_orders` (khởi tạo lớn hơn mọi số đơn, hoặc `None`): với các ô có `counts[h] > 0`, nếu `min_orders is None` hoặc `counts[h] < min_orders` thì cập nhật `min_orders` và `quiet_hour`.

Độ phức tạp không thay đổi: thời gian vẫn là `O(n)` (cộng thêm kiểm tra trong 24 bước cố định) và bộ nhớ phụ vẫn là `O(1)`.
