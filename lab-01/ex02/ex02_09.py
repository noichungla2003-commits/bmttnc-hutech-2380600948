def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

if __name__ == "__main__":
    n = int(input("Nhập số nguyên: "))
    print("Là số nguyên tố" if is_prime(n) else "Không phải số nguyên tố")
