# Bảng Test Cases Kiểm thử Tích hợp — TLU Coffee Management System

> **Phụ trách:** TV3 (Kiểm thử & QA)

| Mã TC | Nhóm chức năng | Kịch bản kiểm thử | Kết quả mong đợi | Trạng thái | Người test |
| :--- | :--- | :--- | :--- | :---: | :--- |
| TC-01 | Đăng nhập & Phân quyền | Đăng nhập đúng/sai mật khẩu, tài khoản bị khóa | Đăng nhập thành công vào đúng vai trò; báo lỗi rõ ràng khi sai/bị khóa | Chưa chạy | TV3 |
| TC-02 | Phân quyền Staff/Admin | Đăng nhập bằng tài khoản Staff | Ẩn/khóa tab Quản lý nhân viên, Thống kê, CRUD Món & nút Hủy đơn | Chưa chạy | TV3 |
| TC-03 | CRUD Thực đơn | Thêm/Sửa/Xóa danh mục và món có ảnh | Dữ liệu cập nhật chính xác trên UI và MySQL | Chưa chạy | TV3 |
| TC-04 | Tìm kiếm & Lọc | Tìm món theo từ khóa + lọc danh mục/giá/trạng thái | Trả về đúng danh sách món thỏa mãn điều kiện | Chưa chạy | TV3 |
| TC-05 | Bán hàng POS & VietQR | Tạo đơn thanh toán tiền mặt và chuyển khoản VietQR | Hiển thị đúng mã QR động; lưu `orders` & `order_items` thành công | Chưa chạy | TV3 |
| TC-06 | Thống kê & Xuất Excel | Lọc doanh thu theo ngày, xem biểu đồ và xuất `.xlsx` | KPI & biểu đồ khớp dữ liệu DB; file Excel mở được, đủ cột | Chưa chạy | TV3 |
| TC-07 | Bộ cài đặt | Cài `TLU_Coffee_Setup.exe` trên máy/thư mục sạch | Cài đặt hoàn tất, có shortcut và chạy không thiếu file/ảnh | Chưa chạy | TV3 |
