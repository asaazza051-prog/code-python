# bài 29 
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
#sử dụng phương pháp bình phương lũy thừa
def power_mod(base, exponent, modulus):
    result = 1
    base = base % modulus
    while exponent > 0:
        if (exponent % 2) == 1:
            result = (result * base) % modulus
        exponent = exponent >> 1
        base = (base * base) % modulus
    return result
#Hàm này kiểm tra xem số 
𝑛
n có phải là số Carmichael hay không:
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
# hàm đếm 
def count_carmichael_numbers(N):
    count = 0
    for i in range(2, N):
        if is_carmichael(i):
            count += 1
    return count

if __name__ == "__main__":
    N = int(input("Nhập số N: "))
    count = count_carmichael_numbers(N)
    print(f"Số các số Carmichael nhỏ hơn {N} là: {count}")
