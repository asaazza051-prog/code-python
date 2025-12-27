#Bài 19 : 
def is_prime(n):
    """Hàm kiểm tra một số có phải là số nguyên tố hay không."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def find_prime_values_in_range(A, B, C, m):
    """Hàm tìm các giá trị x trong khoảng [m, 1] sao cho Ax^2 + Bx + C là số nguyên tố."""
    prime_values = []
    for x in range(m, 2):  # Duyệt từ m đến 1 (bao gồm 1)
        value = A * x**2 + B * x + C
        if is_prime(value):
            prime_values.append(x)
    return prime_values

# Nhập các giá trị từ bàn phím
A = int(input("Nhập giá trị A: "))
B = int(input("Nhập giá trị B: "))
C = int(input("Nhập giá trị C: "))
m = int(input("Nhập giá trị m (phải nhỏ hơn 1): "))

# Kiểm tra điều kiện m < 1
if m >= 1:
    print("Giá trị m phải nhỏ hơn 1.")
else:
    # Tìm các giá trị x thỏa mãn điều kiện
    result = find_prime_values_in_range(A, B, C, m)

    # In ra kết quả
    print("Các giá trị x thỏa mãn điều kiện là:", result)
