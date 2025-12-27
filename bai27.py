import math

# Hàm sàng Eratosthenes để tìm tất cả các số nguyên tố nhỏ hơn n
def sieve(n):
    is_prime = [True] * (n + 1)
    p = 2
    while p * p <= n:
        if is_prime[p]:
            for i in range(p * p, n + 1, p):
                is_prime[i] = False
        p += 1
    prime_numbers = [p for p in range(2, n + 1) if is_prime[p]]
    return prime_numbers

# Hàm tính UCLN của hai số a và b
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Tìm các số nguyên tố nhỏ hơn 1000
prime_numbers = sieve(1000)

# Tạo danh sách để chứa các cặp số thỏa mãn điều kiện
result = []

# Duyệt qua tất cả các cặp số (a, b)
for a in range(1, 1000):
    for b in range(a + 1, 1000):  # Bắt đầu từ a+1 để tránh lặp lại và đảm bảo a < b
        if gcd(a, b) in prime_numbers:
            result.append((a, b))

# In các cặp số thỏa mãn điều kiện
for pair in result:
    print(pair)
