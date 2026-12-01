from QuanLySinhVien import QuanLySinhVien


def nhap_thong_tin():
    ten = input("Họ tên: ").strip()
    gioi_tinh = input("Giới tính: ").strip()
    chuyen_nganh = input("Chuyên ngành: ").strip()
    diem = float(input("Điểm trung bình (0-10): "))
    if not ten or not gioi_tinh or not chuyen_nganh:
        raise ValueError("Thông tin không được để trống.")
    return ten, gioi_tinh, chuyen_nganh, diem


def main():
    ql = QuanLySinhVien()
    while True:
        print("\n--- QUẢN LÝ SINH VIÊN ---")
        print("1. Thêm sinh viên\n2. Cập nhật theo ID\n3. Xóa theo ID")
        print("4. Tìm theo tên\n5. Sắp xếp theo điểm trung bình")
        print("6. Sắp xếp theo chuyên ngành\n7. Hiển thị danh sách\n0. Thoát")
        choice = input("Chọn chức năng: ").strip()
        try:
            if choice == "1":
                sv = ql.them(*nhap_thong_tin())
                print(f"Đã thêm sinh viên ID {sv.id}.")
            elif choice == "2":
                id_sv = int(input("Nhập ID: "))
                if ql.tim_id(id_sv) is None:
                    print("Không tìm thấy sinh viên.")
                else:
                    ql.cap_nhat(id_sv, *nhap_thong_tin())
                    print("Cập nhật thành công.")
            elif choice == "3":
                print("Đã xóa." if ql.xoa(int(input("Nhập ID: "))) else "Không tìm thấy sinh viên.")
            elif choice == "4":
                ql.hien_thi(ql.tim_ten(input("Nhập tên cần tìm: ")))
            elif choice == "5":
                ql.sap_xep_diem()
                ql.hien_thi()
            elif choice == "6":
                ql.sap_xep_chuyen_nganh()
                ql.hien_thi()
            elif choice == "7":
                ql.hien_thi()
            elif choice == "0":
                break
            else:
                print("Lựa chọn không hợp lệ.")
        except ValueError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    main()
