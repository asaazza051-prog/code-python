# bài 28 : 
def is_prime(n):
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

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def is_carmichael(n):
    if is_prime(n):
        return False
    for b in range(2, n):
        if gcd(b, n) == 1:
            if pow(b, n-1, n) != 1:
                return False
    return True

def find_carmichael_numbers(N):
    carmichael_numbers = []
    for n in range(2, N):
        if is_carmichael(n):
            carmichael_numbers.append(n)
    return carmichael_numbers

# Nhập giá trị N từ bàn phím
N = int(input("Nhập giá trị N: "))
carmichael_numbers = find_carmichael_numbers(N)
print("Các số Carmichael nhỏ hơn", N, "là:", carmichael_numbers)
