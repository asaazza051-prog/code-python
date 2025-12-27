# Bài 26 :
import math
# hàm kiếm tra số nguyên tố 
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True
#Duyệt qua các số từ 2 đến căn num


def is_strong_number(num):
    for i in range(2, int(math.sqrt(num)) + 1):
        if is_prime(i):
            if num % (i * i) == 0:
                return True
    return False
# duyệt ngược từ N-1 về 1 
def find_strong_number_less_than(N):
    for num in range(N-1, 1, -1):
        if is_strong_number(num):
            return num
    return None

# Ví dụ sử dụng
N = 100
result = find_strong_number_less_than(N)

if result:
    print(f"Số mạnh mẽ lớn nhất nhỏ hơn {N} là: {result}")
else:
    print(f"Không có số mạnh mẽ nào nhỏ hơn {N}")
