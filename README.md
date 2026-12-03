# TLU Coffee Management System

Ứng dụng Desktop bằng Python kết nối cơ sở dữ liệu MySQL để quản lý quán cà phê TLU (bán hàng POS, quản lý thực đơn, tìm kiếm nâng cao, thống kê doanh thu, phân quyền và đóng gói bộ cài đặt).

## Cấu trúc thư mục

```text
tlu_coffee/
├── main.py                     # Điểm khởi chạy ứng dụng (TV1)
├── config.py                   # Đọc .env & resource_path() cho PyInstaller (TV1)
├── .env.example                # Mẫu cấu hình kết nối MySQL & VietQR
├── requirements.txt            # Danh sách thư viện Python cần thiết
├── database/                   # Kết nối DB, schema & dữ liệu mẫu (TV1)
├── repositories/               # Tầng truy vấn SQL (CRUD & thống kê)
├── services/                   # Tầng nghiệp vụ, Auth, gọi API & xuất báo cáo
├── ui/                         # Giao diện đăng nhập, khung chính & các views
├── assets/                     # Hình ảnh món ăn, icon & logo
├── installer/                  # Cấu hình PyInstaller (.spec) & Inno Setup (.iss)
├── tests/                      # Tài liệu test cases & kiểm thử (TV3)
└── docs/                       # Tài liệu hướng dẫn Step-by-Step
```

## Cài đặt nhanh

1. Tạo môi trường ảo và kích hoạt:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```
2. Cài đặt thư viện:
   ```bash
   pip install -r requirements.txt
   ```
3. Sao chép `.env.example` thành `.env` và điền thông tin MySQL.
4. Import `database/schema.sql` và `database/seed_data.sql` vào MySQL.
5. Chạy ứng dụng:
   ```bash
   python main.py
   ```
