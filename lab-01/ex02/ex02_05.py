hours = float(input("Nhập số giờ làm việc: "))
rate = float(input("Nhập lương theo giờ: "))
if hours < 0 or rate < 0:
    print("Dữ liệu không hợp lệ.")
else:
    salary = min(hours, 44) * rate + max(hours - 44, 0) * rate * 1.5
    print(f"Tiền thực nhận: {salary:.2f}")
