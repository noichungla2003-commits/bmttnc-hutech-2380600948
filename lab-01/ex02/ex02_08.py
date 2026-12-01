numbers = input("Nhập các số nhị phân 4 chữ số, cách nhau bằng dấu phẩy: ").split(",")
result = []
for number in numbers:
    number = number.strip()
    if len(number) != 4 or any(c not in "01" for c in number):
        print(f"Bỏ qua số không hợp lệ: {number}")
        continue
    if int(number, 2) % 5 == 0:
        result.append(number)
print(",".join(result))
