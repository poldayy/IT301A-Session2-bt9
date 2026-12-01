def parse_hour(text):
    if not isinstance(text, str):
        return None

    # Bỏ khoảng trắng bằng chỉ số, không sao chép chuỗi dài.
    left = 0
    right = len(text) - 1
    while left <= right and text[left].isspace():
        left += 1
    while right >= left and text[right].isspace():
        right -= 1

    if right - left + 1 != 5 or text[left + 2] != ':':
        return None

    hour_text = text[left:left + 2]
    minute_text = text[left + 3:left + 5]
    if not (hour_text.isascii() and hour_text.isdigit()
            and minute_text.isascii() and minute_text.isdigit()):
        return None

    hour = int(hour_text)
    minute = int(minute_text)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None

    return hour


def count_by_hour(times):
    # Chỉ cấp phát 24 ô đếm, không phụ thuộc số đơn: O(1) bộ nhớ.
    counts = [0] * 24
    invalid_count = 0

    # Duyệt dữ liệu đúng một lần, không lưu lại từng đơn.
    for text in times:
        hour = parse_hour(text)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)
    peak_hour = 0

    # Duyệt 24 ô theo thứ tự tăng dần; chỉ cập nhật khi lớn hơn.
    # Nếu bằng nhau, giữ giờ sớm hơn. Chi phí bước này là O(1).
    for hour in range(1, 24):
        if counts[hour] > counts[peak_hour]:
            peak_hour = hour

    peak_count = counts[peak_hour]
    if peak_count == 0:
        return f'Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi.'

    return (f'Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 '
            f'({peak_count} đơn). Bỏ qua {invalid_count} dòng lỗi.')


if __name__ == '__main__':
    times = [
        '20:15', ' 09:05 ', '20:47', '13:30', '24:10',
        '21:02', '20:59', '07:60', '9:05'
    ]

    print('parse_hour(" 09:05 "):', parse_hour(' 09:05 '),
          '| parse_hour("24:10"):', parse_hour('24:10'))
    counts, invalid_count = count_by_hour(times)
    print('Số đơn lúc 20 giờ:', counts[20], '| số dòng lỗi:', invalid_count)
    print(peak_hour_message(times))
    print(peak_hour_message(['13:10', '08:00', '13:55', '08:30']))
    print(peak_hour_message(['00:00', '00:59', '08:30']))
    print(peak_hour_message(['ab:cd', '']))
    print(peak_hour_message([]))
