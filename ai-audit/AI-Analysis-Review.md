# Đối chiếu phân tích AI với JTL

Bảng này là kiểm tra kỹ thuật bằng Codex và script độc lập. Sinh viên cần chạy lại, đối chiếu và ghi nhận xét của mình.

| Điểm đã kiểm | Giá trị đúng từ log gốc | Vì sao phát sinh chênh lệch |
| --- | --- | --- |
| Codex đặt nhãn `DashboardP95` cho `pct1ResTime` | Load toàn lượt có 8622 mẫu. Hạng 8191 theo nearest rank cho **11 ms** ở dòng CSV 5064. Hạng p90 là 7760 và giá trị 9 ms ở dòng 2082. [Load JTL](../results/load/20261124-run01/load.jtl) | JMeter mặc định `pct1` là 90 và `pct2` là 95. Việc đoán ý nghĩa từ tên trường dẫn đến nhãn sai. |
| Dùng p95 của dashboard như p95 toàn JTL Stress sẽ tạo kết luận sai về phạm vi số đo | 87602 mẫu cho p95 **813 ms** ở hạng 83222, dòng CSV 73544. Riêng 20000 dòng cuối cho p95 nearest rank 1496 ms. Dashboard báo `pct2ResTime` 1496,95 ms. [Stress JTL](../results/stress/20261124-run01/stress.jtl) | Dashboard mặc định dùng cửa sổ trượt 20000 mẫu và công thức percentile khác. Phần đuôi Stress có tải cao nên p95 tại đó khác toàn lượt. |
| Dùng p95 cả Spike để kết luận hồi phục | Hồi phục giây 62 đến 95 có p95 **13 ms**, 92,36 request/s. Đỉnh ở giây 35 đến 54 có p95 **60 ms**. P95 toàn lượt là 57 ms, hạng 21875, dòng CSV 9662. [Spike JTL](../results/spike/20261124-run01/spike.jtl) | P95 tổng gộp các pha. Khi mục tiêu là hồi phục, cần so cửa sổ tải nền và cửa sổ đã hạ tải. |

Cách tính. Đọc `elapsed`, sắp theo thời gian đáp ứng tăng dần và dùng hạng `ceil(0.95*n)`. Khi chọn pha, lọc mẫu theo `timeStamp + elapsed` trong cửa sổ nửa mở. Script xác nhận số mẫu và số lỗi của sáu sampler trùng dashboard. [Cấu hình percentile của JMeter](https://jmeter.apache.org/usermanual/generating-dashboard.html)

## Đánh giá đề xuất tối ưu

| Đề xuất AI | Đánh giá | Căn cứ và phép kiểm kế tiếp |
| --- | --- | --- |
| Index SQLite theo `orders(user_id, id)` | Khả thi | API lịch sử dùng `WHERE user_id = ? ORDER BY id DESC`. Schema seed chỉ có khóa chính theo ID. Kiểm bằng `EXPLAIN QUERY PLAN` trước và sau trên bản thử. Đo p95 lịch sử và chi phí ghi checkout. [API](https://github.com/tkob-team/eshop-sut/blob/de0f48f5b40939692e7029943295d44788f617ea/backend/server.js#L311-L319), [Schema](https://github.com/tkob-team/eshop-sut/blob/de0f48f5b40939692e7029943295d44788f617ea/backend/database.js) |
| SQLite WAL | Khả thi để thử | SQLite hỗ trợ WAL. EShop đang dùng một đối tượng kết nối, nên lợi ích concurrency cần đo và kiểm chi phí checkpoint. So cùng fixture và thời lượng. [SQLite WAL](https://sqlite.org/wal.html) |
| Bật PostgreSQL connection pool trong cấu hình hiện tại | Hallucinated nếu xem là cách bật sẵn | Backend dùng `sqlite3.Database`, không có client PostgreSQL hay cấu hình pool đó. [Kết nối hiện tại](https://github.com/tkob-team/eshop-sut/blob/de0f48f5b40939692e7029943295d44788f617ea/backend/database.js#L1-L14) |
| Phân trang lịch sử và xử lý vòng đời giỏ | Khả thi khi thống nhất thay đổi | API hiện trả cả lịch sử của user. Giỏ in-memory giữ item sau checkout. Kiểm tương thích UI, tình huống thanh toán lỗi và xác nhận lịch sử page đầu. [Issue giỏ còn sau checkout](https://github.com/tkob-team/eshop-sut/issues/12) |

## Sinh viên xác nhận

Đối chiếu lại ít nhất một hạng p95, một cửa sổ và một đề xuất tối ưu trên SUT. Điền kết quả kiểm, điều chỉnh nếu có và nhận xét của sinh viên.
