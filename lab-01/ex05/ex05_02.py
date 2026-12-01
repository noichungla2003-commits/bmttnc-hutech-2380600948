import re


def sum_numbers(text):
    numbers = [int(n) for n in re.findall(r"[+-]?\d+", text)]
    return sum(n for n in numbers if n > 0), sum(n for n in numbers if n < 0)


if __name__ == "__main__":
    positive, negative = sum_numbers(input("Nhập chuỗi: "))
    print("Giá trị dương:", positive)
    print("Giá trị âm:", negative)
