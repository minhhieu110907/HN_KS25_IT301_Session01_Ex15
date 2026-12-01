
def loyal_customers(buyers, min_orders):
    """Đếm bằng count(), chuẩn hóa và sắp xếp kết quả."""

    normalized = [b.strip().upper() for b in buyers]
    result = []

    for b in normalized:
        if b not in result and normalized.count(b) >= min_orders:
            result.append(b)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp sắp xếp và đếm nhóm mã giống nhau."""
    # Tạo bản sao đã chuẩn hóa, không sửa list đầu vào
    normalized = sorted(b.strip().upper() for b in buyers)

    result = []
    i = 0

    while i < len(normalized):
        j = i + 1

        # Đếm các mã giống nhau liên tiếp
        while j < len(normalized) and normalized[j] == normalized[i]:
            j += 1
        if j - i >= min_orders:
            result.append(normalized[i])
        i = j

    return result


if __name__ == "__main__":
    # Sáu bộ dữ liệu kiểm tra
    tests = [
        (["KH01", "KH01"], 2),
        (["KH01", "kh01 "], 2),
        (["KH09", "KH02", "KH09", "KH02"], 1),
        ([" kh03", "KH03 ", "kh03"], 3),
        (["KH01", "KH02"], 2),
        ([], 2),
    ]

    for index, (buyers, min_orders) in enumerate(tests, 1):
        print(f"Bộ {index}:")
        print("AI đã sửa:", loyal_customers(buyers, min_orders))
        print("Giải pháp nhanh:", loyal_customers_fast(buyers, min_orders))

    buyers = ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"]
    print("\nDanh sách đơn:", buyers)
    print("Khách có từ 2 đơn:", loyal_customers_fast(buyers, 2))
