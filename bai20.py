import math

def find_pairs_with_gcd(M, N, D):
    pairs = []
    for A in range(M, N + 1):
        for B in range(M, N + 1):
            if math.gcd(A, B) == D:
                pairs.append((A, B))
    return pairs

def main():
    # Input values
    M = int(input("Enter the value of M (0 < M < 1000): "))
    N = int(input("Enter the value of N (0 < N < 1000): "))
    D = int(input("Enter the value of D (0 < D < 1000): "))
    
    if 0 < M < 1000 and 0 < N < 1000 and 0 < D < 1000:
        result = find_pairs_with_gcd(M, N, D)
        if result:
            print("Pairs (A, B) with GCD equal to", D, ":")
            for pair in result:
                print(pair)
        else:
            print("No pairs found with GCD equal to", D)
    else:
        print("Input values are out of range. Please enter values within the specified range.")

if __name__ == "__main__":
    main()
