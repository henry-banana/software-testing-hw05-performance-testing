# AI Audit Report - HW05 Performance Testing

| Mục | Thông tin |
| --- | --- |
| Môn | CSC13003 Kiểm chứng Phần mềm |
| Bài tập | HW05-AI Performance Testing |
| Tác giả bài làm | Tống Dương Thái Hòa, 23120262 |
| Phiên đo | 24/11/2026, UTC+07:00 |
| SUT đã đo | EShop, commit `de0f48f5b40939692e7029943295d44788f617ea` |
| Cấp độ AI | Cấp 4, AI hỗ trợ sản xuất theo thỏa thuận sử dụng AI của môn |

## Khai báo sử dụng AI

> I use AI tools for the following tasks.

OpenAI Codex hỗ trợ đọc đề, đối chiếu workflow, tạo fixture và JMX, viết runner, điều phối JMeter CLI, phân tích JTL, ghi hồ sơ lỗi, soạn báo cáo và AI Critique, đề xuất Continuous Performance Testing và viết Agent Skill. Tác giả bài làm giao các đầu việc, chọn Playwright để thu ảnh và xác định cách dùng bằng chứng trong hồ sơ. Đề HW05 yêu cầu các năng lực Bloom-AI G9.2 (Apply), G9.3 (Analyse), G9.4 (Collaborate) và G9.6 (Disrupt). [Nhật ký lời nhắc và đầu ra](AI-LOG.md)

## Tương tác và sản phẩm

AI Log ghi mười lượt với mốc bắt đầu theo giờ Việt Nam, công cụ, yêu cầu và kết quả. Yêu cầu được diễn đạt lại từ lời nhắc thực tế, còn kết quả được tóm tắt kèm bằng chứng.

| Đầu ra | Nguồn tạo | Căn cứ |
| --- | --- | --- |
| Workflow, CSV, JMX, runner và assertion | Codex soạn theo đề và backend đã ghim | [Workflow](../docs/test-workflow.md), [CSV](../data/workflow.csv), [test plans](../test-plans/README.md) |
| Request samples, JTL và HTML dashboard | Apache JMeter 5.6.3 chạy trên Temurin 21.0.10 với EShop chạy bằng Node.js 24.16.0 | [Bảy lượt đo](../results/README.md) |
| Số CPU và RAM | psutil lấy mẫu process Node và Java theo PID | [Evidence index](../evidence/README.md) |
| Ảnh cho bốn profile và thông tin máy | Playwright chụp trang hiển thị console JMeter và mẫu tài nguyên trong lúc chạy. Ảnh phần cứng hiển thị dữ liệu chọn từ DxDiag XML | [Ảnh và dữ liệu nguồn](../evidence/README.md), [phần cứng](../evidence/hardware.md) |
| Phân tích và ngưỡng tải | Codex diễn giải JTL và đối chiếu số tính bằng Python với dashboard và các lượt lặp | [Script phân tích](../scripts/analyze_jtl.py), [báo cáo chính](../23120262_Report.md) |
| Pipeline và Agent Skill | Codex soạn flow chart, quy tắc regression, trade-off và worked example | [Đề xuất pipeline](../docs/continuous-performance-testing.md), [Agent Skill](../.agents/skills/api-performance-testing/SKILL.md) |
| Hồ sơ AI | Codex tổng hợp yêu cầu, kết quả và sai lệch kỹ thuật từ nhật ký làm việc và dữ liệu đo | [AI Log](AI-LOG.md), [AI Critique](AI-Critique.md), [Git log](../git-commit-log.txt) |

## Sai lệch đã phát hiện và cách sửa

| Đầu ra hoặc nhận định ban đầu | Bằng chứng và kết quả sửa |
| --- | --- |
| Giá fixture product ID 5 là 2.500.000 | Seed trả 4.000.000. Codex cập nhật fixture rồi chạy lại smoke. [Báo cáo chính](../23120262_Report.md) |
| Kiểm `jmeter -v` đủ để chọn runtime | Groovy assertion lỗi trên Java 25. JMeter chạy đủ sáu sampler với Java 21. Smoke cuối có 1.194 sample, 0 lỗi. [Runbook](../docs/test-workflow.md) |
| `pct1ResTime` là p95 | Ở Load run01, đây là p90 9 ms. Tính nearest rank từ toàn bộ 8.622 sample cho p95 11 ms. [JTL](../results/load/20261124-run01/load.jtl), [dashboard statistics](../results/load/20261124-run01/html/statistics.json) |
| p95 trên dashboard Stress áp dụng cho toàn lượt | Dashboard dùng 20.000 sample cuối và báo 1.496,95 ms. Nearest rank trên 87.602 sample gốc cho p95 813 ms. [JTL](../results/stress/20261124-run01/stress.jtl), [dashboard statistics](../results/stress/20261124-run01/html/statistics.json) |
| Tải cao vẫn đạt vì 0 lỗi | Stress run01 ở 384 VU có p95 Checkout 1.764 ms. Bậc 192 VU đạt ở run01 và vượt ngưỡng ở run02. Bậc 96 VU đạt ở cả hai lượt. [Stress run01](../results/stress/20261124-run01/metrics.json), [Stress run02](../results/stress/20261124-run02/metrics.json) |
| Throughput trung bình Endurance là tải duy trì đều | Plateau 12 phút ở 96 VU có trung bình 452,26 request/s, phút cuối còn 391,00 request/s. Từng phút vẫn đạt ngưỡng đã đặt cho p95 trên mỗi endpoint và tỷ lệ lỗi. [Endurance theo phút](../results/endurance/20261124-run01/metrics.json) |

## Đánh giá đề xuất tối ưu

- **Index order history.** Trên bản sao SQLite để kiểm query plan, index theo user và thứ tự đơn đổi `SCAN orders` thành `SEARCH orders USING INDEX`. Chưa có phép đo tải cho mức cải thiện latency. [Query plan](../evidence/sqlite-query-plan.json)
- **SQLite WAL.** Có thể thử trong phép đo đối chứng với cùng fixture và profile. Baseline ghi nhận `journal_mode=delete`. [Query plan](../evidence/sqlite-query-plan.json)
- **PostgreSQL connection pool.** Đề xuất không áp dụng cho baseline SQLite. Cache order history còn cần thiết kế invalidation vì checkout tạo dữ liệu mới liên tục. [Phân tích optimization](../23120262_Report.md#32-đánh-giá-optimization)

## Dữ liệu và khả năng truy vết

CSV chứa tài khoản, mật khẩu và địa chỉ tổng hợp dành cho SUT thử nghiệm. JTL ghi metadata của từng sample, gồm latency, response code và cờ thành công. Cấu hình JTL loại body phản hồi và header xác thực. Thông tin tác giả và ảnh chữ ký nằm trong các biểu mẫu khai báo. Preflight kiểm ba JMX, trạng thái bảy lượt đo, link nội bộ, giới hạn từ của AI Critique và SHA-256 của JTL. [Fixture](../data/README.md), [preflight](../scripts/preflight.py)

## Phụ lục

- [AI Log](AI-LOG.md)
- [AI Critique](AI-Critique.md)
- [AI-03 - Khai báo sử dụng AI](<[AI-03] - FIT@HCMUS - AI Disclosure Form_Vn.md>)
- [AI-04 - Bài suy ngẫm về sử dụng AI](<[AI-04] - FIT@HCMUS - AI Reflective Statement_Vn.md>)
- [AI-05 - Bảng kiểm quyền riêng tư](<[AI-05] - FIT@HCMUS - AI Privacy Checklist_Vn.md>)
