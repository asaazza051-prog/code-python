# Bài 24 :
import math
# hàm kiếm tra số nguyên tố 

def is_prime(n):
    if n <= 1:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
#Hàm này tạo ra một danh sách các bình phương của các số nguyên từ 1
def generate_squares(limit):
    squares = []
    for i in range(1, int(math.sqrt(limit)) + 1):
        squares.append(i * i)
    return squares
# hàm đêm số lượng số nguyên tố trong khoảng a , b 
def count_valid_primes(a, b):
    S1 = generate_squares(b)
    S2 = generate_squares(b)
    primes = [i for i in range(a, b+1) if is_prime(i)]
    
    valid_primes_count = 0
    
    for prime in primes:
        found = False
        for x in S1:
            if x >= prime:
                break
            for y in S2:
                if y >= prime:
                    break
                if x + y == prime:
                    found = True
                    break
            if found:
                break
        if found:
            valid_primes_count += 1
    
    return valid_primes_count

# Example usage
a = 10
b = 15
print(count_valid_primes(a, b))
