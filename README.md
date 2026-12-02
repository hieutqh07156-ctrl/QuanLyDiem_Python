# QuanLyDiem_Python

Ứng dụng Python đọc điểm sinh viên từ tệp CSV, tính điểm trung bình, xếp loại,
tìm sinh viên có điểm cao nhất và lưu báo cáo vào `result/baocao.txt`.

## Yêu cầu môi trường
- Linux/Ubuntu (máy thật, máy ảo hoặc WSL2)
- Python 3 (chỉ dùng thư viện chuẩn), Git

## Cấu trúc thư mục
```
QuanLyDiem_Python/
├── data/sinhvien.csv     # Dữ liệu đầu vào
├── src/main.py           # Chương trình chính
├── tests/test_main.py    # Kiểm thử unittest
├── result/baocao.txt     # Báo cáo kết quả
├── README.md
├── LICENSE
└── .gitignore
```

## Hướng dẫn chạy
```bash
git clone https://github.com/<ten-tai-khoan>/QuanLyDiem_Python.git
cd QuanLyDiem_Python
python3 src/main.py                      # chạy chương trình
python3 -m unittest discover -s tests    # chạy kiểm thử
```

## Định dạng dữ liệu đầu vào
Tệp `data/sinhvien.csv` có dòng tiêu đề `ma_sv,ho_ten,diem_python,diem_cSDL`;
điểm nằm trong khoảng 0 đến 10. Ví dụ: `SV01,Nguyen An,8.0,7.5`

Điểm trung bình = (Điểm Python + Điểm CSDL) / 2.
Xếp loại: Giỏi (≥ 8,0); Khá (6,5 – <8,0); Trung bình (5,0 – <6,5); Yếu (< 5,0).

## Ví dụ kết quả
```
Mã SV   Họ tên                Python    CSDL     ĐTB  Xếp loại
SV01    Nguyen An                8.0     7.5    7.75  Khá
SV02    Tran Binh                9.0     8.5    8.75  Giỏi
...
Tổng số sinh viên: 6
Điểm trung bình cao nhất: 8.75
Sinh viên đạt kết quả cao nhất: SV02 - Tran Binh
```
Nếu thiếu tệp dữ liệu hoặc điểm không hợp lệ, chương trình báo lỗi rõ ràng.

## Tác giả
- Họ tên: Trần Quang Hiếu
- Mã sinh viên: 2400170
- Lớp: K4818-CNTT

