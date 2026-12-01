numbers = list(map(int, input("Nhập các số nguyên, cách nhau bằng khoảng trắng: ").split()))
print("Tổng số chẵn:", sum(n for n in numbers if n % 2 == 0))
