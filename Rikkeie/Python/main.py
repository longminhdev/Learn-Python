"""Tiếp nhận bệnh nhân tại quầy lễ tân (Console)."""

import math
import random
import re
from datetime import date


def nhap_chuoi(loi_nhac):
    """Nhập chuỗi không rỗng, gộp các khoảng trắng thừa."""
    while True:
        gia_tri = " ".join(input(loi_nhac).split())
        if gia_tri:
            return gia_tri
        print("  Lỗi: không được để trống.")


def nhap_gioi_tinh():
    while True:
        gia_tri = nhap_chuoi("Giới tính (Nam/Nữ/Khác): ").capitalize()
        if gia_tri in ("Nam", "Nữ", "Khác"):
            return gia_tri
        print("  Lỗi: chỉ nhận Nam, Nữ hoặc Khác.")


def nhap_nam_sinh():
    nam_hien_tai = date.today().year
    while True:
        try:
            nam_sinh = int(nhap_chuoi("Năm sinh: "))
        except ValueError:
            print("  Lỗi: năm sinh phải là số nguyên.")
            continue
        if 1900 <= nam_sinh <= nam_hien_tai:
            return nam_sinh
        print(f"  Lỗi: năm sinh phải từ 1900 đến {nam_hien_tai}.")


def nhap_so_dien_thoai():
    while True:
        sdt = nhap_chuoi("Số điện thoại: ").replace(" ", "")
        if re.fullmatch(r"0[0-9]{9}", sdt):
            return sdt
        print("  Lỗi: số điện thoại gồm 10 chữ số, bắt đầu bằng 0.")


def nhap_email():
    while True:
        email = nhap_chuoi("Email: ").lower()
        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            return email
        print("  Lỗi: email không hợp lệ (ví dụ: ten@gmail.com).")


def nhap_chi_phi():
    while True:
        chuoi = nhap_chuoi("Chi phí khám (VNĐ): ")
        # "150.000" hoặc "150,000" là 150 nghìn, không phải 150.0
        if re.fullmatch(r"[0-9]{1,3}([.,][0-9]{3})+", chuoi):
            chuoi = chuoi.replace(".", "").replace(",", "")
        try:
            chi_phi = float(chuoi)
        except ValueError:
            print("  Lỗi: chi phí phải là số.")
            continue
        if math.isfinite(chi_phi) and chi_phi >= 0:
            return chi_phi
        print("  Lỗi: chi phí phải là số không âm.")


def tao_ma_benh_nhan(nam_sinh, ma_da_dung):
    """Sinh mã BN + năm sinh + 3 chữ số, không trùng trong lần chạy."""
    con_lai = [
        ma
        for so in range(1000)
        if (ma := f"BN{nam_sinh}{so:03d}") not in ma_da_dung
    ]
    if not con_lai:
        raise RuntimeError(f"Đã hết mã cho năm sinh {nam_sinh}.")
    ma = random.choice(con_lai)
    ma_da_dung.add(ma)
    return ma


def nhap_benh_nhan(ma_da_dung):
    print("\n--- NHẬP THÔNG TIN BỆNH NHÂN ---")
    thong_tin = {
        "Tên bệnh nhân": nhap_chuoi("Tên bệnh nhân: ").title(),
        "Giới tính": nhap_gioi_tinh(),
        "Năm sinh": nhap_nam_sinh(),
        "Số điện thoại": nhap_so_dien_thoai(),
        "Email": nhap_email(),
        "Triệu chứng": nhap_chuoi("Triệu chứng ban đầu: "),
        "Chi phí khám": nhap_chi_phi(),
    }
    ma = tao_ma_benh_nhan(thong_tin["Năm sinh"], ma_da_dung)
    return {"Mã bệnh nhân": ma, **thong_tin}


def hien_thi_the(benh_nhan):
    print("\n" + "=" * 60)
    print("THẺ BỆNH NHÂN".center(60))
    print("=" * 60)
    for truong, gia_tri in benh_nhan.items():
        if truong == "Chi phí khám":
            hien_thi = f"{gia_tri:,.0f} VNĐ"
        else:
            hien_thi = gia_tri
        print(f"{truong:<16}: {hien_thi}")
    print("-" * 60)
    print("KIỂM TRA KIỂU DỮ LIỆU")
    for truong, gia_tri in benh_nhan.items():
        print(f"{truong:<16}: {type(gia_tri)}")
    print("=" * 60)


def main():
    danh_sach = []  # lưu tạm, mất khi thoát chương trình
    ma_da_dung = set()

    try:
        while True:
            benh_nhan = nhap_benh_nhan(ma_da_dung)
            danh_sach.append(benh_nhan)
            hien_thi_the(benh_nhan)
            if input("\nNhập thêm bệnh nhân? (c/k): ").strip().lower() != "c":
                break
    except (KeyboardInterrupt, EOFError):
        print("\nĐã dừng nhập.")

    print(f"\nTổng số bệnh nhân đã tiếp nhận: {len(danh_sach)}")


if __name__ == "__main__":
    main()