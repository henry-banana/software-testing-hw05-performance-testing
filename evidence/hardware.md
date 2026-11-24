# Phần cứng của lượt đo

Thông số thu bằng Windows CIM từ máy chạy thử ngày 24/11/2026.

| Thuộc tính | Quan sát |
| --- | --- |
| Hostname | TDTHOA |
| CPU | 12th Gen Intel Core i5-12500H, 12 core, 16 logical processor |
| RAM lắp trên máy | 16 GiB |
| RAM vật lý hệ điều hành nhận | 16.891.633.664 byte, khoảng 15,73 GiB |
| Hệ điều hành | Windows 11 Home Single Language, build 26300 |
| Backend | Node.js 24.16.0, Express và SQLite |
| Load generator | Apache JMeter 5.6.3, Temurin 21.0.10 |
| Resource collector | psutil 7.2.2, lấy mẫu khoảng 1 giây |

Backend và Java chạy trên cùng máy, kết nối loopback. Mỗi thư mục kết quả có CSV tài nguyên của hai process và PID. [Ảnh Playwright từ dữ liệu DxDiag](dxdiag-playwright.png), [Trường dữ liệu DxDiag đã chọn](dxdiag-system.json)

Đầu ra `hostname` trong terminal HW04 do sinh viên gửi là `tdthoa`. Giá trị này khớp `TDTHOA` trong DxDiag HW05 khi so không phân biệt hoa thường.
