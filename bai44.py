# bài 44 
def nhap_mang():
    # Nhập mảng từ bàn phím, các phần tử cách nhau bởi khoảng trắng
    A = list(map(int, input("Nhập các phần tử của mảng A, cách nhau bởi khoảng trắng: ").split()))
    return A

def nghich_dao_mang(A):
    # Tạo mảng B là nghịch đảo của các phần tử trong mảng A
    B = [1/x  if x != 0 else 0 for x in A]  # Tránh chia cho 0
    return B

def in_mang(B):
    # In các phần tử của mảng B
    print("Mảng B với các phần tử nghịch đảo là:", B)

# Main program
A = nhap_mang()
B = nghich_dao_mang(A)
in_mang(B)
