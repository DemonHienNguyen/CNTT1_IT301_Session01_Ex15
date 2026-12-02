"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""
import time 
import sys

def nomarlize_customer(buyer:str) -> str:
    return buyer.lower()

def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Duyệt từng đơn, đếm số đơn của khách đó, thêm vào kết quả nếu đủ điều kiện.
    # Độ phức tạp: O(n), bộ nhớ phụ O(1).
    result = []
    for b in buyers:
        if buyers.count(b) >= min_orders and b not in result:
            result.append(b)
    return sorted(result)


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    normalize = sorted(nomarlize_customer(b.strip()) for b in buyers)
    result = []
    b = 0
    while b < (len(buyers)):
        customer = normalize[b]
        j = b + 1
        while j < len(buyers) and normalize[j] == customer:
            j += 1
        if j - b >= min_orders:
            result.append(customer)
        b = j
    return result
    # raise NotImplementedError


if __name__ == "__main__":
    # Đoạn chạy thử: đổi dãy mã khách và ngưỡng dưới đây để thử các bộ dữ liệu của bạn
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2
    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:", loyal_customers(buyers, min_orders))
    test_cases = [
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 2),
        (["KH01", "KH02", "KH01", "KH02"], 2),
        (["KH03", "KH01", "KH03", "KH01"], 1),
        ([], 2),
        (["KH02", "KH01"], 1),
        (["KH01", "KH02"], 0),
    ]
    for i, (b_list, m_ord) in enumerate(test_cases, 1):
        print(f"Bộ {i}: AI sửa = {loyal_customers(b_list, m_ord)} | Fast = {loyal_customers_fast(b_list, m_ord)}")

    # 2. Đo thời gian thực tế với 50.000 đơn của 50.000 khách khác nhau
    big_buyers = [f"KH{i:05d}" for i in range(50000)]
    print(f"\nPhiên bản Python: {sys.version.split()}")

    t0 = time.perf_counter()
    loyal_customers(big_buyers, 2)
    t1 = time.perf_counter()
    print(f"Thời gian mã AI (50.000 đơn): {t1 - t0:.4f} giây")

    t2 = time.perf_counter()
    loyal_customers_fast(big_buyers, 2)
    t3 = time.perf_counter()
    print(f"Thời gian giải pháp 2 (50.000 đơn): {t3 - t2:.4f} giây")