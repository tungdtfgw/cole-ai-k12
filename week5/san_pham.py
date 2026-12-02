class SanPham:
    def __init__(self, ten, gia, so_luong):
        self.ten = ten
        self.gia = gia
        self.so_luong = so_luong

    def tinh_tong_gia_tri(self):
        return self.gia * self.so_luong

    def hien_thi_thong_tin(self):
        print(f"Tên sản phẩm: {self.ten}")
        print(f"Giá: {self.gia}")
        print(f"Số lượng: {self.so_luong}")
        print(f"Tổng giá trị: {self.tinh_tong_gia_tri()}")

class DanhSachSanPham:
    def __init__(self):
        self.danh_sach = []

    def them_san_pham(self, san_pham):
        self.danh_sach.append(san_pham)

    def hien_thi_danh_sach(self):
        for san_pham in self.danh_sach:
            san_pham.hien_thi_thong_tin()
            print("--------------------")