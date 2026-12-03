"""
Tầng truy vấn SQL cho hóa đơn và chi tiết hóa đơn.
Phụ trách: TV2 (Tạo đơn POS bằng Transaction) & TV3 (Tra cứu lịch sử, xem chi tiết, hủy đơn).
Nhiệm vụ: Lưu orders + order_items an toàn trong transaction; truy vấn lọc đơn theo mã, ngày, nhân viên; cập nhật trạng thái hủy đơn.
"""
