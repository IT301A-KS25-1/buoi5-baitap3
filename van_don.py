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

    char = text[0].upper()

    if char == " " or char == "-":
        return clean(text[1:])

    return char + clean(text[1:])


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    if digits == "":
        return 0

    digit = int(digits[-1])

    if double:
        digit *= 2

        if digit > 9:
            digit -= 9

    return digit + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    total = luhn_sum(body, True)
    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    code = clean(text)

    if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    return code


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    digits = code[2:]
    return luhn_sum(digits, False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    if codes == []:
        return []

    original_code = codes[0].strip()

    try:
        normalized_code = normalize(original_code)
        valid = is_valid(normalized_code)
    except ValueError:
        valid = False

    remaining = invalid_codes(codes[1:])

    if not valid:
        return [original_code] + remaining

    return remaining


def check_received(parcels, code):
    if parcels == []:
        return False

    if parcels[0][0] == code:
        return True

    return check_received(parcels[1:], code)


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    code = normalize(code_text)

    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    if check_received(parcels, code):
        raise ValueError(f"Mã {code} đã được nhận")

    name = name.strip()

    if name == "":
        raise ValueError("Người nhận không được để trống")

    parcel = [code, name]
    parcels.append(parcel)

    return parcel
