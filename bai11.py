# Bài 11. Viết chương trình tính tổng của các số nguyên tố nhỏ hơn hoặc bằng N với N được nhập từ bàn phím.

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

def sum_primes(N):
    """tổng các  số nguyên tố nhỏ hơn hoặc bằng N."""
    total = 0
    for num in range(2, N + 1):
        if is_prime(num):
            total += num
    return total

# Nhập giá trị N từ bàn phím
N = int(input("Nhập giá trị N: "))

# tổng các  số nguyên tố nhỏ hơn hoặc bằng N
prime_sum = sum_primes(N)

# In ra kết quả
print(f" tổng các số  nguyên tố nhỏ hơn hoặc bằng {N} là: {prime_sum}")
