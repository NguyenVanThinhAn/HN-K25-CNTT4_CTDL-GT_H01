# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:Nguyễn Văn Thịnh An**
- **Lớp:CNTT4**
- **Link repository:https://github.com/NguyenVanThinhAn/HN-K25-CNTT4_CTDL-GT_H01**
- **Hệ điều hành (Windows/macOS):MacOS**
- **Phiên bản Python (gõ `python --version`):3.14.5**

## 4.1. Phân tích độ phức tạp

| Hàm            | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                                                 |
| -------------- | -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| tim_khach_tiem | O(n)                             | Vì phải lặp từ đầu đến cuối nhằm so sánh từng mã với nhau để tìm ra mã giống                                                                    |
| loc_trung      | O(n^2)                           | Trong mỗi vòng lặp lại tạo thêm vòng lặp so sánh phần từ hiện tại với tất cả phần tử trong vòng lặp con, nhằm so sánh từng cặp để tìm cặp giống |
| goi_het        | O(n)                             | lặp qua tất cả phần tử nhằm đưa các phần tử sang mảng khác                                                                                      |

## 4.2. Hàng khách tiêm chờ tiêm

> Chấm trực tiếp trên file vaxpoint/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch tiêm có nút Hoàn tác

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] huy_tiem
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file vaxpoint/lich_tiem.py.

- [x] hoan_tac đẩy thao tác vào \_lam_lai
- [x] lam_lai
- [x] dat_tiem, huy_tiem xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file vaxpoint/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
mã rỗng, `""`

```

### b) Tên lỗi Python báo

```text
IndexError

```

### b) Nguyên nhân

Do chưa bắt mã rỗng nên các logic so sánh lấy giá trị từ index gặp vấn đề. VÌ nó truy cập vào index 0,-1
