"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu."""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    if type(rows) is not int or type(cols) is not int or not 1 <= rows <= 26 or not 1 <= cols <= 30:
        raise ValueError("Kích thước phòng không hợp lệ")

    hall = []
    for i in range(rows):
        row = ["."] * cols
        hall.append(row)
    return hall


def make_sample_hall():
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    if not isinstance(text, str) or len(text) < 2:
        raise ValueError("Ghế không hợp lệ")

    text = text.upper()
    if not text[0].isalpha() or not text[0].isascii() or not text[1:].isdigit():
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(text[0]) - ord("A")
    col_index = int(text[1:]) - 1

    if row_index < 0 or row_index >= len(hall) or col_index < 0 or col_index >= len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")

    return row_index, col_index


def book(hall, text):
    row_index, col_index = parse_seat(hall, text)
    seat = text.upper()

    if hall[row_index][col_index] == "X":
        raise ValueError(f"Ghế {seat} đã có người đặt")

    hall[row_index][col_index] = "X"
    return seat


def cancel(hall, text):
    row_index, col_index = parse_seat(hall, text)
    seat = text.upper()

    if hall[row_index][col_index] == ".":
        raise ValueError(f"Ghế {seat} chưa được đặt")

    hall[row_index][col_index] = "."
    return seat


def free_count(hall):
    free = 0
    total = 0

    for row in hall:
        for seat in row:
            total += 1
            if seat == ".":
                free += 1

    return free, total


def find_block(hall, k):
    if type(k) is not int or not 1 <= k <= 10:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    for r in range(len(hall)):
        count = 0

        for c in range(len(hall[r])):
            if hall[r][c] == ".":
                count += 1
            else:
                count = 0

            if count == k:
                start = c - k + 1
                end = c
                first_seat = chr(65 + r) + str(start + 1)
                last_seat = chr(65 + r) + str(end + 1)
                return first_seat, last_seat

    return None