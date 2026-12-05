"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    if text == "":
        return ""
    first_char = text[0]
    if first_char in (" ", "-"):
        cleaned_first = ""
    else:
        cleaned_first = first_char.upper()
    return cleaned_first + clean(text[1:])


def _luhn_digit_value(digit_char, should_double):
    """Tính giá trị đóng góp của một chữ số theo quy tắc Luhn."""
    value = int(digit_char)
    if should_double:
        doubled = value * 2
        if doubled > 9:
            return doubled - 9
        return doubled
    return value


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    if digits == "":
        return 0
    is_last_digit = len(digits) == 1
    should_double = double if is_last_digit else (not double if len(digits) % 2 == 0 else double)
    current_value = _luhn_digit_value(digits[0], should_double)
    return current_value + luhn_sum(digits[1:], double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    if not isinstance(body, str) or len(body) != 9 or not body.isdigit():
        raise ValueError("Cần đúng 9 chữ số")
    prefix_sum = luhn_sum(body, True)
    return (10 - (prefix_sum % 10)) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    error_msg = "Mã vận đơn phải gồm JT và 10 chữ số"
    if not isinstance(text, str):
        raise ValueError(error_msg)
    cleaned_code = clean(text)
    if len(cleaned_code) != 12 or not cleaned_code.startswith("JT") or not cleaned_code[2:].isdigit():
        raise ValueError(error_msg)
    return cleaned_code


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    return luhn_sum(code[2:], False) % 10 == 0


def _has_code(parcels, target_code, index=0):
    """Kiểm tra đệ quy xem target_code đã tồn tại trong danh sách đơn nhận chưa."""
    if index >= len(parcels):
        return False
    if parcels[index][0] == target_code:
        return True
    return _has_code(parcels, target_code, index + 1)


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    if not codes:
        return []
    trimmed_code = codes[0].strip()
    rest_invalid = invalid_codes(codes[1:])
    try:
        normalized_code = normalize(trimmed_code)
        code_is_ok = is_valid(normalized_code)
    except ValueError:
        code_is_ok = False
    if not code_is_ok:
        return [trimmed_code] + rest_invalid
    return rest_invalid


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    normalized_code = normalize(code_text)
    if not is_valid(normalized_code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if _has_code(parcels, normalized_code):
        raise ValueError(f"Mã {normalized_code} đã được nhận")
    cleaned_name = name.strip() if isinstance(name, str) else ""
    if not cleaned_name:
        raise ValueError("Người nhận không được để trống")
    parcel = [normalized_code, cleaned_name]
    parcels.append(parcel)
    return parcel