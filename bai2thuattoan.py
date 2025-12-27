
# kiểm tra xem n có phải là số nguyên tố hay không .
def is_prime(n):
	if n <= 1:
		return False
	if n == 2 :
		return True
	if n % 2 == 0:
		return False
	for i in range(3,int(n**0.5) +1,2):
		if n  % i == 0 :
			return  False
	return True
# tìm tất cả các số nguyên tố có n chữ số 
def find_primes_with_digits(N):
	start = 10**(N - 1)
	end = 10**N - 1
	primes =  []

	for num in range(start, end + 1 ):
		if is_prime(num):
			primes.append(num)

	return primes 

# nhập số N từ bàn phím :
N =  int(input("nhập số N (2 <= N <= 10 ): "))

if 2 <= N <= 10 :
	primes = find_primes_with_digits(N)
	print("các số nguyên tố có N chữ số là :")
	print(primes)

else:
	print("giá trị không hợp lệ , mời nhập lại ")
