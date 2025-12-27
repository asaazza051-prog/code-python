# Bài 37 :  Lập trình tìm kiếm xâu S1 trong xâu S2 theo thuật toán Knutt-Morris-Patt. 
#Trong trường hợp nào thì thuật toán Boyer-Moore được xem là cải tiến hơn thuật toán tìm kiếm vét cạn?
def KMP_search(S1, S2):
    def compute_lps(pattern):
        length = 0
        lps = [0] * len(pattern)
        i = 1

        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps

    lps = compute_lps(S1)
    i = 0
    j = 0
    results = []

    while i < len(S2):
        if S1[j] == S2[i]:
            i += 1
            j += 1

        if j == len(S1):
            results.append(i - j)
            j = lps[j - 1]
        elif i < len(S2) and S1[j] != S2[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return results

# Ví dụ sử dụng
S1 = "abc"
S2 = "abcabcabc"
result = KMP_search(S1, S2)
print("Vị trí của các lần xuất hiện xâu S1 trong xâu S2:", result)
#Với các xâu dài và các bảng ký tự lớn
#Hiệu suất trung bình tốt hơn
#hi mẫu có độ dài tương đối dài và các ký tự trong mẫu không xuất hiện thường xuyên trong văn bản: