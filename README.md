# Hệ Thống Quản Lý Điểm Sinh Viên

Hệ thống web quản lý điểm số, chuyên cần và thông tin học tập của sinh viên.

## Yêu Cầu Hệ Thống

- Python 3.8+
- pip (Python package manager)
- SQLite (đã cài sẵn trong Python)

## Cài Đặt

### 1. Clone/Download Project
```bash
cd quan_ly_diem_sv
```

### 2. Tạo Virtual Environment
```bash
python -m venv venv
```

### 3. Kích Hoạt Virtual Environment

**Windows (PowerShell):**
```bash
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Cài Đặt Dependencies
```bash
pip install -r requirements.txt
```

### 5. Chạy Migrations
```bash
cd student_dbms
python manage.py migrate
```

### 6. Tạo Tài Khoản Admin
```bash
python manage.py createsuperuser
```
Nhập username, email, và password khi được yêu cầu.

### 7. Chạy Server
```bash
python manage.py runserver
```

Server sẽ chạy tại: `http://127.0.0.1:8000`

## Sử Dụng

- **Admin Dashboard**: `http://127.0.0.1:8000/admin/`
  - Đăng nhập bằng tài khoản admin vừa tạo
  - Thêm sinh viên, môn học, điểm

- **Student Dashboard**: `http://127.0.0.1:8000/login/`
  - Sinh viên đăng nhập để xem thông tin

## Chức Năng Chính

### A. Quản Lí Tài Khoản
- ✅ Đăng nhập/đăng xuất
- ✅ Xem thông tin cá nhân
- ✅ Cập nhật email, số điện thoại, địa chỉ

### B. Xem Thông Tin Học Tập
- ✅ Danh sách môn học đăng ký
- ✅ Số tín chỉ
- ✅ Học kì

### C. Xem Điểm
- ✅ Điểm quá trình (bài tập)
- ✅ Điểm giữa kì
- ✅ Điểm cuối kì
- ✅ Điểm trung bình
- ✅ Xếp loại (A, B, C, D, F)
- ✅ Kết quả đậu/rớt

### D. Xem Chuyên Cần
- ✅ Lịch sử điểm danh
- ✅ Thống kê: có mặt, vắng, đi trễ, nghỉ có phép

### E. Khiếu Nại/Phản Hồi
- ✅ Gửi yêu cầu phúc khảo
- ✅ Gửi phản hồi
- ✅ Theo dõi trạng thái

## Cấu Trúc Thư Mục

```
student_dbms/
├── core/                      # Ứng dụng chính
│   ├── models.py             # Mô hình dữ liệu
│   ├── views.py              # Xử lý request
│   ├── urls.py               # Định tuyến URL
│   ├── admin.py              # Cấu hình Admin
│   └── migrations/           # Migrations cơ sở dữ liệu
├── student_dbms/             # Cấu hình Django
│   ├── settings.py           # Cài đặt chính
│   ├── urls.py               # URL chính
│   └── wsgi.py               # WSGI
├── templates/                # HTML templates
│   ├── login.html
│   ├── dashboard.html
│   ├── profile.html
│   ├── grades.html
│   ├── courses.html
│   ├── attendance.html
│   ├── complaints.html
│   └── error.html
├── db.sqlite3                # Cơ sở dữ liệu
├── manage.py                 # Django CLI
└── requirements.txt          # Python dependencies
```

## Dữ Liệu Mẫu

### Tạo Dữ Liệu Test (qua Admin)

1. Tạo Sinh Viên:
   - Mã SV: SV001
   - Tên: Nguyễn Văn A
   - Lớp: 22DTHF1
   - Ngành: Công Nghệ Thông Tin

2. Tạo Môn Học:
   - Mã: CS101
   - Tên: Lập Trình Python
   - Tín Chỉ: 3

3. Tạo Enrollment:
   - Sinh viên: Nguyễn Văn A
   - Môn học: Lập Trình Python
   - Học kì: HK1/2024

4. Tạo Điểm:
   - Điểm BT: 8.5
   - Điểm GK: 7.5
   - Điểm CK: 8.0

5. Tạo Tài Khoản Cho Sinh Viên:
   - Vào Django Admin > Users
   - Tạo user mới
   - Về Students, link user với sinh viên

## Troubleshooting

### Lỗi: "No module named 'django'"
```bash
pip install -r requirements.txt
```

### Lỗi: "Table does not exist"
```bash
python manage.py migrate
```

### Reset Database
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## Hỗ Trợ

Nếu gặp lỗi, kiểm tra:
1. Virtual environment được kích hoạt?
2. Cài đặt requirements.txt?
3. Chạy migrations?
4. Port 8000 có sẵn?

## License

MIT License
