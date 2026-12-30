import subprocess
import sys
import time

from ghep_phu_kien import (
    add_accessory,
    check_amount,
    closest_pair,
    exact_pair,
    make_catalog,
)


def check_group(name, checks):
    try:
        for check in checks:
            check()
        print(f"{name}: ĐẠT")
        return True
    except Exception as error:
        print(f"{name}: KHÔNG ĐẠT - {error}")
        return False


def test_catalog_and_exact_pair():
    catalog = make_catalog()
    assert len(catalog) == 8
    assert [(item[0], item[1]) for item in catalog] == sorted(
        (item[0], item[1]) for item in catalog
    )

    pair, steps = exact_pair(catalog, 800000)
    assert pair == (catalog[1], catalog[6])
    assert steps == 3

    pair, steps = exact_pair(catalog, 500000)
    assert pair == (catalog[2], catalog[3])
    assert steps == 7

    pair, steps = exact_pair(catalog, 180000)
    assert pair is None
    assert steps <= len(catalog) - 1

    assert exact_pair([], 100000) == (None, 0)
    assert exact_pair([(90000, "FS204", "Dán màn hình")], 180000) == (None, 0)


def test_closest_pair():
    catalog = make_catalog()
    pair, remainder = closest_pair(catalog, 1000000)
    assert pair == (catalog[0], catalog[7])
    assert remainder == 20000

    pair, remainder = closest_pair(catalog, 180000)
    assert pair is None
    assert remainder is None

    assert closest_pair([], 100000) == (None, None)
    assert closest_pair([(90000, "FS204", "Dán màn hình")], 180000) == (None, None)


def test_add_accessory_and_validation():
    catalog = make_catalog()
    position = add_accessory(catalog, 250000, "fs208", "Miếng dán camera")
    assert position == 4
    assert catalog[position - 1] == (250000, "FS208", "Miếng dán camera")

    for bad_price in ("abc", 999, 50000001):
        try:
            check_amount(bad_price)
            raise AssertionError("Giá không hợp lệ nhưng không báo lỗi")
        except ValueError as error:
            assert str(error) == "Số tiền phải là số nguyên từ 1000 đến 50000000"

    for code in ("FS20", "FX208", "FS20A"):
        try:
            add_accessory(catalog, 300000, code, "Phụ kiện")
            raise AssertionError("Mã không hợp lệ nhưng không báo lỗi")
        except ValueError as error:
            assert str(error) == "Mã phụ kiện phải có dạng FS và 3 chữ số"

    try:
        add_accessory(catalog, 300000, "FS208", "Mã trùng")
        raise AssertionError("Mã trùng nhưng không báo lỗi")
    except ValueError as error:
        assert str(error) == "Mã phụ kiện đã có: FS208"

    try:
        add_accessory(catalog, 300000, "FS210", "")
        raise AssertionError("Tên rỗng nhưng không báo lỗi")
    except ValueError as error:
        assert str(error) == "Tên phụ kiện phải có từ 1 đến 40 ký tự"


def test_large_catalog_and_cli():
    size = 300000
    catalog = [(1000 + index * 10, f"FS{index:03d}"[-5:], f"Phụ kiện {index}") for index in range(size)]
    start = time.perf_counter()
    pair, steps = exact_pair(catalog, catalog[0][0] + catalog[-1][0] + 1)
    elapsed = time.perf_counter() - start
    assert steps <= size - 1
    assert elapsed < 2.0

    commands = "1\n2\n800000\n2\n500000\n3\n1000000\n4\n250000\nFS208\nMiếng dán camera\n4\nabc\nFS210\nPhụ kiện lỗi\n2\n180000\n5\n"
    result = subprocess.run(
        [sys.executable, "main.py"],
        input=commands,
        text=True,
        capture_output=True,
        timeout=10,
        check=True,
    )
    output = result.stdout
    assert "Có 8 phụ kiện" in output
    assert "800.000đ: FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ), 3 bước" in output
    assert "500.000đ: FS207 Cáp sạc nhanh (250.000đ) + FS209 Giá đỡ điện thoại (250.000đ), 7 bước" in output
    assert "1.000.000đ: FS204 Dán màn hình (90.000đ) + FS205 Tai nghe không dây (890.000đ), còn dư 20.000đ" in output
    assert "Đã thêm FS208 ở vị trí 4" in output
    assert "Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000" in output
    assert "180.000đ: không có hai món nào vừa đúng" in output
    assert "Danh mục có 9 phụ kiện. Tạm biệt!" in output


def main():
    groups = [
        ("Mục 1 - Danh mục và ghép đúng", [test_catalog_and_exact_pair]),
        ("Mục 2 - Ghép sát ngân sách", [test_closest_pair]),
        ("Mục 3 - Thêm và kiểm tra dữ liệu", [test_add_accessory_and_validation]),
        ("Mục 4 - Hiệu năng và chương trình CLI", [test_large_catalog_and_cli]),
    ]
    results = [check_group(name, checks) for name, checks in groups]
    print(f"Kết quả: {sum(results)}/4 mục đạt")
    if not all(results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
