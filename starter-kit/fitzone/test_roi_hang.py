"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục fitzone: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_hoi_vien_cuoi_hang():
    # HOAN_THIEN
    # Arrange: chuẩn bị hàng 3 hội viên
    q = LinkedQueue()
    q.enqueue("GY-111")
    q.enqueue("GY-222")
    q.enqueue("GY-333")

    # Act: hội viên cuối rời hàng
    ket_qua = q.roi_hang("GY-333")

    # Assert: kiểm tra giá trị trả về và trạng thái hàng
    assert ket_qua is True
    assert q.to_list() == ["GY-111", "GY-222"]
    assert q.size() == 2
    assert q.tail.value == "GY-222"

    # Thêm người mới để chắc chắn tail đã được cập nhật đúng
    q.enqueue("GY-444")
    assert q.to_list() == ["GY-111", "GY-222", "GY-444"]
    assert q.size() == 3


def test_roi_hoi_vien_dau_hang():
    # HOAN_THIEN
    # Arrange: hàng có 2 hội viên
    q = LinkedQueue()
    q.enqueue("GY-111")
    q.enqueue("GY-222")

    # Act: hội viên đầu rời hàng
    ket_qua = q.roi_hang("GY-111")

    # Assert: giá trị trả về và hội viên được dùng máy tiếp theo
    assert ket_qua is True
    assert q.dequeue() == "GY-222"
    assert q.is_empty()
    assert q.size() == 0