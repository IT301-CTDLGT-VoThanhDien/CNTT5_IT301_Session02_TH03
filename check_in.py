"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

import re

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số.
    Sai báo ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")."""
    code = text.strip()
    if re.fullmatch(r"[A-Za-z]{2}[0-9]{3}", code) is None:
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code.upper()


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError("Số hành khách phải là số nguyên dương")."""
    error_message = "Số hành khách phải là số nguyên dương"
    try:
        count = int(text)
    except ValueError:
        raise ValueError(error_message) from None
    if count <= 0:
        raise ValueError(error_message)
    return count


def first_k(passengers, k):
    """List k hành khách đầu (ít hơn k thì trả tất cả); không làm đổi passengers."""
    return passengers[:k]


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự (ít hơn k thì trả tất cả); không làm đổi passengers."""
    start = max(0, len(passengers) - k)
    return passengers[start:]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối. Trả về (hành khách hoặc None, số lần so sánh mã)."""
    for comparisons, passenger in enumerate(passengers, start=1):
        if passenger[0] == code:
            return passenger, comparisons
    return None, len(passengers)


def find_early_stop(passengers, code):
    """Tìm từ đầu, dựa vào danh sách đã xếp: gặp mã lớn hơn code thì dừng ngay vì phía sau không thể có.
    Trả về (hành khách hoặc None, số lần so sánh mã; mỗi phần tử xét là một lần)."""
    for comparisons, passenger in enumerate(passengers, start=1):
        passenger_code = passenger[0]
        if passenger_code == code:
            return passenger, comparisons
        if passenger_code > code:
            return None, comparisons
    return None, len(passengers)


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã; trả về vị trí (đếm từ 1).
    Lỗi (danh sách giữ nguyên): thông báo của normalize_code, "Mã đặt chỗ <MÃ> đã check-in",
    "Họ tên không được để trống", "Hành lý phải là số nguyên từ 0 đến 40 kg"."""
    code = normalize_code(code_text)
    insert_index = len(passengers)

    for index, passenger in enumerate(passengers):
        if passenger[0] == code:
            raise ValueError(f"Mã đặt chỗ {code} đã check-in")
        if passenger[0] > code:
            insert_index = index
            break

    name = name.strip()
    if not name:
        raise ValueError("Họ tên không được để trống")

    baggage_error = "Hành lý phải là số nguyên từ 0 đến 40 kg"
    try:
        kg = int(kg_text)
    except ValueError:
        raise ValueError(baggage_error) from None
    if not 0 <= kg <= 40:
        raise ValueError(baggage_error)

    passengers.insert(insert_index, [code, name, kg])
    return insert_index + 1


def baggage_stats(passengers):
    """Trả về (tổng kg hành lý, số hành khách có hành lý vượt BAGGAGE_LIMIT kg). Bộ nhớ phụ O(1): không tạo list phụ."""
    total_kg = 0
    over_limit = 0
    for _, _, kg in passengers:
        total_kg += kg
        if kg > BAGGAGE_LIMIT:
            over_limit += 1
    return total_kg, over_limit
