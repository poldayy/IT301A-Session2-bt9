# PHÂN TÍCH VÀ THIẾT KẾ – THỐNG KÊ KHUNG GIỜ ĐẶT HÀNG

## 1. Phân tích Input/Output

| Hàm | Đầu vào | Đầu ra thông thường | Trường hợp đặc biệt |
|---|---|---|---|
| `parse_hour(text)` | `text`: chuỗi (`str`) dạng `HH:MM` | Số nguyên từ 0 đến 23; ví dụ `"20:15"` → `20` | Bỏ khoảng trắng hai đầu: `" 09:05 "` → `9`. Sai định dạng, ngoài khoảng, chuỗi rỗng → `None`. `"00:00"` → `0`. |
| `count_by_hour(times)` | `times`: danh sách chuỗi (hoặc iterable chuỗi) | Tuple `(counts, invalid_count)`, gồm list đúng 24 số nguyên và số dòng lỗi (`int`) | Dòng sai tăng `invalid_count`; các giờ bằng nhau vẫn được đếm riêng; giờ 0 được đếm tại `counts[0]`. Danh sách rỗng trả về 24 số 0 và 0 lỗi; toàn dòng lỗi trả về 24 số 0 và số dòng lỗi tương ứng. |
| `peak_hour_message(times)` | `times`: danh sách chuỗi (hoặc iterable chuỗi) | Chuỗi (`str`) chứa giờ cao điểm, số đơn và số dòng lỗi | Hòa thì chọn giờ nhỏ hơn; dùng hai chữ số để hiển thị giờ; không có đơn hợp lệ thì trả thông báo tương ứng, vẫn kèm số dòng lỗi. |

### Đối chiếu năm bẫy

| Bẫy | `parse_hour` | `count_by_hour` | `peak_hour_message` |
|---|---|---|---|
| 1. Khoảng trắng hai đầu | `" 09:05 "` → `9` | Tăng ô 9 | Đơn hợp lệ được tính vào giờ 09 |
| 2. Dòng sai | `"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""` → `None` | Không tăng ô giờ; mỗi dòng tăng số lỗi thêm 1 | Hiển thị tổng số dòng bị bỏ qua |
| 3. Hòa | Trả giờ của từng chuỗi bình thường | Ví dụ ô 8 và ô 13 cùng bằng 2 | Chọn 08:00 - 08:59 |
| 4. Giờ một chữ số | `"00:00"` → `0`, `"08:00"` → `8` | Tăng ô 0 hoặc ô 8 | Hiển thị `00` hoặc `08` bằng `:02d` |
| 5. Không có đơn hợp lệ | Mỗi dòng lỗi trả `None`; không gọi hàm nếu danh sách rỗng | 24 ô đều bằng 0 | `Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi.` nếu có 2 dòng lỗi; nếu rỗng thì 0 lỗi |

## 2. Thiết kế 24 ô đếm

Trong một ngày chỉ có 24 giờ, từ 0 đến 23. Mỗi đơn hợp lệ thuộc duy nhất một giờ, nên chỉ cần `counts = [0] * 24`. Khi đọc được giờ `h`, tăng `counts[h]` thêm 1. Dòng lỗi chỉ làm tăng `invalid_count`.

Sau khi đọc hết dữ liệu, ô có giá trị lớn nhất tương ứng với giờ cao điểm. Không cần lưu mã đơn, phút đặt hoặc thứ tự xuất hiện của từng đơn. Số ô đếm không tăng theo số đơn.

Do đề chưa cung cấp tệp chạy thử gốc hoặc danh sách đầy đủ, bài làm sử dụng dữ liệu minh họa khớp chính xác kết quả Console yêu cầu:

```python
times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10",
         "21:02", "20:59", "07:60", "9:05"]
```

Sơ đồ 24 ô đếm sau khi xử lý (ô trống có giá trị 0):

```text
Giờ:  | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 |
Đếm:  |    |    |    |    |    |    |    |    |
Giờ:  | 08 | 09 | 10 | 11 | 12 | 13 | 14 | 15 |
Đếm:  |    |  1 |    |    |    |  1 |    |    |
Giờ:  | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
Đếm:  |    |    |    |    |  3 |  1 |    |    |
```

Có 6 đơn hợp lệ, 3 dòng lỗi và giờ cao điểm là 20 (3 đơn). Danh sách minh họa chỉ dùng trong phần chạy thử, không được tạo trong các hàm thống kê.

## 3. Các bước kiểm tra trong `parse_hour`

1. Nếu dữ liệu không phải chuỗi, trả về `None` (kiểm tra bổ sung để tránh lỗi kiểu dữ liệu).
2. Dùng hai chỉ số `left`, `right` để bỏ khoảng trắng hai đầu bằng `isspace()` mà không sao chép chuỗi. Cách này tương đương `strip()` về kết quả kiểm tra nhưng giữ bộ nhớ phụ O(1) ngay cả với chuỗi dài.
3. Kiểm tra độ dài đúng 5 ký tự và ký tự thứ ba của phần đã bỏ khoảng trắng là `:`. Nếu sai, trả về `None`.
4. Lấy hai ký tự đầu làm giờ và hai ký tự cuối làm phút. Kiểm tra cả hai phần đều gồm chữ số ASCII từ 0 đến 9 bằng `isascii()` và `isdigit()`.
5. Chuyển giờ, phút sang số nguyên bằng `int()`.
6. Kiểm tra `0 <= hour <= 23` và `0 <= minute <= 59`; nếu sai, trả về `None`.
7. Trả về `hour` nếu tất cả điều kiện hợp lệ.

