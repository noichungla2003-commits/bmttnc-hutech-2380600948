from SinhVien import SinhVien


class QuanLySinhVien:
    def __init__(self):
        self.danh_sach = []

    def them(self, ten, gioi_tinh, chuyen_nganh, diem_tb):
        sv = SinhVien(ten, gioi_tinh, chuyen_nganh, diem_tb)
        self.danh_sach.append(sv)
        return sv

    def tim_id(self, id_sv):
        for sv in self.danh_sach:
            if sv.id == id_sv:
                return sv
        return None

    def cap_nhat(self, id_sv, ten, gioi_tinh, chuyen_nganh, diem_tb):
        sv = self.tim_id(id_sv)
        if sv is None:
            return False
        sv.cap_nhat(ten, gioi_tinh, chuyen_nganh, diem_tb)
        return True

    def xoa(self, id_sv):
        sv = self.tim_id(id_sv)
        if sv is None:
            return False
        self.danh_sach.remove(sv)
        return True

    def tim_ten(self, ten):
        return [sv for sv in self.danh_sach if ten.casefold() in sv.ten.casefold()]

    def sap_xep_diem(self):
        self.danh_sach.sort(key=lambda sv: sv.diem_tb, reverse=True)

    def sap_xep_chuyen_nganh(self):
        self.danh_sach.sort(key=lambda sv: sv.chuyen_nganh.casefold())

    def hien_thi(self, danh_sach=None):
        if danh_sach is None:
            danh_sach = self.danh_sach
        if not danh_sach:
            print("Không có sinh viên.")
            return
        print("ID    | Họ tên                    | Giới tính  | Chuyên ngành           | Điểm  | Học lực")
        print("-" * 95)
        for sv in danh_sach:
            print(sv)
