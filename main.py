from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def print_vouchers(vouchers):
    for position, (code, value) in enumerate(vouchers, start=1):
        print(f"{position}. {code} | {value}k")


def view_menu(vouchers):
    if not vouchers:
        print("Lô voucher đang trống.")
        return

    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        print_vouchers(vouchers)
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
    elif choice == "2":
        try:
            count = int(input("Số voucher: "))
            if count <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        recent = (vouchers[-position] for position in range(1, min(count, len(vouchers)) + 1))
        print_vouchers(recent)
    else:
        print("Lựa chọn không hợp lệ.")


def issue_menu(vouchers):
    code_text = input("Mã voucher: ")
    value_text = input("Giá trị (nghìn đồng): ")
    try:
        code, value = issue(vouchers, code_text, value_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã phát {code} trị giá {value}k. Lô có {len(vouchers)} voucher.")


def duplicate_menu(vouchers):
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        duplicates = find_duplicates_v1(vouchers)
    elif choice == "2":
        duplicates = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not duplicates:
        print("Không có mã trùng.")
        return
    summary = ", ".join(f"{code} ({count} lần)" for code, count in duplicates)
    print(f"Mã trùng: {summary}")


def benchmark_menu():
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous = None
    for size, first_ms, second_ms in benchmark(SIZES):
        first_text = f"{first_ms:.2f}"
        second_text = f"{second_ms:.2f}"
        if previous is not None:
            previous_first, previous_second = previous
            first_text += f" (x{first_ms / previous_first:.1f})"
            second_text += f" (x{second_ms / previous_second:.1f})"
        print(f"{size} | {first_text} | {second_text}")
        previous = first_ms, second_ms


def main():
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            issue_menu(vouchers)
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
