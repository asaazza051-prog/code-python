# Bài 39 :
#Cho mảng A nhập từ bàn phím gồm các số nguyên dương. Hãy viết chương trình tìm 
#các cặp số (i,j) trong mảng A sao cho ước chung lớn nhất của chúng là một số nguyên tố.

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

def find_prime_gcd_pairs(A):
    pairs = []
    n = len(A)
    for i in range(n):
        for j in range(i + 1, n):
            if is_prime(gcd(A[i], A[j])):
                pairs.append((A[i], A[j]))
    return pairs

# Nhập mảng A từ bàn phím
A = list(map(int, input("Nhập mảng A gồm các số nguyên dương, cách nhau bởi khoảng trắng: ").split()))

# Tìm các cặp (i, j) thỏa mãn điều kiện
pairs = find_prime_gcd_pairs(A)

# In ra các cặp số thỏa mãn điều kiện
if pairs:
    print("Các cặp số (i, j) có ước chung lớn nhất là số nguyên tố:")
    for pair in pairs:
        print(pair)
else:
    print("Không có cặp số nào thỏa mãn điều kiện.")
