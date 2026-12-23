"""Chương trình menu dòng lệnh lịch giao đơn Long Châu. Chạy: python main.py"""
from don_giao import make_sources, add_order, merge_orders, earliest, check_code, check_time


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LONG CHÂU - LỊCH GIAO ĐƠN THUỐC =====")
    print("1. Xem đơn của hai kho")
    print("2. Thêm đơn vào một kho")
    print("3. Xem lịch giao chung")
    print("4. Xem k đơn sớm nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 07:45 | LC1002"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store_a, store_b = make_sources()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
            
                print("Kho A (Quận 1): ")
                show_rows(store_a)
                print("Kho B (Thủ Đức):")
                show_rows(store_b)
            case "2":
                store_input = input("Kho A/B: ")
                code = input("Nhập mã: ")
                time = input("Nhập thời gian: ")
                # if store_input == "A" or store_input == "B":
                #     code = input("Nhập mã đơn hàng: ") 
                #     code = check_code(code)
                #     time = input("Nhập tgian theo dạng HH:MM ")
                #     time = check_time(time)
                try:
                    if store_input == "A":
                        add_order(store_a, store_b, code, time)
                    elif store_input == "B":
                        add_order(store_b, store_a, code, time)
                except:
                    raise "Lỗi"
              
                   
                
                
            case "3":
                break
            case "4":
                break
            case "5":
                print("Đã thoát")
                break
            case _:
                print("Vui lòng nhập 1-5")


if __name__ == "__main__":
    main()
