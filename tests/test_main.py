import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from main import tinh_diem_trung_binh, xep_loai, kiem_tra_diem, doc_du_lieu


class TestQuanLyDiem(unittest.TestCase):
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 7.0), 7.5)
        self.assertEqual(tinh_diem_trung_binh(0, 10), 5.0)

    def test_xep_loai(self):
        self.assertEqual(xep_loai(8.0), "Giỏi")
        self.assertEqual(xep_loai(7.9), "Khá")
        self.assertEqual(xep_loai(6.5), "Khá")
        self.assertEqual(xep_loai(5.0), "Trung bình")
        self.assertEqual(xep_loai(4.9), "Yếu")

    def test_diem_khong_hop_le(self):
        with self.assertRaises(ValueError):
            kiem_tra_diem("11", "Python", "SV01")
        with self.assertRaises(ValueError):
            kiem_tra_diem("abc", "Python", "SV01")

    def test_tep_khong_ton_tai(self):
        with self.assertRaises(FileNotFoundError):
            doc_du_lieu("khong_ton_tai.csv")


if __name__ == "__main__":
    unittest.main()
