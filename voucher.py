import re
import timeit
from itertools import groupby

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    code = code_text.strip()
    if not re.fullmatch(r"[Ll][Zz][A-Za-z0-9]{6}", code):
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")
    try:
        value = int(value_text)
    except ValueError:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)") from None
    if value not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")
    voucher = [code.upper(), value]
    vouchers.append(voucher)
    return voucher


def total_value(vouchers):
    return sum(value for _, value in vouchers)


def find_duplicates_v1(vouchers):
    codes = [code for code, _ in vouchers]
    duplicates = []
    for position, code in enumerate(codes):
        if codes.index(code) != position:
            continue
        count = codes.count(code)
        if count > 1:
            duplicates.append((code, count))
    duplicates.sort()
    return duplicates


def find_duplicates_v2(vouchers):
    codes = sorted(code for code, _ in vouchers)
    duplicates = []
    for code, group in groupby(codes):
        count = sum(1 for _ in group)
        if count > 1:
            duplicates.append((code, count))
    return duplicates


def benchmark(sizes, number=1):
    rows = []
    for size in sizes:
        vouchers = make_big_vouchers(size)
        first_seconds = timeit.timeit(lambda: find_duplicates_v1(vouchers), number=number)
        second_seconds = timeit.timeit(lambda: find_duplicates_v2(vouchers), number=number)
        rows.append((size, first_seconds * 1000 / number, second_seconds * 1000 / number))
    return rows
