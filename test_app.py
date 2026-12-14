import unittest
import app


class TestThemVaoGio(unittest.TestCase):

    def setUp(self):
        app.gio_hang.clear()

    def test_them_mon_hop_le(self):
        self.assertTrue(app.them_vao_gio("M01", 2))
        self.assertEqual(app.gio_hang["M01"], 2)

    def test_cong_don_so_luong(self):
        app.them_vao_gio("M01", 2)
        self.assertTrue(app.them_vao_gio("M01", 3))
        self.assertEqual(app.gio_hang["M01"], 5)

    def test_mon_khong_ton_tai(self):
        self.assertFalse(app.them_vao_gio("M99", 1))
        self.assertEqual(app.gio_hang, {})

    def test_vuot_ton_kho(self):
        app.them_vao_gio("M01", 8)
        self.assertFalse(app.them_vao_gio("M01", 3))
        self.assertEqual(app.gio_hang["M01"], 8)


if __name__ == "__main__":
    unittest.main()