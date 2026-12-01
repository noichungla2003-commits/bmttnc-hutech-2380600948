items = tuple(input("Nhập các phần tử, cách nhau bằng khoảng trắng: ").split())
if items:
    print("Phần tử đầu:", items[0])
    print("Phần tử cuối:", items[-1])
else:
    print("Tuple rỗng.")
