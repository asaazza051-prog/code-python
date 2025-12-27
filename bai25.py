# Bài 25 :
#Phương Pháp Giải Quyết
#Kiểm tra Số Nguyên Tố: Xây dựng một hàm để kiểm tra xem một số có phải là số nguyên tố hay không.
#Tạo Danh Sách Số Nguyên Tố: Tạo một danh sách chứa tất cả các số nguyên tố nhỏ hơn hoặc bằng 
#N.
#Sử Dụng Kỹ Thuật Backtracking: Dùng kỹ thuật quay lui (backtracking) để tìm cách phân tích
#N thành tổng của M số nguyên tố.
import itertools

def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def find_prime_sum(N, M):
    # Tạo danh sách các số nguyên tố nhỏ hơn hoặc bằng N
    primes = [i for i in range(2, N) if is_prime(i)]
    
    # Sử dụng combinations để tìm các tổ hợp các số nguyên tố có độ dài M
    for combo in itertools.combinations(primes, M):
        if sum(combo) == N:
            return list(combo)
    
    return None

# Ví dụ sử dụng
N = 10
M = 3
result = find_prime_sum(N, M)

if result:
    print("Thỏa mãn: ", result)
else:
    print("Không thể phân tích số N thành tổng của M số nguyên tố.")

