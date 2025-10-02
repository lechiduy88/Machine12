# 🚀 HƯỚNG DẪN CHẠY TRÊN MÁY CÔNG TY

## ✅ Ứng dụng đã sẵn sàng kết nối trực tiếp đến SQL Server!

Vì bạn chạy ứng dụng trên máy công ty (cùng mạng với SQL Server), không cần đồng bộ - dữ liệu sẽ **REAL-TIME** trực tiếp từ SQL Server!

---

## 📋 BƯỚC 1: Thiết lập biến môi trường

### Trên Windows:

#### Cách 1: Tạo file `.env` (Khuyến nghị)

Tạo file `.env` trong thư mục source code với nội dung:

```env
# Database chính của ứng dụng
DATABASE_URL=postgresql://user:password@localhost/dbname
SESSION_SECRET=your-secret-key-here

# Database bên ngoài (SQL Server)
EXTERNAL_DB_SERVER=192.168.20.201
EXTERNAL_DB_NAME=VPIC1_NEW
EXTERNAL_DB_USER=sa
EXTERNAL_DB_PASSWORD=dsc@123
```

#### Cách 2: Set biến môi trường hệ thống

1. Nhấn `Win + R`, gõ `sysdm.cpl`, nhấn Enter
2. Tab "Advanced" → "Environment Variables"
3. Thêm các biến sau (User variables hoặc System variables):
   - `EXTERNAL_DB_SERVER` = `192.168.20.201`
   - `EXTERNAL_DB_NAME` = `VPIC1_NEW`
   - `EXTERNAL_DB_USER` = `sa`
   - `EXTERNAL_DB_PASSWORD` = `dsc@123`
4. Click OK, khởi động lại Command Prompt

#### Cách 3: Set tạm thời trong Command Prompt

```cmd
set EXTERNAL_DB_SERVER=192.168.20.201
set EXTERNAL_DB_NAME=VPIC1_NEW
set EXTERNAL_DB_USER=sa
set EXTERNAL_DB_PASSWORD=dsc@123
```

### Trên Linux/Mac:

Thêm vào file `~/.bashrc` hoặc `~/.zshrc`:

```bash
export EXTERNAL_DB_SERVER=192.168.20.201
export EXTERNAL_DB_NAME=VPIC1_NEW
export EXTERNAL_DB_USER=sa
export EXTERNAL_DB_PASSWORD=dsc@123
```

Sau đó chạy: `source ~/.bashrc`

---

## 📋 BƯỚC 2: Cài đặt thư viện (nếu chưa có)

```bash
pip install pymssql
```

---

## 📋 BƯỚC 3: Chạy ứng dụng

### Với Flask development server:

```bash
python main.py
```

### Với Gunicorn (production):

```bash
gunicorn --bind 0.0.0.0:5000 main:app
```

---

## 📋 BƯỚC 4: Sử dụng tính năng

1. Mở trình duyệt, truy cập: `http://localhost:5000`

2. Đăng nhập vào hệ thống

3. Vào trang **"Quản lý Tổng hợp"** (Comprehensive Management)

4. Cuộn xuống phần **"Chọn thiết bị áp dụng"**

5. Click nút **"Chọn từ database bên ngoài"**

6. **Dữ liệu sẽ hiển thị trực tiếp từ SQL Server!** 🎉

---

## 💡 ƯU ĐIỂM CỦA CÁCH NÀY:

- ✅ **Real-time**: Dữ liệu luôn mới nhất, không cần đồng bộ
- ✅ **Đơn giản**: Không cần script phức tạp
- ✅ **Tự động**: Mỗi lần click là lấy dữ liệu mới
- ✅ **An toàn**: Thông tin đăng nhập được bảo vệ trong biến môi trường

---

## 🔍 KIỂM TRA KẾT NỐI

Để test xem kết nối có hoạt động không:

```bash
python -c "import pymssql; conn = pymssql.connect('192.168.20.201', 'sa', 'dsc@123', 'VPIC1_NEW'); print('✅ Kết nối thành công!'); conn.close()"
```

Nếu thấy "✅ Kết nối thành công!" là OK!

---

## ❓ XỬ LÝ LỖI

### Lỗi: "Module 'pymssql' not found"
```bash
pip install pymssql
```

### Lỗi: "Connection timeout"
- Kiểm tra SQL Server có đang chạy không
- Kiểm tra firewall có chặn port 1433 không
- Ping thử: `ping 192.168.20.201`

### Lỗi: "Login failed"
- Kiểm tra username/password
- Kiểm tra SQL Server có bật SQL Authentication không

### Lỗi: "Invalid object name 'ASTMB'"
- Kiểm tra tên bảng và database có đúng không
- Kiểm tra user 'sa' có quyền truy cập bảng ASTMB không

---

## 🎯 TỔNG KẾT

**Không cần đồng bộ gì cả!** 

Chỉ cần:
1. Set biến môi trường
2. Chạy ứng dụng trên máy công ty
3. Sử dụng tính năng "Chọn từ database bên ngoài"

Dữ liệu sẽ tự động lấy trực tiếp từ SQL Server mỗi khi bạn cần!
