# bài 22 : 
def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
#Hàm này trả về N nếu N là số nguyên tố, và 0 nếu N là hợp số.
def F(N):
    if is_prime(N):
        return N
    else:
        return 0
#tính tổng của các 

def sum_Fi_Fj(L, R):
    total_sum = 0
    for i in range(L, R + 1):
        for j in range(i + 1, R + 1):
            total_sum += F(i) * F(j)
    return total_sum

# Main function to read input and output result
if __name__ == "__main__":
    L = int(input("Enter the lower bound L: "))
    R = int(input("Enter the upper bound R: "))
    
    result = sum_Fi_Fj(L, R)
    print(f"The sum of F(i) * F(j) for all pairs (i, j) with j > i in the range [{L}, {R}] is: {result}")