Phải kiểm tra độ dài trước khi truy cập `text[left + 2]` để tránh `IndexError` với chuỗi ngắn. Kiểm tra dấu hai chấm để không chấp nhận chuỗi như `"20-15"`. Kiểm tra chữ số trước `int()` để tránh `ValueError`, đồng thời từ chối những biểu diễn không đúng dạng HH:MM như `"+8:05"` hoặc `" 8:05"`. Kiểm tra ASCII cũng tránh trường hợp một số ký tự Unicode được `isdigit()` chấp nhận nhưng `int()` không chuyển được.

## 4. Mã giả `peak_hour_message`

```text
HÀM peak_hour_message(times):
    counts, invalid_count ← count_by_hour(times)
    peak_hour ← 0
    CHO hour chạy từ 1 đến 23:
        NẾU counts[hour] > counts[peak_hour]:
            peak_hour ← hour
    peak_count ← counts[peak_hour]
    NẾU peak_count = 0:
        TRẢ VỀ thông báo chưa có đơn hợp lệ, kèm invalid_count
    TRẢ VỀ thông báo giờ cao điểm (hai chữ số), peak_count và invalid_count
```

Điều kiện cập nhật là `>` chứ không phải `>=`. Do duyệt giờ theo thứ tự tăng dần, khi hai giờ có cùng số đơn lớn nhất, giờ sớm hơn đã được chọn trước và không bị thay thế. Ví dụ ô 8 và ô 13 cùng có 2 đơn, giờ 8 được giữ lại.

Cần kiểm tra `hour is None` trong hàm đếm, không dùng `if not hour`, vì 0 là giờ hợp lệ nhưng có giá trị logic False.

## 5. Mở rộng tìm giờ vắng nhất có đơn

Tận dụng list 24 ô đếm đã có. Khởi tạo `least_hour = None`, duyệt từ giờ 0 đến 23. Bỏ qua ô có giá trị 0; cập nhật `least_hour` nếu chưa tìm được giờ nào hoặc ô hiện tại có số đơn nhỏ hơn ô đang giữ.

```python
least_hour = None
for hour in range(24):
    if counts[hour] > 0:
        if least_hour is None or counts[hour] < counts[least_hour]:
            least_hour = hour
```

Nếu bằng nhau, cách trên giữ giờ sớm hơn. Nếu `least_hour` vẫn là `None`, không có đơn hợp lệ. Không cần duyệt lại dữ liệu đầu vào, có thể tìm giờ vắng nhất cùng lượt duyệt 24 ô với giờ cao điểm. Thời gian vẫn O(n) và bộ nhớ phụ vẫn O(1) theo mô hình của đề bài.

## 6. Độ phức tạp

Gọi `n` là số dòng đầu vào. Theo giả định mỗi dòng có độ dài giới hạn (chuỗi giờ và khoảng trắng ngắn):

| Hàm | Thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| `parse_hour` | O(1) | O(1) | Xử lý một chuỗi giờ ngắn, số thao tác cố định |
| `count_by_hour` | O(n) | O(1) | Duyệt n dòng một lần, chỉ 24 ô đếm và một biến đếm lỗi |
| `peak_hour_message` | O(n) | O(1) | Gọi hàm đếm một lần rồi duyệt tối đa 24 ô: O(n + 24) |

### So sánh với lưu tất cả giờ hợp lệ rồi sắp xếp

| Phương pháp | Thời gian (trường hợp xấu nhất) | Bộ nhớ phụ |
|---|---|---|
| List 24 ô đếm | O(n) | O(1) |
| Lưu mọi giờ rồi sắp xếp và đếm | O(n log n) | O(n) |

Nếu chỉ có `k` dòng hợp lệ, phương pháp sắp xếp mất O(n + k log k) thời gian và O(k) bộ nhớ để lưu các giờ, chưa kể bộ nhớ sắp xếp. Trường hợp xấu nhất `k = n`. Phương pháp 24 ô đếm không cần sắp xếp và không lưu lại từng đơn.

**Lưu ý về độ dài chuỗi:** Nếu dòng lỗi hoặc khoảng trắng có độ dài không giới hạn, `parse_hour` mất tối đa O(L) thời gian cho một dòng dài L. Tổng thời gian của hai hàm thống kê là O(n + S), với S là tổng độ dài các chuỗi. Bộ nhớ phụ vẫn O(1) vì dùng hai chỉ số để bỏ khoảng trắng, chỉ cắt hai phần dài đúng 2 ký tự, không sao chép cả chuỗi. Bảng trên dùng mô hình chuỗi ngắn và biến số nguyên có kích thước cố định theo Lesson 04; số ô thống kê luôn cố định là 24.
