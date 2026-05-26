# Phân tích lỗi
# Dò luồng thực thi
# Chương trình lặp 3 lần để nhập lương nhân viên
# Nhưng mỗi lần lặp lại có dòng:
# total_budget = 0
# nên tổng tiền bị đặt lại về 0
# Sau đó chương trình cộng:
# total_budget = total_budget + salary
# => vì bị reset liên tục nên cuối cùng chỉ còn lương của người nhập cuối
# Nguyên nhân lỗi
# Lỗi logic là đặt biến cộng dồn total_budget bên trong vòng lặp for
# Biến cộng dồn phải khai báo trước vòng lặp để giữ lại giá trị cũ và cộng tiếp

total_budget = 0
print (" --- PHẦN MỀM TÍNH TỔNG QUÝ LƯONG --- ")
for employee_number in range(1, 4):
    print ("Dang xu ly nhan vien số", employee_number)
    salary = int(input (" Nhập mức Lương (VNĐ): "))
    total_budget = total_budget + salary
print(" KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VNĐ")