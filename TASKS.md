# Checklist HW05

## Phạm vi và môi trường

- [ ] Xác nhận deadline, giới hạn tệp trên Moodle và đối chiếu slide môn học.
- [x] Dùng workflow đặt hàng và xác nhận orderId mới trong lịch sử, đủ ba nhóm API.
- [x] Đối chiếu với luồng search và checkout của Phúc Hoàng. [Căn cứ](docs/references.md)
- [ ] Chốt phạm vi với cả nhóm, lưu phản hồi cross-review.
- [x] Ghim EShop commit, chạy backend riêng, kiểm Node, Java và JMeter. Sửa native SQLite và dùng Java 21.
- [x] Chuẩn bị 384 tài khoản tổng hợp, xử lý identity theo VU và reset bằng restart. [CSV và cách chạy](data/README.md)

## Task 1

- [x] Ghi từng bước Codex thiết kế, chọn tham số và chuẩn bị fixture. Đối chiếu hai lần smoke lỗi rồi chạy thành công 1194 request qua sáu sampler.
- [x] Sinh ba JMX chung workflow, đúng tên và ba loại listener. Commit riêng từng plan.
- [x] Đo Load, Stress, Spike và kiểm JTL khớp số mẫu, số lỗi với dashboard.
- [x] Đo endurance 96 VU, giữ cửa sổ plateau 12 phút, đối chiếu p95 và tài nguyên theo thời gian.
- [x] Tái hiện và xác minh reset lockout ngoài workload trên tài khoản thử. Đối chiếu issue đã có #280.
- [x] Thu CPU, RAM theo PID, lập bảng phần cứng, chụp Playwright khi các process đang chạy và chụp bản xem dữ liệu DxDiag. [Bằng chứng](evidence/README.md)
- [x] Đối chiếu hostname với đầu ra terminal HW04 của sinh viên.
- [ ] Sinh viên tự review ba plan, tham số và kết quả, ghi chỉnh sửa hoặc căn cứ chấp nhận.
- [ ] Quay demo thật ít nhất 6 phút, tiếng Việt, JMeter và màn hình tài nguyên cùng khung. Đăng YouTube Unlisted và thêm link.

## Task 2

- [x] Dùng Codex phân tích raw JTL và dashboard. Kiểm độc lập số mẫu, p95, tỷ lệ lỗi, RPS và phạm vi percentile.
- [x] Giữ nhận định AI và giải thích lỗi nhãn `pct1ResTime`, phạm vi cửa sổ và vai trò của p95 theo pha.
- [x] Đánh giá bốn đề xuất tối ưu theo mã và tài liệu của SUT. [Đối chiếu](ai-audit/AI-Analysis-Review.md)
- [ ] Sinh viên tự đọc lại raw log, chỉnh phần nhận xét và viết AI Critique 200 đến 300 từ của mình.

## Task 3 và Agent Skill

- [x] Đề xuất pipeline theo dõi commit, trigger, cặp baseline/candidate, p95 và xử lý nhiễu.
- [x] Viết Agent Skill dùng lại và kiểm cú pháp. Ghi worked example từ smoke thật.
- [ ] Quay đoạn demo sử dụng skill cho một nhóm endpoint hoàn chỉnh. Có thể gộp trong video Task 1 và ghi mốc thời gian.

## Hồ sơ và nộp bài

- [x] Công khai JMX, CSV, runner và skill. Commit theo bước, xuất Git log.
- [x] Có báo cáo, AI Audit, prompt log, bản nháp AI Critique và ba mẫu tiếng Việt. Đã xuất sáu PDF review và đóng gói ZIP review có JTL kiểm SHA256.
- [ ] Rà điền, xác nhận phần sinh viên trong AI Audit, chốt cấp AI và ký các biểu mẫu.
- [ ] Điền điểm tự chấm, link video và dùng PDF đã rà. Nén lại thành `23120262_HW05_AI_Performance_<SelfAssessedGrade>.zip`.
- [ ] Giải nén và kiểm đủ hồ sơ. Nộp Moodle theo hạn hiển thị và chuẩn bị vấn đáp 5 đến 7 phút.
