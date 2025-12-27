#  BÀI 18
def add_large_numbers(num1, num2):
    # Đảo ngược các chuỗi để dễ dàng cộng từ hàng đơn vị
    num1 = num1[::-1]
    num2 = num2[::-1]
    
    max_len = max(len(num1), len(num2))
    
    # Khởi tạo mảng kết quả với độ dài lớn hơn một chút để xử lý trường hợp cộng có nhớ
    result = [0] * (max_len + 1)
    
    carry = 0  # Biến nhớ khi cộng vượt quá 9
    for i in range(max_len):
        digit1 = int(num1[i]) if i < len(num1) else 0
        digit2 = int(num2[i]) if i < len(num2) else 0
        
        total = digit1 + digit2 + carry
        result[i] = total % 10
        carry = total // 10
    
    # Nếu còn nhớ sau khi duyệt hết các chữ số
    if carry:
        result[max_len] = carry
    
    # Loại bỏ các số 0 không cần thiết ở đầu mảng
    if result[-1] == 0:
        result.pop()
    
    # Đảo ngược mảng kết quả để có thứ tự đúng
    result = result[::-1]
    
    # Chuyển mảng kết quả thành chuỗi số nguyên
    result_number = ''.join(map(str, result))
    
    return result, result_number

# Ví dụ sử dụng:
num1 = "12345678901234567890"
num2 = "98765432109876543210"

array_result, integer_result = add_large_numbers(num1, num2)

print("Dạng mảng: ", array_result)
print("Dạng số nguyên: ", integer_result)
