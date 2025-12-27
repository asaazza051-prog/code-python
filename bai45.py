# Bài 45 
# phương pháp giải 
# Viết hàm kiểm tra số nguyên tố sử dụng thuật toán Miller-Rabin.
#Viết hàm sinh số nguyên tố.
#Tạo mảng số nguyên tố với số phần tử N.
#Tính và in khoảng cách nhỏ nhất giữa hai số bất kỳ trong mảng.
import random

# Hàm tính (a^b) % c
def power_mod(a, b, c):
    result = 1
    a = a % c
    while b > 0:
        if (b % 2) == 1:
            result = (result * a) % c
        b = b >> 1
        a = (a * a) % c
    return result

# Hàm kiểm tra Miller-Rabin
def miller_rabin(n, k):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    # Tìm d và r sao cho d * 2^r = n-1 với d lẻ
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    # Kiểm tra k lần
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = power_mod(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = power_mod(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

# Hàm sinh số nguyên tố
def generate_primes(N):
    primes = []
    candidate = 2
    while len(primes) < N:
        if miller_rabin(candidate, 5):
            primes.append(candidate)
        candidate += 1
    return primes

# Hàm tính khoảng cách nhỏ nhất giữa các số trong mảng
def min_distance(arr):
    arr.sort()
    min_dist = float('inf')
    for i in range(1, len(arr)):
        dist = arr[i] - arr[i - 1]
        if dist < min_dist:
            min_dist = dist
    return min_dist

# Hàm chính
def main():
    N = int(input("Nhập số phần tử của mảng: "))
    primes = generate_primes(N)
    print("Mảng số nguyên tố:", primes)
    min_dist = min_distance(primes)
    print("Khoảng cách nhỏ nhất giữa hai số nguyên tố trong mảng là:", min_dist)

if __name__ == "__main__":
    main()
