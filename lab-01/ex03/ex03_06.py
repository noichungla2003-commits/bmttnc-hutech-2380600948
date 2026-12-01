data = {"a": 1, "b": 2, "c": 3}
print("Dictionary ban đầu:", data)
key = input("Nhập key cần xóa: ")
if key in data:
    del data[key]
else:
    print("Không tìm thấy key.")
print("Dictionary sau khi xử lý:", data)
