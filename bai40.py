# Bài 40 :
import math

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
#Hàm tìm và trả về danh sách các cặp số trong mảng A có ước chung lớn nhất là số nguyên tố.
def count_prime_gcd_pairs(A):
    count = 0
    n = len(A)
    for i in range(n):
        for j in range(i + 1, n):
            if is_prime(gcd(A[i], A[j])):
                count += 1
    return count

# Nhập mảng A từ bàn phím
A = list(map(int, input("Nhập mảng A gồm các số nguyên dương, cách nhau bởi khoảng trắng: ").split()))

# Đếm các cặp (i, j) thỏa mãn điều kiện
result = count_prime_gcd_pairs(A)
print(f"Số lượng các cặp số (i, j) có ước chung lớn nhất là số nguyên tố: {result}")
