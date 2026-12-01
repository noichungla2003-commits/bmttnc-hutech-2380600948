items = input("Nhập các phần tử, cách nhau bằng khoảng trắng: ").split()
counts = {}
for item in items:
    counts[item] = counts.get(item, 0) + 1
print(counts)
