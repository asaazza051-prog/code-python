# Bài 30 
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def power_mod(base, exponent, modulus):
    result = 1
    base = base % modulus
    while exponent > 0:
        if (exponent % 2) == 1:
            result = (result * base) % modulus
        exponent = exponent >> 1
        base = (base * base) % modulus
    return result

def is_carmichael(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return False
    
    for b in range(2, n):
        if gcd(b, n) == 1:
            if power_mod(b, n-1, n) != 1:
                return False
    return True

def sum_carmichael_numbers(N):
    total_sum = 0
    for i in range(2, N):
        if is_carmichael(i):
            total_sum += i
    return total_sum

if __name__ == "__main__":
    N = int(input("Nhập số N: "))
    total_sum = sum_carmichael_numbers(N)
    print(f"Tổng của các số Carmichael nhỏ hơn {N} là: {total_sum}")
