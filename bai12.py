#BÀI 12: Viết chương trình tìm bốn số nguyên tố liên tiếp, 
#sao cho tổng của chúng là số nguyên tố nhỏ hơn hoặc bằng N (với N được nhập vào từ bàn phím)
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

def find_consecutive_primes_sum(N):
    """Tìm bốn số nguyên tố liên tiếp có tổng là số nguyên tố nhỏ hơn hoặc bằng N."""
    primes = []
    num = 2
    while num <= N:
        if is_prime(num):
            primes.append(num)
        num += 1

    # Tìm bốn số nguyên tố liên tiếp có tổng là số nguyên tố và nhỏ hơn hoặc bằng N
    for i in range(len(primes) - 3):
        sum_primes = primes[i] + primes[i + 1] + primes[i + 2] + primes[i + 3]
        if sum_primes <= N and is_prime(sum_primes):
            return primes[i], primes[i + 1], primes[i + 2], primes[i + 3], sum_primes
    
    return None

# Nhập giá trị N từ bàn phím
N = int(input("Nhập giá trị N: "))

# Tìm bốn số nguyên tố liên tiếp có tổng là số nguyên tố nhỏ hơn hoặc bằng N
result = find_consecutive_primes_sum(N)

# In ra kết quả
if result:
    print(f"Bốn số nguyên tố liên tiếp là: {result[:-1]}")
    print(f"Tổng của chúng là: {result[-1]}")
else:
    print(f"Không tìm thấy bốn số nguyên tố liên tiếp có tổng là số nguyên tố nhỏ hơn hoặc bằng {N}")
