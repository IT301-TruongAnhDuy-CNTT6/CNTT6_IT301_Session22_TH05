def make_catalog():
    return [
        (90000, "FS204", "Dán màn hình"),
        (150000, "FS201", "Ốp lưng"),
        (250000, "FS207", "Cáp sạc nhanh"),
        (250000, "FS209", "Giá đỡ điện thoại"),
        (390000, "FS203", "Củ sạc 20W"),
        (490000, "FS206", "Chuột không dây"),
        (650000, "FS202", "Sạc dự phòng"),
        (890000, "FS205", "Tai nghe không dây"),
    ]


def check_amount(value):
    error_message = "Số tiền phải là số nguyên từ 1000 đến 50000000"
    if isinstance(value, bool):
        raise ValueError(error_message)
    if isinstance(value, int):
        amount = value
    elif isinstance(value, str):
        raw_value = value.strip()
        if not raw_value:
            raise ValueError(error_message)
        digits = raw_value.replace(".", "")
        if not digits.isdecimal():
            raise ValueError(error_message)
        amount = int(digits)
    else:
        raise ValueError(error_message)
    if amount < 1000 or amount > 50000000:
        raise ValueError(error_message)
    return amount


def format_amount(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def exact_pair(catalog, budget):
    lo = 0
    hi = len(catalog) - 1
    steps = 0

    while lo < hi:
        total = catalog[lo][0] + catalog[hi][0]
        steps += 1

        if total == budget:
            return (catalog[lo], catalog[hi]), steps
        if total < budget:
            lo += 1
        else:
            hi -= 1

    return None, steps


def closest_pair(catalog, budget):
    lo = 0
    hi = len(catalog) - 1
    best_pair = None
    best_total = None

    while lo < hi:
        total = catalog[lo][0] + catalog[hi][0]

        if total <= budget:
            if best_total is None or total > best_total:
                best_pair = (catalog[lo], catalog[hi])
                best_total = total
            if total == budget:
                return best_pair, 0
            lo += 1
        else:
            hi -= 1

    if best_pair is None:
        return None, None
    return best_pair, budget - best_total


def add_accessory(catalog, price, code, name):
    price = check_amount(price)
    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    if len(normalized_code) != 5 or normalized_code[:2] != "FS" or not normalized_code[2:].isdigit():
        raise ValueError("Mã phụ kiện phải có dạng FS và 3 chữ số")
    if any(item[1] == normalized_code for item in catalog):
        raise ValueError(f"Mã phụ kiện đã có: {normalized_code}")
    normalized_name = name.strip() if isinstance(name, str) else ""
    if not 1 <= len(normalized_name) <= 40:
        raise ValueError("Tên phụ kiện phải có từ 1 đến 40 ký tự")

    new_item = (price, normalized_code, normalized_name)
    lo = 0
    hi = len(catalog)
    key = (price, normalized_code)

    while lo < hi:
        mid = (lo + hi) // 2
        if (catalog[mid][0], catalog[mid][1]) < key:
            lo = mid + 1
        else:
            hi = mid

    catalog.insert(lo, new_item)
    return lo + 1
