# Bài 34 : 
import random

def luy_thua_co_so_mod(a, d, n):
    """Tính (a^d) % n sử dụng lũy thừa cơ số mod"""
    ket_qua = 1
    a = a % n
    while d > 0:
        if (d % 2) == 1:
            ket_qua = (ket_qua * a) % n
        d = d >> 1
        a = (a * a) % n
    return ket_qua

def kiem_tra_nguyen_to_fermat(n, k):
    """Thuật toán kiểm tra số nguyên tố Fermat"""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    for _ in range(k):
        a = random.randint(2, n - 2)
        if luy_thua_co_so_mod(a, n - 1, n) != 1:
            return False
    return True

def main():
    N = int(input("Nhập vào số nguyên dương N: "))
    k = 5  # Số lần kiểm tra (càng lớn càng chính xác)

    if kiem_tra_nguyen_to_fermat(N, k):
        print(f"{N} có thể là số nguyên tố với xác suất rất cao.")
    else:
        print(f"{N} không phải là số nguyên tố.")

if __name__ == "__main__":
    main()
