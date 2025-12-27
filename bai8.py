#   Bài 8 : tìm số T_Prime 


import math

# kiểm tra xem số nhập vào có phải số nguyên tố hay không 
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def find_t_primes(N):
    """Tìm các số T-prime nhỏ hơn hoặc bằng N."""
    t_primes = []
    for i in range(2, int(math.sqrt(N)) + 1):
        if is_prime(i):
            t_prime = i * i
            if t_prime <= N:
                t_primes.append(t_prime)
    return t_primes

# Nhập giá trị N từ bàn phím
N = int(input("Nhập giá trị N: "))

# Tìm các số T-prime nhỏ hơn hoặc bằng N
t_primes = find_t_primes(N)

# In ra kết quả
if t_primes:
    print("Các số T-prime nhỏ hơn hoặc bằng", N, "là:")
    print(t_primes)
else:
    print("Không có số T-prime nào nhỏ hơn hoặc bằng", N)
