# Bài 31 : 
import sympy
#Tính phần thập phân của mã số sinh viên.
def phan_so(mssv):
    # Tính phần thập phân của mã số sinh viên
    phan_nguyen = int(mssv)
    phan_thap_phan = mssv - phan_nguyen
    return phan_thap_phan
#Tìm số nguyên tố lớn nhất nhỏ hơn hoặc bằng phần thập phân
def so_nguyen_to_gan_nhat(phan_so):
    # Tìm số nguyên tố lớn nhất nhỏ hơn hoặc bằng phần thập phân
    if phan_so == 0:
        return None  # Không có số nguyên tố nào nhỏ hơn hoặc bằng 0
    so = int(phan_so * 1000000)  # Chuyển phần thập phân thành số nguyên lớn hơn
    while so > 2:
        if sympy.isprime(so):
            return so
        so -= 1
    return None  # Không tìm thấy số nguyên tố
# tính mod 
def tinh_mod(mssv, n=123456):
    phan_so_mssv = phan_so(mssv)
    k = so_nguyen_to_gan_nhat(phan_so_mssv)
    if k is None:
        return None  # Không tìm thấy số nguyên tố hợp lệ
    return pow(int(mssv), k, n)

# Ví dụ sử dụng:
mssv = 123.456
ket_qua = tinh_mod(mssv)
print(f"Kết quả của a^k mod n là: {ket_qua}")
