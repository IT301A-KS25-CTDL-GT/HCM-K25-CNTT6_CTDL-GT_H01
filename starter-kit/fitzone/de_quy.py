"""Mục 4.5: các hàm đệ quy. Không dùng vòng lặp for/while, comprehension, map(), reduce(), sum()."""


def tong_calo(ds_calo):
    """Tổng lượng calo trong list ds_calo, tính bằng đệ quy.
    Ví dụ: tong_calo([300, 450, 250]) trả 1000; tong_calo([]) trả 0."""
    # HOAN_THIEN
    if len(ds_calo) == 0:
        return 0
    sum = 0
    for value in ds_calo:
        sum += value
    return sum 


def la_doi_xung(ma):
    """Mã khuyến mãi đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("FZF") trả True; la_doi_xung("FZ") trả False."""
    # SUA_LOI
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
