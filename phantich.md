# PHÂN TÍCH LỖI

## 1. Phân tích điều kiện vòng lặp
Với 4 đơn, điều kiện i < len(orders) - 1 cho i chạy các giá trị: 0, 1, 2
Đơn DH1004 ở vị trí 3 không bao giờ được xét vì điều kiện vòng lặp sai khi i = 3.

## 2. Bảng chạy tay khi tìm DH0903
| Lượt | i | checked | Đơn đang xét |
|---|---|---|---|
| 1 | 0 | 1 | DH0901 |
| 2 | 1 | 1 | DH0902 |
| 3 | 1 | 1 | DH0902 |
| 4 | 1 | 1 | DH0902 |

Từ lượt 2, biến i không thay đổi vì lệnh continue bỏ qua lệnh i += 1 khiến vòng lặp chạy vô hạn

## 3. Nguyên nhân và cách sửa
Lệnh continue làm vòng lặp bỏ qua lệnh i += 1
Cách sửa: Đặt i += 1 ở cuối vòng lặp để biến i luôn tăng sau mỗi lượt.

## 4. Đếm số đơn đã xét
Trong code hiện tại, đơn đã hủy không được cộng vào checked vì lệnh continue chạy trước checked += 1
Cần cộng checked trước khi kiểm tra trạng thái đơn

## 5. Xử lý đơn đã hủy
Tra DH0902 phải trả về (None, 3) vì đơn đã hủy được coi như không tồn tại

## 6. Độ phức tạp
- Tốt nhất: 1 đơn được xét, O(1)
- Xấu nhất: n đơn được xét, O(n)
- Xảy ra khi mã ở cuối danh sách hoặc không tồn tại

## 7. Ba bộ dữ liệu kiểm thử
- Mã có: [A, B, C], tìm B → (1, 2).
- Mã không có: [A, B, C], tìm D → (None, 3)
- Danh sách rỗng: [], tìm A → (None, 0)
