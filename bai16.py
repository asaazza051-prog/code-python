#Bài 16 :
import random
import math 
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

# Hàm tạo mảng ngẫu nhiên kích thước N :
def generate_random_array(N, lower_bound = 1, upper_bound = 100):
	return [random.randint(lower_bound,upper_bound) for _ in range(N)]
# HÀM TÌM CÁC SỐ NGUYÊN TỐ TRONG MẢNG :
def find_primes_in_array(array):
	return [num for num in array if is_prime(num)]

# nhập giá trị N từ bàn phím 
N = int(input("nhập giá trị N:"))	
# sinh mảng ngẫu nhiên 
random_array = generate_random_array(N)

# Tìm các số nguyên tố trong mảng 
primes_in_array = find_primes_in_array(random_array)
# In kết quả
print(f"Mảng ngẫu nhiên: {random_array}")
print(f"Các số nguyên tố trong mảng: {primes_in_array}")