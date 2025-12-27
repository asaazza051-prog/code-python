#Bai 38 : Tìm nghịch đảo của một số a trong trường  với a và p được nhập từ bàn phím.
# cách giải là Sử dụng thuật toán Euclid mở rộng

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def mod_inverse(a, p):
    gcd, x, y = extended_gcd(a, p)
    if gcd != 1:
        raise ValueError(f"Số {a} không có nghịch đảo modulo {p}")
    else:
        return x % p

# Nhập giá trị a và p từ bàn phím
a = int(input("Nhập số a: "))
p = int(input("Nhập số nguyên tố p: "))

# Tìm nghịch đảo của a modulo p
try:
    inverse = mod_inverse(a, p)
    print(f"Nghịch đảo của {a} trong trường F_{p} là: {inverse}")
except ValueError as e:
    print(e)
