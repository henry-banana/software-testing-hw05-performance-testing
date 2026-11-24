# Phân tích AI Task 2

Nguồn là ba JTL của lượt `20261124-run01`, các file `statistics.json` từ JMeter và CSV tài nguyên. Phần này ghi phân tích của Codex và các nhận định cần kiểm lại. [Kết quả kiểm từ JTL](AI-Analysis-Review.md)

## Phân tích ban đầu của AI

- Load có 8622 mẫu. Stress có 87602 mẫu và Spike có 23026 mẫu. Ba lượt có 0 mẫu lỗi hoặc assertion lỗi. Load gần 94 request mỗi giây tại plateau. Plateau 192 VU của Stress đạt khoảng 710 request mỗi giây. Khi lên 384 VU, throughput giảm và checkout có đuôi trễ tăng rõ rệt.
- Đề xuất lấy p95 từng endpoint không vượt 250 ms và lỗi không quá 1% để giải thích phép thử. 192 VU là bậc Stress ngắn cao nhất đạt hai tiêu chí. Chọn bậc 96 VU cho phép đo dài vì có dư địa p95. Cần kiểm lại theo từng phút trước khi kết luận về endurance.
- Spike trở về khoảng 92 request mỗi giây ở tải nền và cần xem p95 hồi phục riêng. Dữ liệu tài nguyên cần đọc đồng thời với các cửa sổ request.
- Trong lượt đọc đầu, cột tóm tắt do Codex in từ `statistics.json` mang nhãn `DashboardP95`. Cột lấy `pct1ResTime` và in Load 9 ms, Stress 1193 ms, Spike 47 ms. Nhãn này sai và được kiểm lại từ cấu hình JMeter và từng JTL.

## Tối ưu do AI đề xuất để đánh giá

1. Index SQLite cho truy vấn lịch sử theo `user_id` và thứ tự `id`.
2. Kiểm tra thay đổi journal mode sang WAL trên bản thử.
3. Kiểm tra có thể bật PostgreSQL connection pool trong backend hiện tại hay không.
4. Cân nhắc phân trang lịch sử và vòng đời giỏ sau checkout để giảm dữ liệu tích lũy.
