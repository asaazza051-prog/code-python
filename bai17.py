# Bài 17 :
import math

# Hàm kiểm tra số nguyên tố
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    max_divisor = math.isqrt(n)
    for d in range(3, max_divisor + 1, 2):
        if n % d == 0:
            return False
    return True

# Hàm tìm số nguyên dương x nhỏ nhất sao cho biểu thức là số nguyên tố
def find_min_x(A, B, C):
    x = 1
    while True:
        expression_value = A * x**2 + B * x + C
        if is_prime(expression_value):
            return x
        x += 1

# Nhập giá trị A, B, C từ bàn phím
A = int(input("Nhập giá trị A: "))
B = int(input("Nhập giá trị B: "))
C = int(input("Nhập giá trị C: "))

# Tìm số nguyên dương x nhỏ nhất thoả mãn điều kiện
min_x = find_min_x(A, B, C)

# In kết quả
print(f"Số nguyên dương x nhỏ nhất sao cho giá trị của biểu thức là số nguyên tố: {min_x}")
