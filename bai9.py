# Bài số 9 
# Đếm số nguyên tố nhỏ hơn hoặc bằng N 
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

def count_primes(N):
    """Đếm số số nguyên tố nhỏ hơn hoặc bằng N."""
    prime_count = 0
    for num in range(2, N + 1):
        if is_prime(num):
            prime_count += 1
    return prime_count

# Nhập giá trị N từ bàn phím
N = int(input("Nhập giá trị N: "))

# Đếm số số nguyên tố nhỏ hơn hoặc bằng N
prime_count = count_primes(N)

# In ra kết quả
print(f"Số lượng số nguyên tố nhỏ hơn hoặc bằng {N} là: {prime_count}")
