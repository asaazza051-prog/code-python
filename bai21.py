# Bài 21 :
# hàm kiểm tra số nguyên tố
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
# hàm đếm số nguyên tố nhỏ hơn x
def count_primes_less_than(x):
    count = 0
    for i in range(1, x):
        if is_prime(i):
            count += 1
    return count
# kiểm tra SIÊU nguyên tố 
def is_super_prime(x):
    prime_count = count_primes_less_than(x)
    return is_prime(prime_count)
# đếm siêu nguyên tố trong khoảng 
def count_super_primes_in_range(A, B):
    super_prime_count = 0
    for num in range(A, B + 1):
        if is_super_prime(num):
            super_prime_count += 1
    return super_prime_count

# Main function to read input and output result
if __name__ == "__main__":
    A = int(input("Enter the lower bound A: "))
    B = int(input("Enter the upper bound B: "))
    
    result = count_super_primes_in_range(A, B)
    print(f"The number of super prime numbers in the range [{A}, {B}] is: {result}")
