PHI_DONG_GOI = 4000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    for m in mon:
        if m["ma"] == ma_mon:
            so_luong_hien_tai = gio_hang.get(ma_mon, 0)
            so_luong_moi = so_luong_hien_tai + so_luong

            if so_luong_moi > m["con_lai"]:
                return False

            gio_hang[ma_mon] = so_luong_moi
            return True

    return False


def xem_gio_hang():
    tong_tien = 0

    for m in mon:
        if m["ma"] in gio_hang:
            so_luong = gio_hang[m["ma"]]
            thanh_tien = m["gia"] * so_luong
            tong_tien += thanh_tien
            
            print(f"{m['ten']} - Số lượng: {so_luong} - Thành tiền: {thanh_tien}")

    return tong_tien


def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_phai_tra = xem_gio_hang() + PHI_DONG_GOI

    if tien_khach_dua < tong_phai_tra:
        return -1

    for m in mon:
        if m["ma"] in gio_hang:
            m["con_lai"] -= gio_hang[m["ma"]]

    gio_hang.clear()

    return tien_khach_dua - tong_phai_tra


if __name__ == "__main__":
    print("Đặt món căng tin")
