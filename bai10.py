# Bài 10 : viết chương trình đếm số ước và số ước nguyên tố  
# kiểm tra số nguyên tố 
def is_prime(n ):
	if n <= 1:
		return False 
	if n == 2 :
		return True
	if 	n % 2 == 0:
		return False
	for i in range(3, int(n**0.5) + 1, 2):
		if n % i == 0:
			return False
	return True
# hàm đếm số ước của N :
def count_divisors(N):
	count =  0 
	for i in range(1, N + 1):
		if N % i == 0:
			count += 1 
	return count
	
# hàm đếm sô ước nguyên tố của N : 
def count_prime_divisors(N):
	count =  0 
	for i in range(1, N + 1):
		if N % i == 0  and is_prime(i):
			count += 1 
	return count

# nhập giá trị từ bàn phím 
N =  int(input(" mời nhập giá trị của N :"))
	
# đếm số ước và số ước nguyên tố của N 
total_divisors = count_divisors(N)
prime_divisors = count_prime_divisors(N)

# IN RA KẾT QUẢ 
print(f"số ước của {N} là : {total_divisors}")
print(f" số lượng ước nguyên tố của {N} là : { prime_divisors}")


	



		

