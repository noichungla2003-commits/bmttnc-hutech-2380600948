x = int(input("Nhập X: "))
y = int(input("Nhập Y: "))
if x < 0 or y < 0:
    print("Kích thước không hợp lệ.")
else:
    matrix = [[i * j for j in range(y)] for i in range(x)]
    print(matrix)
