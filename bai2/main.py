"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên") from None


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:  # hết dữ liệu nhập thì thoát êm
            break
        if choice == "1":
            if route:
                print(" -> ".join(f"{n}. {name}" for n, name in enumerate(route, 1)))
            else:
                print("Lộ trình đang rỗng.")
        elif choice in ("2", "3", "4"):
            # Mọi lỗi dữ liệu chỉ in ra rồi quay lại menu chính
            try:
                if choice == "2":
                    pos = read_pos("Vị trí chèn: ")
                    name = input("Tên điểm dừng: ")
                    shifted = insert_stop(route, pos, name)
                    print(f"Đã chèn vào vị trí {pos} (dịch {shifted} điểm).")
                elif choice == "3":
                    pos = read_pos("Vị trí xóa: ")
                    name, shifted = remove_stop(route, pos)
                    print(f"Đã xóa {name} (dịch {shifted} điểm).")
                else:
                    print("1. Đảo ngược lộ trình")
                    print("2. Bắt đầu từ điểm thứ k")
                    sub = input("Chọn (1-2): ").strip()
                    if sub == "1":
                        print(f"Đã đảo ngược ({reverse_route(route)} lần đổi chỗ).")
                    elif sub == "2":
                        k = read_pos("Bắt đầu từ điểm thứ: ")
                        print(f"Đã xoay ({rotate_route(route, k)} lần đổi chỗ).")
                    else:
                        print("Lựa chọn không hợp lệ.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
