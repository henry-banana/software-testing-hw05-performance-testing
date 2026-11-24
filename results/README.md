# Kết quả kiểm thử HW05

Run ID `20261124-run01` dùng để so sánh định lượng. Dữ liệu gốc gồm request sample JTL, metadata, log console, report HTML và resource CSV. Số mẫu và lỗi của tất cả sampler được đối chiếu giữa JTL và dashboard.

| Scenario | JTL gốc | Dashboard | CPU và RAM | Dạng xem bổ sung |
| --- | --- | --- | --- | --- |
| Load | [JTL](load/20261124-run01/load.jtl) | [HTML](load/20261124-run01/html/index.html) | [CSV](load/20261124-run01/resources.csv) | [Summary CSV](load/20261124-run01/summary-report.csv) |
| Stress | [JTL](stress/20261124-run01/stress.jtl) | [HTML](stress/20261124-run01/html/index.html) | [CSV](stress/20261124-run01/resources.csv) | [Aggregate CSV](stress/20261124-run01/aggregate-report.csv) |
| Spike | [JTL](spike/20261124-run01/spike.jtl) | [HTML](spike/20261124-run01/html/index.html) | [CSV](spike/20261124-run01/resources.csv) | [Chi tiết mẫu](spike/20261124-run01/sample-details.json) |
| Endurance | [JTL](endurance/20261124-run01/endurance.jtl) | [HTML](endurance/20261124-run01/html/index.html) | [CSV](endurance/20261124-run01/resources.csv) | [Phân tích theo phút](endurance/20261124-run01/metrics.json) |

Run ID `20261124-run02` dùng để thu ảnh live bằng Playwright sau khi được yêu cầu. Giữ các lượt riêng để ghép ảnh với đúng console, tài nguyên và JTL.

| Scenario | Ảnh live | Dữ liệu nguồn của ảnh |
| --- | --- | --- |
| Load | [Playwright PNG](../evidence/live/load-20261124-run02.png) | [Console](load/20261124-run02/console.log), [CPU và RAM](load/20261124-run02/resources.csv), [JTL](load/20261124-run02/load.jtl) |
| Stress | [Playwright PNG](../evidence/live/stress-20261124-run02.png) | [Console](stress/20261124-run02/console.log), [CPU và RAM](stress/20261124-run02/resources.csv), [JTL](stress/20261124-run02/stress.jtl) |
| Spike | [Playwright PNG](../evidence/live/spike-20261124-run02.png) | [Console](spike/20261124-run02/console.log), [CPU và RAM](spike/20261124-run02/resources.csv), [JTL](spike/20261124-run02/spike.jtl) |
| Endurance | [Playwright PNG](../evidence/live/endurance-20261124-run01.png) | [Console](endurance/20261124-run01/console.log), [CPU và RAM](endurance/20261124-run01/resources.csv), [JTL](endurance/20261124-run01/endurance.jtl) |
