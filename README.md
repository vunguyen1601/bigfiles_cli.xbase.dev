# Công cụ Kiểm tra Dung lượng Disk

Bộ công cụ để quét và phân tích dung lượng file/thư mục trên máy tính, sắp xếp từ lớn đến nhỏ.

## Tính năng chính

- Quét và phân tích dung lượng file/thư mục
- Sắp xếp kết quả từ lớn đến nhỏ
- Hỗ trợ độ sâu quét tùy chỉnh
- Lọc theo kích thước tối thiểu
- Hiển thị progress bar và thư mục đang quét (Python version)
- Giới hạn số lượng kết quả hiển thị
- Xuất kết quả ra file
- Xử lý lỗi quyền truy cập tự động
- Hiển thị dung lượng ở định dạng dễ đọc (KB, MB, GB, TB)

## Hai phiên bản công cụ

### 1. check_disk_usage.py (Python - Khuyến nghị)

Phiên bản Python với giao diện trực quan hơn, có progress bar và theo dõi tiến trình real-time.

**Yêu cầu:**
- Python 3.6+
- Không cần thư viện bên ngoài (sử dụng thư viện chuẩn)

**Tính năng đặc biệt:**
- Hiển thị spinner animation
- Hiển thị thư mục đang quét
- Đếm số mục đã quét
- Hiển thị tổng dung lượng đã quét
- Giao diện thân thiện hơn

### 2. check_disk_usage.sh (Bash - Nhanh và đơn giản)

Phiên bản Bash script nhẹ, không cần cài đặt gì thêm.

**Yêu cầu:**
- Bash shell
- Lệnh `du` (có sẵn trên Linux/macOS)

**Ưu điểm:**
- Nhanh hơn cho các thư mục lớn
- Không cần Python
- Sử dụng lệnh `du` tối ưu của hệ thống

## Hướng dẫn sử dụng

### Python Script

#### Cú pháp cơ bản
```bash
python3 check_disk_usage.py [PATH] [OPTIONS]
```

#### Các tham số

| Tham số | Mô tả | Mặc định |
|---------|-------|----------|
| `PATH` | Đường dẫn thư mục cần quét | `/` |
| `--depth N` | Độ sâu quét (số cấp thư mục) | `1` |
| `--min-size SIZE` | Kích thước tối thiểu (vd: 100MB, 1GB) | `0` |
| `--limit N` | Số lượng kết quả tối đa | `50` |
| `--output FILE` hoặc `-o FILE` | Lưu kết quả vào file | - |

#### Ví dụ sử dụng

**1. Quét thư mục home:**
```bash
python3 check_disk_usage.py ~/
```

**2. Quét toàn bộ hệ thống (cần sudo):**
```bash
sudo python3 check_disk_usage.py /
```

**3. Quét với độ sâu 3, chỉ hiển thị mục >= 1GB:**
```bash
python3 check_disk_usage.py ~/ --depth 3 --min-size 1GB
```

**4. Hiển thị top 100 mục lớn nhất:**
```bash
python3 check_disk_usage.py ~/ --limit 100
```

**5. Lưu kết quả vào file:**
```bash
python3 check_disk_usage.py ~/ --output disk_report.txt
```

**6. Quét thư mục Downloads, độ sâu 2, >= 100MB, lưu file:**
```bash
python3 check_disk_usage.py ~/Downloads --depth 2 --min-size 100MB --output downloads_report.txt
```

#### Ví dụ output khi chạy

```
Đang quét: /Users/username
Độ sâu: 2
Kích thước tối thiểu: 100.00 MB
--------------------------------------------------------------------------------

⠹ Đang quét: /Users/username/Library/Application Support/Chrome | Đã quét: 1,234 | Tổng: 45.67 GB

✓ Hoàn thành quét!
  Đã quét: 2,456 mục
  Tổng dung lượng: 89.34 GB

Dung lượng      Đường dẫn
--------------------------------------------------------------------------------
15.23 GB        /Users/username/Library
8.45 GB         /Users/username/Downloads
5.67 GB         /Users/username/Documents
2.34 GB         /Users/username/Pictures
--------------------------------------------------------------------------------
Tổng số mục: 4
```

### Bash Script

#### Cú pháp cơ bản
```bash
./check_disk_usage.sh [OPTIONS] [PATH]
```

#### Các tham số

| Tham số | Mô tả | Mặc định |
|---------|-------|----------|
| `PATH` | Đường dẫn thư mục cần quét | `/` |
| `-d, --depth N` | Độ sâu quét | `1` |
| `-n, --limit N` | Số lượng kết quả | `50` |
| `-m, --min-size SIZE` | Kích thước tối thiểu (vd: 100M, 1G) | - |
| `-o, --output FILE` | Lưu kết quả vào file | - |
| `-h, --help` | Hiển thị trợ giúp | - |

#### Ví dụ sử dụng

**1. Quét thư mục home:**
```bash
./check_disk_usage.sh ~/
```

**2. Quét root với độ sâu 2, hiển thị 100 kết quả:**
```bash
sudo ./check_disk_usage.sh / -d 2 -n 100
```

