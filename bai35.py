# Bài 35 : 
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

def kiem_tra_nguyen_to_miller_rabin(n, k):
    """Thuật toán kiểm tra số nguyên tố Miller-Rabin"""
    #Tham số k là số lần kiểm tra (càng lớn, độ chính xác càng cao
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    
    d = n - 1
    while d % 2 == 0:
        d //= 2
    
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = luy_thua_co_so_mod(a, d, n)
        if x == 1 or x == n - 1:
            continue
        while d != n - 1:
            x = (x * x) % n
            d *= 2
            if x == 1:
                return False
            if x == n - 1:
                break
        else:
            return False
    return True

def main():
    N = int(input("Nhập vào số nguyên dương N: "))
    k = 5  # Số lần kiểm tra (càng lớn càng chính xác)
    
    if kiem_tra_nguyen_to_miller_rabin(N, k):
        print(f"{N} có thể là số nguyên tố với xác suất rất cao.")
    else:
        print(f"{N} không phải là số nguyên tố.")
        
if __name__ == "__main__":
    main()
#Thuật toán Miller-Rabin là một phương pháp hiệu quả để kiểm tra tính nguyên tố của một số lớn.4
