"""Mục 4.1: các hàm có sẵn của hệ thống phòng tập FitZone. Không sửa file này.

Mỗi hội viên là một dict, ví dụ {"ma_hoi_vien": "GY-305", "goi": "Gold", "buoi": 12}.
n là số hội viên trong danh sách.
"""


def tim_hoi_vien(ds_hoi_vien, ma_hoi_vien):
    """Trả về chỉ số của hội viên có mã hội viên ma_hoi_vien, không có thì trả None."""
    for i in range(len(ds_hoi_vien)):
        if ds_hoi_vien[i]["ma_hoi_vien"] == ma_hoi_vien:
            return i
    return None


def loc_trung(ds_hoi_vien):
    """Trả về list mã hội viên, bỏ các mã hội viên bị ghi trùng, giữ thứ tự lần xuất hiện đầu tiên."""
    ket_qua = []
    for hoi_vien in ds_hoi_vien:
        if hoi_vien["ma_hoi_vien"] not in ket_qua:
            ket_qua.append(hoi_vien["ma_hoi_vien"])
    return ket_qua


def goi_het(ds_cho):
    """Gọi lần lượt từng hội viên ở đầu danh sách chờ lên máy chạy cho đến khi hết hội viên."""
    da_goi = []
    while len(ds_cho) > 0:
        hoi_vien = ds_cho.pop(0)
        da_goi.append(hoi_vien["ma_hoi_vien"])
    return da_goi
