"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()
    if sub_choice == "1":
        raw_code = input("Mã vận đơn: ")
        try:
            normalized_code = normalize(raw_code)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        if is_valid(normalized_code):
            print(f"Mã {normalized_code} hợp lệ.")
        else:
            print(f"Mã {normalized_code} sai chữ số kiểm tra.")
    elif sub_choice == "2":
        body = input("9 chữ số đầu: ").strip()
        try:
            digit = check_digit(body)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Mã đầy đủ: JT{body}{digit}")
    else:
        print("Lựa chọn không hợp lệ.")


def receive_menu(parcels):
    """Chức năng 2: nhập mã vận đơn và tên người nhận."""
    raw_code = input("Mã vận đơn: ")
    receiver_name = input("Người nhận: ")
    try:
        parcel = receive(parcels, raw_code, receiver_name)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")


def batch_menu():
    """Chức năng 3: kiểm tra lô mã phân cách bởi dấu phẩy."""
    raw_batch = input("Danh sách mã: ")
    if raw_batch.strip() == "":
        print("Hợp lệ 0/0 mã.")
        return
    raw_codes = raw_batch.split(",")
    bad_list = invalid_codes(raw_codes)
    total_count = len(raw_codes)
    valid_count = total_count - len(bad_list)
    print(f"Hợp lệ {valid_count}/{total_count} mã.")
    if bad_list:
        print("Mã sai: " + ", ".join(bad_list))


def show_parcels(parcels):
    """Chức năng 4: xem danh sách đơn đã nhận."""
    if not parcels:
        print("Chưa có đơn nào.")
        return
    for index, parcel in enumerate(parcels, start=1):
        print(f"{index}. {parcel[0]} | {parcel[1]}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            check_menu()
        elif choice == "2":
            receive_menu(parcels)
        elif choice == "3":
            batch_menu()
        elif choice == "4":
            show_parcels(parcels)
        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()