lines = []
print("Nhập các dòng (dòng trống để kết thúc):")
while True:
    line = input()
    if not line:
        break
    lines.append(line.upper())
for line in lines:
    print(line)
