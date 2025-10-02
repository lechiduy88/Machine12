# 📘 Hướng Dẫn Cài Đặt Hệ Thống Kiểm Tra Bảo Dưỡng Thiết Bị Trên Máy Local

## 📋 Yêu Cầu Hệ Thống

### Phần mềm cần thiết:
- **Python 3.11** trở lên
- **PostgreSQL 12** trở lên (hoặc bất kỳ database tương thích SQLAlchemy)
- **pip** (Python package manager)
- **git** (để clone source code)

---

## 🚀 Bước 1: Cài Đặt Python và PostgreSQL

### Trên Windows:

#### Cài đặt Python:
1. Tải Python từ [python.org](https://www.python.org/downloads/)
2. Chạy file cài đặt, **nhớ tick** "Add Python to PATH"
3. Kiểm tra cài đặt:
   ```cmd
   python --version
   pip --version
   ```

#### Cài đặt PostgreSQL:
1. Tải PostgreSQL từ [postgresql.org](https://www.postgresql.org/download/windows/)
2. Trong quá trình cài đặt, ghi nhớ:
   - Port: `5432` (mặc định)
   - Username: `postgres`
   - Password: (tự chọn, ví dụ: `postgres123`)
3. Kiểm tra PostgreSQL đã chạy trong Services

### Trên macOS:

```bash
# Cài đặt Homebrew (nếu chưa có)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Cài đặt Python
brew install python@3.11

# Cài đặt PostgreSQL
brew install postgresql@14
brew services start postgresql@14
```

### Trên Linux (Ubuntu/Debian):

```bash
# Cài đặt Python
sudo apt update
sudo apt install python3.11 python3-pip

# Cài đặt PostgreSQL
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

---

## 📦 Bước 2: Tải Source Code

```bash
# Clone repository (hoặc tải file ZIP và giải nén)
git clone <repository-url>
cd <project-folder>

# Hoặc nếu đã có source code
cd /path/to/project
```

---

## 🗄️ Bước 3: Tạo Database

### Trên Windows:

```cmd
# Mở Command Prompt hoặc PowerShell
# Đăng nhập vào PostgreSQL
psql -U postgres

# Trong PostgreSQL console, tạo database:
CREATE DATABASE equipment_maintenance;
\q
```

### Trên macOS/Linux:

```bash
# Tạo database
sudo -u postgres createdb equipment_maintenance

# Hoặc đăng nhập PostgreSQL và tạo:
sudo -u postgres psql
CREATE DATABASE equipment_maintenance;
\q
```

---

## ⚙️ Bước 4: Cấu Hình Biến Môi Trường

### Tạo file `.env` trong thư mục source code:

```env
# Database Configuration
DATABASE_URL=postgresql://postgres:postgres123@localhost:5432/equipment_maintenance

# Session Secret (tạo một chuỗi ngẫu nhiên bất kỳ)
SESSION_SECRET=your-secret-key-here-change-this-to-random-string

# External Database (nếu có kết nối SQL Server - tùy chọn)
# EXTERNAL_DB_SERVER=192.168.20.201
# EXTERNAL_DB_NAME=VPIC1_NEW
# EXTERNAL_DB_USER=sa
# EXTERNAL_DB_PASSWORD=dsc@123
```

**Lưu ý:** Thay đổi các giá trị sau cho phù hợp:
- `postgres123`: Thay bằng mật khẩu PostgreSQL của bạn
- `localhost:5432`: Thay bằng host và port của PostgreSQL (nếu khác)
- `equipment_maintenance`: Tên database bạn đã tạo
- `your-secret-key-here-change-this-to-random-string`: Tạo chuỗi ngẫu nhiên dài (ví dụ: `abcd1234xyz567890`)

---

## 📚 Bước 5: Cài Đặt Dependencies

### Sử dụng uv (khuyến nghị - nhanh hơn):

```bash
# Cài đặt uv
pip install uv

# Cài đặt dependencies từ pyproject.toml
uv sync
```

### Sử dụng pip truyền thống:

```bash
# Cài đặt các thư viện cần thiết
pip install flask>=3.1.2
pip install flask-sqlalchemy>=3.1.1
pip install flask-login>=0.6.3
pip install flask-wtf>=1.2.2
pip install gunicorn>=23.0.0
pip install psycopg2-binary>=2.9.10
pip install email-validator>=2.3.0
pip install openpyxl>=3.1.5
pip install python-dotenv>=1.1.1
pip install pytz>=2025.2
pip install qrcode[pil]>=8.2
pip install pymssql>=2.3.7
pip install pyodbc>=5.2.0
pip install pymysql>=1.1.2
```

---

## 🌱 Bước 6: Khởi Tạo Database Với Dữ Liệu Mẫu

```bash
# Chạy script khởi tạo
python init_sample_data.py
```

Script này sẽ tạo:
- 3 bộ phận (Xưởng A, Xưởng B, Phòng Kỹ Thuật)
- 4 tài khoản người dùng
- 3 loại máy (CNC, Máy ép, Máy hàn)
- 3 thiết bị mẫu
- 10 tiêu chí kiểm tra

---

## 🎯 Bước 7: Chạy Ứng Dụng

### Development Mode (để phát triển):

```bash
# Chạy Flask development server
python main.py

# Hoặc với Flask CLI
flask run --host=0.0.0.0 --port=5000
```

### Production Mode (để triển khai thực tế):

```bash
# Chạy với Gunicorn (Linux/macOS)
gunicorn --bind 0.0.0.0:5000 --reuse-port --reload main:app

# Chạy với Waitress (Windows)
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 main:app
```

---

## 🌐 Bước 8: Truy Cập Ứng Dụng

Mở trình duyệt và truy cập:
```
http://localhost:5000
```

---

## 🔑 Tài Khoản Đăng Nhập

Sau khi chạy script khởi tạo, bạn có thể đăng nhập bằng các tài khoản sau:

### Tài khoản Admin (toàn quyền):
- **Username:** `admin`
- **Password:** `admin123`

### Tài khoản Người Dùng:
- **Xưởng A:** `user_sx_a` / `123456`
- **Xưởng B:** `user_sx_b` / `123456`
- **Phòng Kỹ Thuật:** `user_kt` / `123456`

---

## 🔧 Khắc Phục Sự Cố

### Lỗi: "Module not found"
```bash
# Đảm bảo đã cài đặt đầy đủ dependencies
pip install -r requirements.txt
# Hoặc
uv sync
```

### Lỗi: "Could not connect to database"
1. Kiểm tra PostgreSQL đã chạy:
   ```bash
   # Windows
   services.msc  # Tìm PostgreSQL service
   
   # Linux/macOS
   sudo systemctl status postgresql
   ```
2. Kiểm tra DATABASE_URL trong file `.env` có đúng không
3. Kiểm tra username/password PostgreSQL

### Lỗi: "Port 5000 already in use"
```bash
# Tìm process đang dùng port 5000
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/macOS
lsof -i :5000
kill -9 <PID>

# Hoặc chạy trên port khác
python main.py --port=5001
```

### Lỗi: "SESSION_SECRET not set"
- Đảm bảo file `.env` đã được tạo và có biến `SESSION_SECRET`

---

## 📝 Cấu Trúc Thư Mục

```
project/
├── main.py                 # File chính khởi động ứng dụng
├── models.py              # Định nghĩa database models
├── database.py            # Cấu hình database
├── init_sample_data.py    # Script khởi tạo dữ liệu mẫu
├── pyproject.toml         # Dependencies configuration
├── .env                   # File cấu hình (tạo thủ công)
├── templates/             # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── index.html
│   └── ...
└── static/                # CSS, JS, images
    └── qrcodes/           # QR codes cho thiết bị
```

---

## 🔄 Cập Nhật Ứng Dụng

Khi có phiên bản mới:

```bash
# Pull code mới
git pull origin main

# Cài đặt dependencies mới (nếu có)
uv sync
# Hoặc
pip install -r requirements.txt

# Chạy lại migration (nếu có thay đổi database)
python init_sample_data.py
```

---

## 📞 Hỗ Trợ

Nếu gặp vấn đề khi cài đặt:
1. Kiểm tra log lỗi chi tiết
2. Đảm bảo đã cài đặt đúng phiên bản Python và PostgreSQL
3. Kiểm tra firewall không chặn port 5000

---

## 🎉 Hoàn Tất!

Bây giờ bạn đã có thể sử dụng hệ thống quản lý kiểm tra bảo dưỡng thiết bị trên máy local của mình!

**Chúc bạn sử dụng hiệu quả!** 🚀
