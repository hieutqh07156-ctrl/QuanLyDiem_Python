"""Chuong trinh quan ly diem hoc tap cua sinh vien."""
import csv
import os
import sys

THU_MUC_GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUONG_DAN_CSV = os.path.join(THU_MUC_GOC, "data", "sinhvien.csv")
DUONG_DAN_BAO_CAO = os.path.join(THU_MUC_GOC, "result", "baocao.txt")


def kiem_tra_diem(gia_tri, ten_cot, ma_sv):
    """Chuyen chuoi thanh so va kiem tra nam trong khoang 0..10."""
    try:
        diem = float(gia_tri)
    except (TypeError, ValueError):
        raise ValueError(f"Diem {ten_cot} cua {ma_sv} khong phai la so: '{gia_tri}'")
    if not 0 <= diem <= 10:
        raise ValueError(f"Diem {ten_cot} cua {ma_sv} ngoai khoang 0-10: {diem}")
    return diem


def doc_du_lieu(duong_dan=DUONG_DAN_CSV):
    """Doc file CSV, tra ve danh sach dict sinh vien. Bao loi neu file/diem sai."""
    if not os.path.exists(duong_dan):
        raise FileNotFoundError(f"Khong tim thay tep du lieu: {duong_dan}")
    danh_sach = []
    with open(duong_dan, newline="", encoding="utf-8") as f:
        for dong in csv.DictReader(f):
            ma_sv = dong["ma_sv"].strip()
            danh_sach.append({
                "ma_sv": ma_sv,
                "ho_ten": dong["ho_ten"].strip(),
                "diem_python": kiem_tra_diem(dong["diem_python"], "Python", ma_sv),
                "diem_csdl": kiem_tra_diem(dong["diem_cSDL"], "CSDL", ma_sv),
            })
    return danh_sach


def tinh_diem_trung_binh(diem_python, diem_csdl):
    """Diem trung binh = (Python + CSDL) / 2."""
    return (diem_python + diem_csdl) / 2


def xep_loai(diem_tb):
    """Gioi >= 8.0; Kha 6.5-<8.0; Trung binh 5.0-<6.5; Yeu < 5.0."""
    if diem_tb >= 8.0:
        return "Giỏi"
    if diem_tb >= 6.5:
        return "Khá"
    if diem_tb >= 5.0:
        return "Trung bình"
    return "Yếu"


def tim_sv_cao_nhat(danh_sach):
    """Tra ve sinh vien co diem trung binh cao nhat."""
    return max(danh_sach, key=lambda sv: sv["diem_tb"])


def tao_bao_cao(danh_sach):
    """Tao noi dung bao cao dang van ban."""
    dong = [f"{'Mã SV':<8}{'Họ tên':<20}{'Python':>8}{'CSDL':>8}{'ĐTB':>8}  Xếp loại"]
    dong.append("-" * 64)
    for sv in danh_sach:
        dong.append(f"{sv['ma_sv']:<8}{sv['ho_ten']:<20}{sv['diem_python']:>8.1f}"
                    f"{sv['diem_csdl']:>8.1f}{sv['diem_tb']:>8.2f}  {sv['xep_loai']}")
    cao_nhat = tim_sv_cao_nhat(danh_sach)
    dong.append("-" * 64)
    dong.append(f"Tổng số sinh viên: {len(danh_sach)}")
    dong.append(f"Điểm trung bình cao nhất: {cao_nhat['diem_tb']:.2f}")
    dong.append(f"Sinh viên đạt kết quả cao nhất: {cao_nhat['ma_sv']} - {cao_nhat['ho_ten']}")
    return "\n".join(dong) + "\n"


def main():
    try:
        danh_sach = doc_du_lieu()
    except FileNotFoundError as loi:
        print(f"Lỗi: {loi}")
        return 1
    except ValueError as loi:
        print(f"Lỗi dữ liệu: {loi}")
        return 1
    if not danh_sach:
        print("Lỗi: tệp dữ liệu không có sinh viên nào.")
        return 1

    for sv in danh_sach:
        sv["diem_tb"] = tinh_diem_trung_binh(sv["diem_python"], sv["diem_csdl"])
        sv["xep_loai"] = xep_loai(sv["diem_tb"])

    bao_cao = tao_bao_cao(danh_sach)
    print(bao_cao)

    os.makedirs(os.path.dirname(DUONG_DAN_BAO_CAO), exist_ok=True)
    with open(DUONG_DAN_BAO_CAO, "w", encoding="utf-8") as f:
        f.write(bao_cao)
    print(f"Đã lưu báo cáo vào {DUONG_DAN_BAO_CAO}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
