# Bài 7 tìm số EMIRP .
# kiểm tra số nguyên tố 
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def is_emirp(n):
    """Kiểm tra xem một số có phải là số emirp hay không."""
    if not is_prime(n):
        return False
    reversed_n = int(str(n)[::-1])
    return n != reversed_n and is_prime(reversed_n)

def find_emirp_numbers(N):
    """Tìm các số emirp nhỏ hơn N."""
    emirp_numbers = []
    for num in range(2, N):
        if is_emirp(num):
            emirp_numbers.append(num)
    return emirp_numbers

# Nhập giá trị N từ bàn phím
N = int(input("Nhập giá trị N: "))

# Tìm các số emirp nhỏ hơn N
emirp_numbers = find_emirp_numbers(N)

# In ra kết quả
if emirp_numbers:
    print("Các số emirp nhỏ hơn", N, "là:")
    print(emirp_numbers)
else:
    print("Không có số emirp nào nhỏ hơn", N)
