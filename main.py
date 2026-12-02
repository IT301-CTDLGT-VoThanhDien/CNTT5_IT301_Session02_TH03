"""Chương trình menu dòng lệnh quầy check-in Vietjet. Chạy: python main.py"""

from check_in import (
    BAGGAGE_LIMIT,
    baggage_stats,
    check_in,
    find_early_stop,
    find_linear,
    first_k,
    format_passenger,
    last_k,
    make_passengers,
    normalize_code,
    parse_count,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    """In mỗi hành khách một dòng "<số thứ tự>. <thông tin>"."""
    for position, passenger in enumerate(passengers, start=1):
        print(f"{position}. {format_passenger(passenger)}")


def view_menu(passengers):
    """Chức năng 1, menu phụ: 1 toàn bộ, 2 k người đầu, 3 k người cuối (hỏi k)."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
        return
    if choice not in ("2", "3"):
        print("Lựa chọn không hợp lệ.")
        return

    try:
        count = parse_count(input("Số hành khách: "))
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    selected_passengers = first_k(passengers, count) if choice == "2" else last_k(passengers, count)
    print_list(selected_passengers)


def checkin_menu(passengers):
    """Chức năng 2: hỏi mã, họ tên, hành lý; in vị trí trong danh sách hoặc "Lỗi: <thông báo>"."""
    code_text = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg_text = input("Hành lý ký gửi (kg): ")
    try:
        position = check_in(passengers, code_text, name, kg_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    code = passengers[position - 1][0]
    print(f"Đã check-in {code} ở vị trí {position}/{len(passengers)}.")


def find_menu(passengers):
    """Chức năng 3, menu phụ: 1 tìm tuần tự, 2 tìm có dừng sớm; in kết quả kèm số lần so sánh."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    choice = input("Chọn cách tìm: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    try:
        code = normalize_code(input("Mã đặt chỗ: "))
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    if choice == "1":
        method = "Tìm tuần tự"
        passenger, comparisons = find_linear(passengers, code)
    else:
        method = "Tìm có dừng sớm"
        passenger, comparisons = find_early_stop(passengers, code)

    result = format_passenger(passenger) if passenger is not None else f"không có {code}"
    print(f"{method}: {result} (so sánh {comparisons} mã).")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    passengers = make_passengers()
    try:
        while True:
            show_menu()
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                view_menu(passengers)
            elif choice == "2":
                checkin_menu(passengers)
            elif choice == "3":
                find_menu(passengers)
            elif choice == "4":
                total_kg, over_limit = baggage_stats(passengers)
                print(f"Tổng hành lý: {total_kg} kg. Vượt {BAGGAGE_LIMIT} kg: {over_limit} hành khách.")
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
    except EOFError:
        # Luồng nhập đã kết thúc nên chương trình đóng quầy.
        pass

    print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")


if __name__ == "__main__":
    main()
