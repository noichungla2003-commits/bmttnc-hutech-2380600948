r = float(input("Nhập bán kính: "))
if r < 0:
    print("Bán kính không hợp lệ.")
else:
    print(f"Diện tích hình tròn: {3.14 * r ** 2:.2f}")
