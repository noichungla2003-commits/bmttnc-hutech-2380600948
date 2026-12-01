# Lab 01 – Lập trình cơ bản với Python

Bài thực hành môn Bảo mật thông tin nâng cao – HUTECH.

- Họ tên: Lý Vạn Kha
- MSSV: 2380600948

## Nội dung

| Thư mục / file | Nội dung |
|---|---|
| `lab-01/hello.py` | Thực hành 01: Hello World |
| `lab-01/ex02/` | 10 câu Python cơ bản |
| `lab-01/ex03/` | 6 câu List, Tuple, Dictionary |
| `lab-01/ex04/` | Quản lý sinh viên OOP, 7 chức năng |
| `lab-01/ex05/` | 2 câu mở rộng (mục 1.7) |

## Chạy chương trình

Cài Python 3, Git và VS Code. Kiểm tra `python --version` và `git --version`. Không cần cài thư viện ngoài.

```bash
python lab-01/hello.py
python lab-01/ex02/ex02_01.py
python lab-01/ex03/ex03_01.py
python lab-01/ex04/Main.py
python lab-01/ex05/ex05_02.py
```

Mỗi file bài tập chạy độc lập; riêng OOP chạy Main.py. Dữ liệu sinh viên lưu trong bộ nhớ trong phiên chạy. Sắp xếp điểm giảm dần, chuyên ngành tăng dần. Các danh sách nhập từ bàn phím dùng khoảng trắng, trừ bài nhị phân dùng dấu phẩy.

## Danh sách bài tập

- ex02: chào hỏi, diện tích hình tròn, chẵn/lẻ, chia hết cho 7 nhưng không chia hết cho 5, lương làm thêm, mảng hai chiều, chữ hoa, nhị phân chia hết cho 5, số nguyên tố, đảo chuỗi.
- ex03: tổng số chẵn, đảo danh sách, chuyển tuple, phần tử đầu/cuối, đếm tần suất, xóa key.
- ex04: thêm, cập nhật, xóa, tìm tên, sắp xếp điểm, sắp xếp chuyên ngành, hiển thị; phân loại học lực theo ngưỡng đề bài.
- ex05: hoán vị và tổng số dương/âm trong chuỗi. Ví dụ `-100#^sdfkj8902w3ir021@swf-20` cho 8926 và -120 theo phép tính thực tế (giáo trình ghi 9046 nhưng không khớp với chuỗi ví dụ).

## GitHub

Tạo repository Private tên `bmttnc-hutech-2380600948`, mô tả `Lý Vạn Kha_2380600948`, có README. Clone repo, sao chép nội dung gói vào thư mục repo, rồi chạy:

```bash
git switch -c lab01
git add .
git commit -m "Complete Python Lab 01"
git push -u origin lab01
```

Trên GitHub tạo Pull Request từ `lab01` vào `main` (hoặc nhánh mặc định thực tế), kiểm tra và merge. Không đưa token hoặc mật khẩu lên repo. Không kèm PDF giáo trình.
