# Bài 41 : 
def la_so_nguyen_to(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def binh_phuong_va_nhan(a, k, n):
    ket_qua = 1
    a = a % n
    while k > 0:
        if k % 2 == 1:  # Nếu k lẻ, nhân với a và giảm k đi 1
            ket_qua = (ket_qua * a) % n
        k = k // 2  # Chia k cho 2
        a = (a * a) % n  # Tăng lũy thừa của a
    return ket_qua

# Nhập a, k, n từ bàn phím
a = int(input("Nhập a (0 < a < 1000): "))
k = int(input("Nhập k (0 < k < 1000): "))
n = int(input("Nhập n (0 < n < 1000): "))

if 0 < a < 1000 and 0 < k < 1000 and 0 < n < 1000:
    ket_qua = binh_phuong_va_nhan(a, k, n)
    if la_so_nguyen_to(ket_qua):
        print(f"{a}^{k} mod {n} = {ket_qua} là số nguyên tố.")
    else:
        print(f"{a}^{k} mod {n} = {ket_qua} không phải là số nguyên tố.")
else:
    print("Các giá trị nhập vào ngoài phạm vi cho phép.")
    