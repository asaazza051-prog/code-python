#Bài 23 :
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
# hàm tính tổng các số nguyên tố trong khoảng 
def sum_of_primes_in_range(A, B):
    total_sum = 0
    for num in range(A, B + 1):
        if is_prime(num):
            total_sum += num
    return total_sum

if __name__ == "__main__":
    A = int(input("Enter the lower bound A: "))
    B = int(input("Enter the upper bound B: "))
    
    prime_sum = sum_of_primes_in_range(A, B)
    
    if is_prime(prime_sum):
        print("YES")
    else:
        print("NO")
