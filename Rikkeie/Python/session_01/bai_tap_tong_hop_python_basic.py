import re
import random
from datetime import date
import math



def nhap_chuoi(message):
    """Nhập chuỗi không rỗng, gộp các khoảng trắng thừa."""
    while True:
        gia_tri = " ".join(input(message).split())
        if gia_tri:
            return gia_tri.title()
        print("Lỗi: Không được để trống")

def nhap_gioi_tinh():
    while True:
        gia_tri = nhap_chuoi("Giới tính (Nam / Nữ / Khác): ")
        if gia_tri in ("Nam", "Nữ", "Khác"):
            return gia_tri
        print("Lỗi: Chỉ nhận các giá trị Nam / Nữ / Khác")

def nhap_nam_sinh():
    nam_hien_tai = date.today().year
    while True:
        try:
            nam_sinh = int(nhap_chuoi("Năm sinh: "))
        except ValueError:
            print("Lỗi: Năm sinh chỉ nhận kiểu số nguyên")
            continue
        if 1900 <= nam_sinh <= nam_hien_tai:
            return nam_sinh
        print(f"Lỗi: Năm sinh phải từ khoảng 1900 đến {nam_hien_tai}")

def nhap_so_dien_thoai():
    while True:
        so_dien_thoai = nhap_chuoi("Số điện thoại: ").replace(" ", "")
        if re.fullmatch(r"0[0-9]{9}", so_dien_thoai):
            return so_dien_thoai
        print("  Lỗi: số điện thoại gồm 10 chữ số, bắt đầu bằng 0.")

def nhap_email():
    while True:
        email = nhap_chuoi("Email: ").lower()
        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            return email
        print("  Lỗi: email không hợp lệ (ví dụ: ten@gmail.com).")

def nhap_chi_phi():
    while True:
        chuoi = nhap_chuoi("Chi phí khám (VNĐ): ")        # ① hỏi
        if re.fullmatch(r"[0-9]{1,3}([.,][0-9]{3})+", chuoi):
            chuoi = chuoi.replace(".", "").replace(",", "")  # ② bỏ dấu ngăn nghìn
        try:
            chi_phi = float(chuoi)                        # ③ ép kiểu
        except ValueError:
            print("  Lỗi: chi phí phải là số.")
            continue
        if math.isfinite(chi_phi) and chi_phi >= 0:       # ④ kiểm tra giá trị
            return chi_phi
        print("  Lỗi: chi phí phải là số không âm.")

def tao_ma_benh_nhan(nam_sinh, ma_da_dung):
    ma_benh_nhan = f"BN{nam_sinh}{ma_da_dung}"
    return ma_benh_nhan

def nhap_benh_nhan(ma_da_dung):
    print("\n--- NHẬP THÔNG TIN BỆNH NHÂN ---")
    nam_sinh = nhap_nam_sinh()
    thong_tin = {
        "Tên bệnh nhân": nhap_chuoi("Tên bệnh nhân: "),
        "Giới tính": nhap_gioi_tinh(),
        "Năm sinh": nam_sinh,
        "Số điện thoại": nhap_so_dien_thoai(),
        "Email": nhap_email(),
        "Triệu chứng ban đầu": nhap_chuoi("Triệu chứng ban đầu: "),
        "Chi phí khám": nhap_chi_phi(),
    }
    ma_benh_nhan = tao_ma_benh_nhan(nam_sinh, ma_da_dung)

    return {"Mã bệnh nhân": ma_benh_nhan, **thong_tin}


def hien_thi(danh_sach):
    print("\n---  THÔNG TIN BỆNH NHÂN ---")
    for key, value in danh_sach.items():
        if key == "Chi phí khám":
            gia_tri = f"{value:,.0f} VNĐ"
        else:
            gia_tri = value
        print(f"{key:<20}: {gia_tri:<20} {type(gia_tri)}")

    # print("\n\n---  KIỂM TRA KIỂU DỮ LIỆU ---")
    # for key, value in danh_sach.items():
    #     print(f"{key:<16}: {type(value)}")

def main():

    danh_sach = []
    try:
        while True:
            ma_da_dung = random.randint(100, 900)
            benh_nhan = nhap_benh_nhan(ma_da_dung)
            danh_sach.append(benh_nhan)
            hien_thi(benh_nhan)
            if(input("\nNhập thêm bệnh nhân (c/k) ?") != "c"):
                break
    except(KeyboardInterrupt, EOFError):
        print("\nĐã dừng nhập.")

    print(f"Tổng số bệnh nhân: {len(danh_sach)}")


if __name__ == "__main__":
    main()