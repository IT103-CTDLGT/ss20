"""Lịch giao đơn thuốc trong ngày của Long Châu: hai kho đã xếp theo giờ, trộn thành một lịch giao chung."""


def make_sources():
    """Có sẵn. Dữ liệu mẫu: hai kho, mỗi kho là list các cặp (giờ giao, mã đơn) đã xếp theo giờ."""
    store_a = [("08:00", "LC1001"), ("09:30", "LC1003"), ("11:15", "LC1006")]
    store_b = [("07:45", "LC1002"), ("09:30", "LC1004"), ("10:00", "LC1005"), ("13:20", "LC1007")]
    return store_a, store_b


def check_time(text):
    """Có sẵn. Giờ giao dạng HH:MM từ 06:00 đến 22:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "22:00":
        raise ValueError("Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00")
    return t


def check_code(code:str):
    """Mã đơn dạng LC và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    if len(code) != 6 or not code.startswith('LC') or not code[2:].isdigit():
        raise ValueError('Mã đơn không đúng định dạng')
    return code.upper()


def add_order(store:list, other, code, time_text):
    """Thêm đơn vào cuối kho store (other là kho còn lại, để kiểm tra trùng mã); trả mã đã chuẩn hóa.
    Kho phải luôn đã xếp theo giờ: giờ mới không được sớm hơn đơn cuối của kho.
    """
    codes = check_code(code)
    time = check_time(time_text)
    if codes in store or codes in other:
        raise "Mã đã trùng"
    print("Giờ:", store[-1][0])
    if time < store[-1][0]:
        raise "Giờ mới không được sớm hơn đơn cuối"
    # store.append(codes, time)
    store.append((code, time))


def merge_orders(store_a, store_b):
    """Trộn hai kho thành list MỚI theo giờ; cùng giờ thì đơn của kho A trước; trả (list, số phép so sánh).

    Tự viết phép trộn bằng hai chỉ số, không dùng hàm sắp xếp có sẵn; không sửa hai kho.
    Mỗi lần so giờ của hai đơn tính 1 phép so sánh; phần nối đuôi không tính.
    """
    raise NotImplementedError


def earliest(store_a, store_b, k_text):
    """k đơn giao sớm nhất của lịch chung (k từ 1 đến tổng số đơn)."""
    raise NotImplementedError


