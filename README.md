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
| Issue | FR-02, 1 lỗi đã ghi nhận. HW05 dẫn issue hiện có và kèm bằng chứng riêng của lượt kiểm |
| Evidence | Playwright screenshots ghép console JMeter thật với CPU và RAM đọc theo PID |
| Video | [Demo HW05 trên YouTube](https://youtu.be/ktweJnWoA6o), Unlisted, 6 phút 41 giây. [Workflow của Agent Skill](https://youtu.be/ktweJnWoA6o?t=35) |

[Runbook](docs/test-workflow.md), [JMX](test-plans/README.md), [CSV](data/workflow.csv), [JTL và HTML](results/README.md), [Evidence](evidence/README.md)

## Hồ sơ

- [Báo cáo chính](23120262_Report.md)
- [AI Audit Report](ai-audit/AI-Audit-Report.md)
- [AI interaction log](ai-audit/AI-LOG.md)
- [AI Critique](ai-audit/AI-Critique.md)
- [Continuous Performance Testing](docs/continuous-performance-testing.md)
- [Agent Skill](.agents/skills/api-performance-testing/SKILL.md)
- [Git commit log](git-commit-log.txt)
- [Báo cáo lỗi và bằng chứng FR-02](bugs/bug-reports.md)

## Tự đánh giá

| Tiêu chí | Tối đa | Tự chấm | Căn cứ |
| --- | ---: | ---: | --- |
| Load testing | 30 | 30 | Profile 16 VU, CSV, Summary Report và kết quả lặp. Có lượt Endurance 96 VU trong 12 phút. [Load và Endurance](results/README.md) |
| Stress testing | 20 | 20 | Năm bậc tải, hai lượt đo, p95 theo từng bậc và Aggregate Report. [Stress](23120262_Report.md#25-stress) |
| Spike testing | 20 | 20 | So sánh tải nền, đỉnh và hồi phục qua hai lượt. Có dữ liệu mẫu của View Results Tree. [Spike](23120262_Report.md#26-spike) |
| AI analysis và misinterpretation hunt | 10 | 10 | Đối chiếu percentile với JTL, sửa cách đọc p90/p95 và đánh giá đề xuất tối ưu. [Task 2](23120262_Report.md#3-task-2-ai-analysis-và-misinterpretation-hunt) |
| Continuous Performance Testing | 10 | 10 | Flow chart, baseline và candidate, ngưỡng hồi quy, đo lặp và đánh đổi chi phí. [Đề xuất pipeline](docs/continuous-performance-testing.md) |
| Agent Skill | 10 | 10 | Skill tái sử dụng, worked example và smoke demo qua đủ sáu sampler. [Agent Skill](.agents/skills/api-performance-testing/SKILL.md), [video ở 0:35](https://youtu.be/ktweJnWoA6o?t=35), [raw JTL demo](evidence/agent-skill-demo/smoke.jtl) |
| **Tổng** | **100** | **100** | **Điểm tự đánh giá 100/100** |
