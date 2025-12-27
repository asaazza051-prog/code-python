# Bài 13 .
def is_prime(n):
    """Kiểm tra xem một số có phải là số nguyên tố hay không."""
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

def find_prime_pair(N):
    """Tìm hai số nguyên tố nhỏ hơn hoặc bằng N sao cho tổng và hiệu của chúng đều là số nguyên tố."""
    primes = [i for i in range(2, N + 1) if is_prime(i)]
    
    for i in range(len(primes)):
        for j in range(i + 1, len(primes)):
            p1, p2 = primes[i], primes[j]
            sum_p = p1 + p2
            diff_p = abs(p1 - p2)
            if is_prime(sum_p) and is_prime(diff_p):
                return p1, p2
    return None

# Nhập giá trị N từ bàn phím
N = int(input("Nhập giá trị N: "))

# Tìm hai số nguyên tố có tổng và hiệu đều là số nguyên tố
result = find_prime_pair(N)

# In ra kết quả
if result:
    print(f"Hai số nguyên tố là: {result[0]} và {result[1]}")
    print(f"Tổng của chúng là: {result[0] + result[1]}, là số nguyên tố")
    print(f"Hiệu của chúng là: {abs(result[0] - result[1])}, là số nguyên tố")
else:
    print(f"Không tìm thấy hai số nguyên tố nào nhỏ hơn hoặc bằng {N} sao cho tổng và hiệu của chúng đều là số nguyên tố")
