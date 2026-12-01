class SinhVien:
    next_id = 1

    def __init__(self, ten, gioi_tinh, chuyen_nganh, diem_tb):
        self.cap_nhat(ten, gioi_tinh, chuyen_nganh, diem_tb)
        self.id = SinhVien.next_id
        SinhVien.next_id += 1

    def cap_nhat(self, ten, gioi_tinh, chuyen_nganh, diem_tb):
        if not 0 <= diem_tb <= 10:
            raise ValueError("Điểm trung bình phải từ 0 đến 10.")
        self.ten = ten
        self.gioi_tinh = gioi_tinh
        self.chuyen_nganh = chuyen_nganh
        self.diem_tb = diem_tb

    def hoc_luc(self):
        if self.diem_tb >= 8:
            return "Giỏi"
        if self.diem_tb >= 6.5:
            return "Khá"
        if self.diem_tb >= 5:
            return "Trung bình"
        return "Yếu"

    def __str__(self):
        return f"{self.id:<5} | {self.ten:<25} | {self.gioi_tinh:<10} | {self.chuyen_nganh:<22} | {self.diem_tb:>5.2f} | {self.hoc_luc()}"
