# CSC13003 HW05 Performance Testing

Bài cá nhân MSSV 23120262. Test backend EShop trên commit `de0f48f5` bằng Apache JMeter 5.6.3. Cùng một workflow cho ba plan gồm đăng nhập, đọc danh sách và chi tiết sản phẩm, thêm giỏ, checkout và xác nhận đơn mới trong lịch sử.

[Repo công khai chứa JMX và CSV](https://github.com/henry-banana/software-testing-hw05-performance-testing), [Tracker của nhóm](https://github.com/tkob-team/eshop-sut/issues)

## Tóm tắt kiểm thử

| Mục | Kết quả để review |
| --- | --- |
| Phạm vi | Auth-heavy, read-heavy và transactional trong cùng workflow |
| Load, Stress, Spike | 8622, 87602 và 23026 request. Cả ba có 0 lỗi HTTP hoặc assertion |
| Stress | 96 VU đạt ngưỡng cả hai lượt. 192 VU đạt 709,68 request/s và p95 endpoint cao nhất 226 ms trong run01, nhưng vượt ngưỡng trong run02. 384 VU vượt ngưỡng cả hai lượt |
| Spike | Run01 ở 128 VU đạt 671,89 request/s và p95 gộp 60 ms. Run02 vượt ngưỡng ở đỉnh. Sau khi hạ tải, p95 gộp về 13 ms và 11 ms |
| Endurance | 96 VU trong 12 phút. Trung bình 452,26 request/s, 0 lỗi, p95 gộp 139 ms, Node đỉnh 202,30 MiB. Phút cuối 391 request/s |
| Issue | Một lỗi lockout đã có hồ sơ. 0 issue mới. [Hồ sơ lỗi](bugs/bug-reports.md) |
| Video demo | Cần link YouTube Unlisted, video có giọng tiếng Việt của sinh viên. [Kịch bản](docs/demo-video.md) |

[Hướng dẫn chạy](docs/test-workflow.md), [JMX](test-plans/README.md), [CSV](data/workflow.csv), [JTL và HTML](results/README.md), [Ảnh và tài nguyên](evidence/README.md)

## Hồ sơ

- [Báo cáo chính](23120262_Report.md)
- [AI Audit và ba biểu mẫu](ai-audit/AI-Audit-Report.md), [Prompt log](ai-audit/AI-LOG.md), [AI Critique](ai-audit/AI-Critique.md)
- [Đề xuất Continuous Performance Testing](docs/continuous-performance-testing.md), [Agent Skill](.agents/skills/api-performance-testing/SKILL.md)
- [Git commit log](git-commit-log.txt)

Các lượt chạy trong bản này do Codex CLI thực hiện trên máy cục bộ. Sinh viên cần đối chiếu kết quả, ký biểu mẫu, điền điểm tự chấm và thêm video trước khi nộp.

## Tự đánh giá

| Tiêu chí | Tối đa | Điểm tự chấm | Căn cứ |
| --- | ---: | ---: | --- |
| Load | 30 | | JMX, CSV, JTL, HTML, tài nguyên, ảnh Playwright |
| Stress | 20 | | Năm bậc tải, ngưỡng theo cửa sổ và bằng chứng |
| Spike | 20 | | Pha nền, đỉnh, hồi phục và bằng chứng |
| Phân tích AI và kiểm log gốc | 10 | | Đối chiếu JTL và đề xuất tối ưu, sinh viên cần review |
| Đề xuất Continuous Performance Testing | 10 | | Lưu đồ và đánh đổi |
| Agent Skill | 10 | | Skill và worked example, video cần bổ sung |
| Tổng | 100 | | Điểm do sinh viên xác nhận |
