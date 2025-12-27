# bài 14 .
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

# Hàm kiểm tra số lập phương
def is_cube(n):
    cube_root = round(n ** (1/3))
    return cube_root ** 3 == n

# Hàm đảo ngược một số
def reverse_number(n):
    return int(str(n)[::-1])

# Duyệt qua các số nguyên tố có ba chữ số và kiểm tra điều kiện
def find_special_prime():
    for num in range(100, 1000):
        if is_prime(num):
            reversed_num = reverse_number(num)
            if is_cube(reversed_num):
                return num
    return None

# Tìm số nguyên tố thỏa mãn điều kiện
special_prime = find_special_prime()
print(f"Số nguyên tố có ba chữ số thoả mãn điều kiện là: {special_prime}")
