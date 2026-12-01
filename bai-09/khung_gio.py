"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    if not isinstance(text, str):
        return None
    s = text.strip()
    if len(s) != 5 or s[2] != ":":
        return None
    hh = s[:2]
    mm = s[3:]
    if not (hh.isascii() and hh.isdigit() and mm.isascii() and mm.isdigit()):
        return None
    hour = int(hh)
    minute = int(mm)
    if hour > 23 or minute > 59:
        return None
    return hour


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ) (xem đề, mục 2.2)."""
    counts = [0] * 24  # cố định 24 ô đếm, không tăng theo số đơn -> O(1) bộ nhớ
    invalid = 0
    for item in times:  # duyệt đúng 1 lần -> O(n)
        hour = parse_hour(item)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, invalid = count_by_hour(times)
    best_hour = 0
    max_orders = 0
    # Duyệt cố định 24 giờ từ 0..23; chỉ đổi khi lớn hơn hẳn để giữ giờ sớm hơn nếu bằng nhau
    for h in range(24):
        if counts[h] > max_orders:
            max_orders = counts[h]
            best_hour = h

    if max_orders == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return f"Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 ({max_orders} đơn). Bỏ qua {invalid} dòng lỗi."


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
