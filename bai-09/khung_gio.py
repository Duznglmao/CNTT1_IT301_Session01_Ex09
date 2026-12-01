"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    """Trả về giờ 0..23 nếu chuỗi HH:MM hợp lệ, ngược lại trả về None."""

    if not isinstance(text, str):
        return None

    text = text.strip()

    if len(text) != 5:
        return None

    if text[2] != ":":
        return None

    if not (text[0:2].isdigit() and text[3:5].isdigit()):
        return None

    hour = int(text[0:2])
    minute = int(text[3:5])

    if hour < 0 or hour > 23:
        return None

    if minute < 0 or minute > 59:
        return None

    return hour


def count_by_hour(times):
    """Trả về list 24 số đếm đơn theo giờ và số dòng không hợp lệ."""

    counts = [0] * 24
    invalid = 0

    for time_text in times:
        hour = parse_hour(time_text)

        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1

    return counts, invalid


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm."""

    counts, invalid = count_by_hour(times)

    max_count = 0
    peak_hour = None

    for hour in range(24):
        if counts[hour] > max_count:
            max_count = counts[hour]
            peak_hour = hour

    if peak_hour is None:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."

    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - "
        f"{peak_hour:02d}:59 ({max_count} đơn). "
        f"Bỏ qua {invalid} dòng lỗi."
    )


if __name__ == "__main__":
    times = [
        "20:15",
        " 09:05 ",
        "20:47",
        "13:30",
        "24:10",
        "21:02",
        "07:60",
        "20:59",
        "9:05",
        "13:01",
        "21:40",
    ]

    print(
        'parse_hour(" 09:05 "):',
        parse_hour(" 09:05 "),
        '| parse_hour("24:10"):',
        parse_hour("24:10"),
    )

    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)

    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
