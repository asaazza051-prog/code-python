# Bài 36 :Câu 36. Lập trình tìm kiếm xâu S1 trong xâu S2 theo thuật toán Boyer-Moore, in giá trị của bảng. 
#Trong trường hợp nào thì thuật toán Boyer-Moore được xem là cải tiến hơn thuật toán tìm kiếm vét cạn.
def bang_ky_tu_xau(mau):
    """ Tạo bảng ký tự xấu """
    bang_ky_tu = [-1] * 256  # Giả sử bộ ký tự ASCII
    
    for i in range(len(mau)):
        bang_ky_tu[ord(mau[i])] = i
    
    return bang_ky_tu

def tim_kiem_boyer_moore(van_ban, mau):
    """ Thuật toán tìm kiếm Boyer-Moore """
    m = len(mau)
    n = len(van_ban)
    
    bang_ky_tu = bang_ky_tu_xau(mau)
    
    dich_chuyen = 0
    vi_tri_ket_qua = []
    
    while dich_chuyen <= n - m:
        j = m - 1
        
        while j >= 0 và mau[j] == van_ban[dich_chuyen + j]:
            j -= 1
        
        if j < 0:
            vi_tri_ket_qua.append(dich_chuyen)
            dich_chuyen += (m - bang_ky_tu[ord(van_ban[dich_chuyen + m])] if dich_chuyen + m < n else 1)
        else:
            dich_chuyen += max(1, j - bang_ky_tu[ord(van_ban[dich_chuyen + j])])
    
    return vi_tri_ket_qua, bang_ky_tu

# Chuỗi mẫu và chuỗi văn bản
S1 = "EXAMPLE"
S2 = "HERE IS A SIMPLE EXAMPLE"

# Thực hiện tìm kiếm Boyer-Moore
ket_qua, bang_ky_tu = tim_kiem_boyer_moore(S2, S1)

# Xuất kết quả
print("Tìm thấy chuỗi mẫu tại các chỉ số:", ket_qua)
print("Bảng ký tự xấu:")
for i in range(256):
    if bang_ky_tu[i] != -1:
        print(chr(i), ":", bang_ky_tu[i])
