from ghep_phu_kien import (
    add_accessory,
    check_amount,
    closest_pair,
    exact_pair,
    format_amount,
    make_catalog,
)


def format_pair(pair):
    first, second = pair
    first_text = f"{first[1]} {first[2]} ({format_amount(first[0])})"
    second_text = f"{second[1]} {second[2]} ({format_amount(second[0])})"
    return f"{first_text} + {second_text}"


def show_catalog(catalog):
    for index, (price, code, name) in enumerate(catalog, start=1):
        print(f"{index}. {code} | {name} | {format_amount(price)}")
    print(f"Có {len(catalog)} phụ kiện")


def main():
    catalog = make_catalog()
    print("===== FPT SHOP - GHÉP PHỤ KIỆN THEO NGÂN SÁCH =====")

    while True:
        print("1. Xem danh mục")
        print("2. Ghép vừa đúng ngân sách")
        print("3. Ghép sát ngân sách nhất")
        print("4. Thêm phụ kiện")
        print("5. Thoát")

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            show_catalog(catalog)
        elif choice == "2":
            try:
                budget = check_amount(input("Ngân sách: "))
                pair, steps = exact_pair(catalog, budget)
                label = format_amount(budget)
                if pair is None:
                    print(f"{label}: không có hai món nào vừa đúng, {steps} bước")
                else:
                    print(f"{label}: {format_pair(pair)}, {steps} bước")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                budget = check_amount(input("Ngân sách: "))
                pair, remainder = closest_pair(catalog, budget)
                label = format_amount(budget)
                if pair is None:
                    print(f"{label}: không đủ mua hai món")
                else:
                    print(f"{label}: {format_pair(pair)}, còn dư {format_amount(remainder)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                raw_price = input("Giá: ")
                code = input("Mã phụ kiện: ")
                name = input("Tên phụ kiện: ")
                price = check_amount(raw_price)
                position = add_accessory(catalog, price, code, name)
                normalized_code = code.strip().upper()
                print(f"Đã thêm {normalized_code} ở vị trí {position}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print(f"Danh mục có {len(catalog)} phụ kiện. Tạm biệt!")
            break
        else:
            print("Lỗi: Lựa chọn không hợp lệ")
        print()


if __name__ == "__main__":
    main()
