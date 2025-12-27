# Bài 32 :
import random
import sympy

# Bước 1: Tìm số nguyên tố p, q trong khoảng 101 < p, q < 499
def tim_so_nguyen_to_trong_khoang(bat_dau, ket_thuc):
    cac_so_nguyen_to = list(sympy.primerange(bat_dau, ket_thuc))
    return random.choice(cac_so_nguyen_to)

p = tim_so_nguyen_to_trong_khoang(101, 499)
q = tim_so_nguyen_to_trong_khoang(101, 499)
while q == p:
    q = tim_so_nguyen_to_trong_khoang(101, 499)

# Bước 2: Tính n và φ(n)
n = p * q
phi_n = (p - 1) * (q - 1)

# Bước 3: Chọn e và tính d
def tim_e_cung_nhau_voi_phi(phi_n):
    e = random.randrange(2, phi_n)
    while sympy.gcd(e, phi_n) != 1:
        e = random.randrange(2, phi_n)
    return e

e = tim_e_cung_nhau_voi_phi(phi_n)
d = sympy.mod_inverse(e, phi_n)

# Bước 4: Tính c (bản mã) với m = SBD + 123
SBD = 123456  # Ví dụ mã số sinh viên
m = SBD + 123
c = pow(m, e, n)

# Bước 5: Giải mã thông điệp, tính m = c^d mod n
m_giai_ma = pow(c, d, n)

# In kết quả
print(f"Số nguyên tố p: {p}")
print(f"Số nguyên tố q: {q}")
print(f"n = p * q: {n}")
print(f"φ(n) = (p-1)(q-1): {phi_n}")
print(f"e: {e}")
print(f"d: {d}")
print(f"Thông điệp m: {m}")
print(f"Bản mã c: {c}")
print(f"Thông điệp giải mã m: {m_giai_ma}")
