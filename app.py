
MUC_PHAT = 2000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]



def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    """
    Mượn thiết bị nếu thiết bị tồn tại và chưa có người mượn.
    Trả về True nếu mượn thành công, False nếu thất bại.
    """
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False

            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True

    return False



def xem_dang_muon():
    """
    In danh sách thiết bị đang được mượn
    và trả về số lượng thiết bị.
    """
    dem = 0

    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print(f"Mã thiết bị: {tb['ma']}")
            print(f"Tên thiết bị: {tb['ten']}")
            print(f"Người mượn: {tb['nguoi_muon']}")
            print(f"Số ngày mượn: {tb['so_ngay']}")
            print("--------------------")
            dem += 1
        if dem == 0:
    print("Hiện không có thiết bị nào đang được mượn.")
    print(f"Tổng số thiết bị đang được mượn: {dem}")
    return dem


def tra_thiet_bi(ma_tb, so_ngay_giu):
    pass


if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
