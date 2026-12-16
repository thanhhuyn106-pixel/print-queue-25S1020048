GIA_TRANG = 1800
TRANG_TOI_DA = 20
giay_con = 30
hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi

def gui_lenh_in(ma_sv, so_trang):
    if not isinstance(so_trang, int) or isinstance(so_trang, bool):
        return False
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    if any(lenh["ma_sv"] == ma_sv for lenh in hang_doi):
        return False
    hang_doi.append({"ma_sv": ma_sv, "so_trang": so_trang})
    return True
def xem_hang_doi():
    if not hang_doi:
        print("Hang doi in dang trong.")
        return 0
    tong_trang = 0
    for idx, lenh in enumerate(hang_doi, start=1):
        print(f"{idx}. Ma SV: {lenh['ma_sv']} - So trang: {lenh['so_trang']}")
        tong_trang += lenh["so_trang"]
    return tong_trang
def in_tiep():
    global giay_con
    if len(hang_doi) == 0:
        return -1
    so_trang_can = hang_doi[0]["so_trang"]
    if so_trang_can > giay_con:
        return -1
    lenh_dau = hang_doi.pop(0)
    giay_con -= so_trang_can
    tien_in = so_trang_can * GIA_TRANG
    print(f"Da in lenh cua SV {lenh_dau['ma_sv']} ({so_trang_can} trang) - Tien in: {tien_in}")
    return tien_in
if __name__ == "__main__":
    print("Hàng đợi in phòng máy")