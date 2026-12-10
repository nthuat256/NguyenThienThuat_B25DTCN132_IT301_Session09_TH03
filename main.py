"""Chương trình menu dòng lệnh đặt cọc CellphoneS."""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu; lỗi thao tác được in ra và chương trình tiếp tục."""
    customers = make_list()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_choice = input("1. Toàn bộ  2. Một trang 3 khách\nChọn cách xem: ").strip()
            if view_choice == "1":
                print(customers.to_text())
                print("Tổng: %d khách" % customers.count())
            elif view_choice == "2":
                try:
                    start = input("Từ vị trí: ")
                    for position, code in page(customers, start):
                        print("%d. %s" % (position, code))
                except ValueError as error:
                    print("Lỗi: %s" % error)
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "2":
            try:
                code_text = input("Mã khách: ")
                code, position = deposit(customers, code_text)
                print("Đã nhận cọc của %s, vị trí %d." % (code, position))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "3":
            try:
                code_text = input("Mã khách: ")
                position_text = input("Vị trí: ")
                code, position = prioritize(customers, code_text, position_text)
                print("Đã chèn %s vào vị trí %d." % (code, position))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "4":
            try:
                position_text = input("Vị trí: ")
                code, position = cancel_at(customers, position_text)
                print("Đã hủy suất của %s (vị trí %d)." % (code, position))
            except ValueError as error:
                print("Lỗi: %s" % error)
        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
