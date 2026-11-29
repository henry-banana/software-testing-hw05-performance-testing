# CSC13003 HW05 Performance Testing

Bài cá nhân MSSV 23120262. Backend EShop được kiểm trên commit `de0f48f5b40939692e7029943295d44788f617ea` bằng Apache JMeter 5.6.3 và Java 21. Ba plan dùng cùng một workflow gồm login, product list, product detail, add-to-cart, checkout và xác nhận `orderId` mới trong lịch sử.

[Public repository](https://github.com/henry-banana/software-testing-hw05-performance-testing), [EShop tracker](https://github.com/tkob-team/eshop-sut/issues)

## Test summary

| Mục | Kết quả đã kiểm |
| --- | --- |
| Phạm vi | Auth-heavy, read-heavy và transactional trong cùng workflow |
| Load run01 | 8.622 request, 0 lỗi, 88,12 request/s toàn lượt, p95 toàn JTL 11 ms |
| Stress run01 | 87.602 request, 0 lỗi. 192 VU đạt ngưỡng trong run01, 384 VU vượt ngưỡng latency |
| Stress lặp lại | 96 VU đạt ngưỡng ở cả hai lượt. 192 VU vượt ngưỡng trong run02 |
| Spike run01 | 23.026 request, 0 lỗi. Pha 128 VU đạt 671,89 request/s và p95 gộp 60 ms |
| Spike lặp lại | Pha đỉnh run02 vượt mục tiêu, sau hạ tải p95 gộp trở về 11 ms |
| Endurance | 96 VU, plateau 12 phút, 325.629 request trong plateau, 452,26 request/s, p95 gộp 139 ms, 0 lỗi |
| Resource ceiling quan sát | Node working set cao nhất 202,30 MiB. Chưa chạm giới hạn bộ nhớ cấu hình |
| Issue | Tái hiện FR-02 và đối chiếu issue #280. Không mở issue mới |
| Evidence | Playwright screenshots ghép console JMeter thật với CPU và RAM đọc theo PID |
| Video | Chờ sinh viên thêm link YouTube Unlisted và timestamp |

[Runbook](docs/test-workflow.md), [JMX](test-plans/README.md), [CSV](data/workflow.csv), [JTL và HTML](results/README.md), [Evidence](evidence/README.md)

## Hồ sơ

- [Báo cáo chính](23120262_Report.md)
- [AI Audit Report](ai-audit/AI-Audit-Report.md)
- [AI interaction log](ai-audit/AI-LOG.md)
- [AI Critique](ai-audit/AI-Critique.md)
- [Continuous Performance Testing](docs/continuous-performance-testing.md)
- [Agent Skill](.agents/skills/api-performance-testing/SKILL.md)
- [Git commit log](git-commit-log.txt)
- [Checklist pre-PDF](TASKS.md)

## Self-assessment đề xuất

| Tiêu chí | Tối đa | Đề xuất | Căn cứ |
| --- | ---: | ---: | --- |
| Load testing | 30 | 30 | JMX đúng tên, CSV, JTL, HTML, Summary Report, metrics và Playwright evidence |
| Stress testing | 20 | 20 | Năm bậc tải, hai lượt đo, ngưỡng theo cửa sổ, raw JTL và Aggregate Report |
| Spike testing | 20 | 20 | Tải nền, đỉnh, recovery, hai lượt đo, raw JTL và View Results Tree |
| AI analysis và misinterpretation hunt | 10 | 10 | Sửa p90/p95, đối chiếu JTL, phân loại optimization và AI Critique |
| Continuous Performance Testing | 10 | 10 | Flow chart, baseline/candidate, regression gate, retry và trade-off |
| Agent Skill | 10 | 10 | Skill, guardrails, worked example và kịch bản demo. Điểm này cần video để hoàn tất evidence |
| Tổng | 100 | 100 | Đề xuất trước review, sinh viên xác nhận trước khi nộp |

## Trạng thái pre-PDF

Tất cả file nguồn được giữ ở Markdown hoặc định dạng gốc để sinh viên review. Chưa xuất PDF và chưa tạo ZIP cuối. Các lượt chạy do Codex CLI điều phối trên máy cục bộ theo yêu cầu của sinh viên. Sinh viên chịu trách nhiệm đọc lại kết luận, hoàn thiện video, xác nhận AI level, ký biểu mẫu và nộp bài.