**3. Chỉ hiển thị mục >= 100MB:**
```bash
./check_disk_usage.sh ~/ -m 100M
```

**4. Lưu kết quả vào file:**
```bash
./check_disk_usage.sh ~/ -o results.txt
```

**5. Quét thư mục Documents, độ sâu 3:**
```bash
./check_disk_usage.sh ~/Documents -d 3 -n 20
```

## So sánh hai phiên bản

| Tính năng | Python | Bash |
|-----------|--------|------|
| Progress bar | ✅ | ❌ |
| Hiển thị thư mục đang quét | ✅ | ❌ |
| Đếm số mục đã quét | ✅ | ❌ |
| Tốc độ | Trung bình | Nhanh |
| Yêu cầu cài đặt | Python 3.6+ | Chỉ cần Bash |
| Cross-platform | ✅ | Linux/macOS |
| Độ chính xác | Cao | Cao |

## Giải thích đơn vị kích thước

- `B` - Bytes
- `KB` - Kilobytes (1,024 bytes)
- `MB` - Megabytes (1,024 KB)
- `GB` - Gigabytes (1,024 MB)
- `TB` - Terabytes (1,024 GB)

Khi sử dụng `--min-size`, bạn có thể dùng các đơn vị:
- Python: `100MB`, `1GB`, `500KB`, `2TB`
- Bash: `100M`, `1G`, `500K`, `2T`

## Tips và Best Practices

### 1. Độ sâu quét (depth)

- **depth=1**: Chỉ quét các file/thư mục trực tiếp trong thư mục gốc (nhanh)
- **depth=2**: Quét thêm 1 cấp con (khuyến nghị cho thư mục user)
- **depth=3+**: Quét sâu hơn (chậm hơn nhưng chi tiết)

### 2. Khi nào dùng sudo?

Cần sudo khi:
- Quét từ root (`/`)
- Quét thư mục hệ thống (`/usr`, `/var`, `/etc`)
- Gặp lỗi "Permission denied"

Không cần sudo khi:
- Quét thư mục home của bạn (`~/`)
- Quét thư mục bạn có quyền truy cập

### 3. Tối ưu hiệu suất

**Cho kết quả nhanh:**
```bash
# Sử dụng bash script với depth=1
./check_disk_usage.sh ~/ -d 1 -n 20
```

**Cho phân tích chi tiết:**
```bash
# Sử dụng python với depth cao hơn
python3 check_disk_usage.py ~/ --depth 3 --min-size 100MB
```

### 4. Tìm các thư mục lớn nhất

```bash
# Top 10 thư mục lớn nhất trong home
python3 check_disk_usage.py ~/ --depth 2 --limit 10

# Tìm mục >= 1GB để dọn dẹp
python3 check_disk_usage.py ~/ --depth 3 --min-size 1GB
```

### 5. Lưu báo cáo định kỳ

```bash
# Tạo báo cáo hàng tuần
python3 check_disk_usage.py ~/ --depth 2 --output "disk_report_$(date +%Y%m%d).txt"
```

## Xử lý lỗi thường gặp

### 1. Permission denied
```bash
# Giải pháp: Dùng sudo
sudo python3 check_disk_usage.py /
```

### 2. Command not found
```bash
# Đảm bảo file có quyền thực thi
chmod +x check_disk_usage.sh

# Hoặc chạy trực tiếp với bash/python
bash check_disk_usage.sh ~/
python3 check_disk_usage.py ~/
```

### 3. Python not found
```bash
# Thử các lệnh sau
python check_disk_usage.py ~/
python3 check_disk_usage.py ~/

# Hoặc sử dụng bash script
./check_disk_usage.sh ~/
```

## Các use case thực tế

### 1. Dọn dẹp disk đầy
```bash
# Tìm các thư mục lớn nhất để xem xét xóa
python3 check_disk_usage.py ~/ --depth 3 --min-size 500MB --limit 20
```

### 2. Phân tích dung lượng project
```bash
# Kiểm tra thư mục node_modules, build artifacts
python3 check_disk_usage.py ~/projects --depth 2 --min-size 100MB
```

### 3. Audit hệ thống
```bash
# Tạo báo cáo toàn bộ hệ thống
sudo python3 check_disk_usage.py / --depth 2 --limit 100 --output system_audit.txt
```

### 4. Tìm file cache lớn
```bash
# Quét thư mục Library (macOS) hoặc .cache (Linux)
python3 check_disk_usage.py ~/Library --depth 3 --min-size 100MB
python3 check_disk_usage.py ~/.cache --depth 2 --min-size 50MB
```

## Lưu ý bảo mật

- Luôn xem xét trước khi xóa file/thư mục
- Sử dụng sudo một cách có trách nhiệm
- Không xóa các thư mục hệ thống mà bạn không hiểu rõ
- Backup dữ liệu quan trọng trước khi dọn dẹp

## License

MIT License - Tự do sử dụng và chỉnh sửa

## Đóng góp

Nếu bạn muốn cải thiện công cụ, vui lòng tạo pull request hoặc báo cáo issues.

---

**Cập nhật lần cuối:** 2026-02-25