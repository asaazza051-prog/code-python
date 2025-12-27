# câu 15 :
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

# Hàm tìm các cặp số nguyên tố sinh đôi nhỏ hơn hoặc bằng N
def find_twin_primes(N):
    twin_primes = []
    for num in range(2, N - 1):
        if is_prime(num) and is_prime(num + 2):
            twin_primes.append((num, num + 2))
    return twin_primes

# Nhập giá trị N từ bàn phím
N = int(input("Nhập giá trị N: "))

# Tìm các cặp số nguyên tố sinh đôi
twin_primes = find_twin_primes(N)

# In kết quả
if twin_primes:
    print(f"Các cặp số nguyên tố sinh đôi nhỏ hơn hoặc bằng {N} là:")
    for twin in twin_primes:
        print(twin)
else:
    print(f"Không có cặp số nguyên tố sinh đôi nào nhỏ hơn hoặc bằng {N}.")
