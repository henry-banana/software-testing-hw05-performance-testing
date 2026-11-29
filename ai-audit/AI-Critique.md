# AI Critique

Đây là bản pre-PDF dựa trên bằng chứng kỹ thuật. Sinh viên cần đọc, chỉnh giọng văn và xác nhận trước khi ký hồ sơ.

Codex hỗ trợ sinh test plan và runner, nhưng hai lượt smoke đầu cho thấy output của AI không thể dùng ngay. Fixture ban đầu ghi giá product ID 5 là 2.500.000, trong khi seed thật là 4.000.000. Sau khi sửa dữ liệu, JMeter vẫn dừng vì Groovy assertion không tương thích với Java 25. Chỉ khi kiểm một lượng tải nhỏ qua đủ sáu request, hai lỗi này mới được phát hiện mà chưa làm hỏng phép đo chính.

AI cũng đọc sai percentile khi gọi `pct1ResTime` là p95. Trên Load, trường đó là p90 9 ms, còn p95 tính bằng nearest rank từ 8.622 sample là 11 ms. Trong Stress, p95 toàn lượt là 813 ms nhưng dashboard trên 20.000 sample cuối báo 1.496,95 ms. Hai số không mâu thuẫn vì dùng phạm vi sample khác nhau. Nếu không ghi rõ cửa sổ, kết luận có thể đúng về số nhưng sai về ý nghĩa.

Một giới hạn khác là AI dễ xem 0 lỗi HTTP như hệ thống đạt yêu cầu. Tại 384 VU, request vẫn thành công nhưng p95 Checkout đạt 1.764 ms và throughput giảm. Đề xuất thêm index cho order history có căn cứ, còn bật PostgreSQL connection pool không phù hợp vì baseline dùng SQLite. Nguyên tắc rút ra là mỗi claim quan trọng phải truy được về code, JTL hoặc một phép đo có thể lặp lại. Optimization chỉ được gọi là cải thiện sau controlled comparison.
