"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    hang = LinkedQueue()
    hang.enqueue("KT01")
    hang.enqueue("KT02")
    hang.enqueue("KT03")

    assert hang.roi_hang("KT03") is True
    hang.enqueue("KT04")

    # Nếu tail không được cập nhật, KT04 sẽ bị mất khỏi hàng
    assert hang.to_list() == ["KT01", "KT02", "KT04"]
    assert hang.size() == 3


def test_roi_khach_tiem_dau_hang():
    hang = LinkedQueue()
    hang.enqueue("KT01")
    hang.enqueue("KT02")

    assert hang.roi_hang("KT01") is True
    assert hang.to_list() == ["KT02"]
    assert hang.size() == 1

    assert hang.dequeue() == "KT02"
    assert hang.is_empty()