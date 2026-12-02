# Nhật ký sử dụng AI trong HW05 Performance Testing

Nhật ký ghi lại mười lượt làm việc với OpenAI Codex. Thời điểm là mốc bắt đầu lượt theo giờ Việt Nam (UTC+07:00). Các lời nhắc được diễn đạt lại từ yêu cầu thực tế. Kết quả được tóm tắt và dẫn đến bằng chứng của HW05.

## Lượt 01. Xác định yêu cầu và chuẩn bị cấu trúc bài làm

**Thời điểm** `2026-11-24T12:33:02+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Đọc đề HW05, liệt kê các yêu cầu theo rubric và chuẩn bị cấu trúc lưu test plan, dữ liệu đầu vào, kết quả chạy, bằng chứng và hồ sơ sử dụng AI.

### Kết quả

Codex phân rã yêu cầu của HW05 theo sáu tiêu chí chấm điểm và chọn Apache JMeter để thực thi. Cấu trúc ban đầu có vị trí cho test plan JMX, CSV, raw JTL, HTML report, bằng chứng tài nguyên, báo cáo chính và AI Audit. [Rubric và hồ sơ HW05](../README.md)

## Lượt 02. Chuẩn bị biểu mẫu và xác định workflow

**Thời điểm** `2026-11-24T12:39:10+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Đưa ba biểu mẫu AI-03, AI-04 và AI-05 vào hồ sơ HW05. Làm rõ phạm vi của workflow sẽ dùng để kiểm thử hiệu năng.

### Kết quả

Codex bổ sung ba biểu mẫu và ghi lại workflow đặt hàng gồm đăng nhập, xem danh sách sản phẩm, xem chi tiết sản phẩm, thêm vào giỏ, checkout và xác nhận mã đơn mới trong lịch sử. Workflow bao phủ ba nhóm auth-heavy, read-heavy và transactional. [Thiết kế workflow](../docs/test-workflow.md), [hồ sơ sử dụng AI](AI-Audit-Report.md#phụ-lục)

## Lượt 03. Triển khai, đo hiệu năng và thu bằng chứng

**Thời điểm** `2026-11-24T13:46:25+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Thực hiện các hạng mục đã lập kế hoạch, từ chuẩn bị fixture và JMeter test plan đến chạy thử, thu kết quả và phân tích. Yêu cầu bổ sung trong phiên là dùng Playwright để thu ảnh bằng chứng.

### Kết quả

| Hạng mục | Kết quả và bằng chứng |
| --- | --- |
| Fixture và test plan | Codex tạo CSV cho 384 tài khoản tổng hợp và ba JMX dùng chung sáu sampler. Load dùng Summary Report, Stress dùng Aggregate Report và Spike dùng View Results Tree. [CSV](../data/workflow.csv), [test plan](../test-plans/README.md) |
| Smoke test | Hai lượt đầu phát hiện sai giá trong fixture và lỗi Groovy trên Java 25. Sau khi sửa fixture và chuyển sang Java 21, lượt smoke cuối có 1.194 sample và 0 lỗi. [Quy trình kiểm chứng](../23120262_Report.md#21-quy-trình-thiết-kế-và-kiểm-chứng) |
| Thực thi | JMeter tạo JTL, HTML report và console cho Load, Stress, Spike và Endurance. psutil lấy mẫu CPU và RAM theo PID. Endurance giữ các ngưỡng đã đặt trong 12 phút ở 96 VU. [Kết quả và raw artifact](../results/README.md) |
| Phân tích | Codex sửa cách đọc nhầm p90 thành p95, tính lại percentile từ JTL, làm rõ cửa sổ mẫu của dashboard và so sánh hai lượt Stress. [Các sai lệch và cách sửa](AI-Audit-Report.md#sai-lệch-đã-phát-hiện-và-cách-sửa) |
| Ảnh bằng chứng | Playwright chụp trang hiển thị console JMeter và số liệu tài nguyên thu lúc chạy. Ảnh phần cứng dùng các trường trích từ DxDiag XML. [Bằng chứng](../evidence/README.md) |
| Báo cáo và đề xuất | Codex soạn báo cáo lỗi, đề xuất Continuous Performance Testing và Agent Skill có ví dụ áp dụng trên workflow đặt hàng. [Báo cáo lỗi](../bugs/bug-reports.md), [đề xuất](../docs/continuous-performance-testing.md), [Agent Skill](../.agents/skills/api-performance-testing/SKILL.md) |

## Lượt 04. Xác định vị trí lưu kết quả

**Thời điểm** `2026-11-24T14:43:34+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Xác định nơi lưu dữ liệu chạy thử, công cụ tạm và kết quả đo của HW05.

### Kết quả

Codex ghi nhận runtime JMeter, bản SUT dùng để đo và DxDiag XML gốc được lưu trong thư mục tạm. Các lượt smoke nằm trong `results/smoke/` tại thời điểm phiên kết thúc. JTL, HTML report và bằng chứng của các lượt đo chính được lưu cùng hồ sơ HW05. Phiên làm việc trước đó cũng đã tạo một bộ PDF và ZIP tạm, với checksum được kiểm cho bảy JTL. [Danh mục kết quả](../results/README.md)

## Lượt 05. Đối chiếu hiện trạng với đề bài

**Thời điểm** `2026-11-29T22:34:42+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Đối chiếu phần đã thực hiện với yêu cầu HW05, xác định đầu ra hiện có và các hạng mục còn thiếu.

### Kết quả

Codex xác nhận có ba test plan, bảy lượt đo, dữ liệu tài nguyên, báo cáo và Agent Skill. Tại thời điểm kiểm tra, thư mục HW05 chưa có video, bản PDF hoặc ZIP cuối. [Báo cáo chính](../23120262_Report.md), [kết quả đo](../results/README.md)

## Lượt 06. Lập kế hoạch hoàn thiện trước khi xuất PDF

**Thời điểm** `2026-11-29T22:44:13+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Lập danh sách công việc theo từng tiêu chí chấm của HW05. Chuẩn bị các file nguồn để xuất PDF sau khi bổ sung video.

### Kết quả

Codex lập kế hoạch cho sáu tiêu chí, từ kết quả kiểm thử đến AI Critique, đề xuất kiểm thử hiệu năng liên tục và Agent Skill. Kế hoạch có bước kiểm JMX, raw JTL, tài liệu và bằng chứng trước khi đóng gói. [Rubric](../README.md), [báo cáo chính](../23120262_Report.md)

## Lượt 07. Hoàn thiện báo cáo và kiểm tra nguồn

**Thời điểm** `2026-11-29T22:50:50+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Thực hiện các hạng mục đã thống nhất. Trình bày nội dung phân tích AI trong báo cáo chính và tiếp tục sử dụng ảnh bằng chứng đã thu bằng Playwright.

### Kết quả

Codex hợp nhất phần sai lệch trong phân tích và cách đối chiếu JTL vào báo cáo chính, mở rộng Agent Skill và bổ sung preflight. Chế độ manifest-only kiểm danh sách nguồn đóng gói và ghi SHA-256 cho các JTL trước bước xuất PDF và ZIP. [Phân tích kết quả](../23120262_Report.md#3-task-2-ai-analysis-và-misinterpretation-hunt), [preflight](../scripts/preflight.py), [công cụ đóng gói](../scripts/package_submission.py)

## Lượt 08. Đồng bộ hồ sơ sử dụng AI

**Thời điểm** `2026-11-30T00:02:49+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Viết lại nhật ký sử dụng AI theo hoạt động của HW05, đồng bộ với các tài liệu trong hồ sơ AI Audit và tổng hợp tình trạng bài làm.

### Kết quả

Codex đối chiếu thời điểm và nội dung các lượt làm việc, liên kết kết quả với artifact tương ứng, rồi đồng bộ AI Audit Report, AI Critique và ba biểu mẫu. Preflight xác nhận ba JMX, bảy lượt đo và liên kết nội bộ. [AI Audit Report](AI-Audit-Report.md), [AI Critique](AI-Critique.md)

## Lượt 09. Chuẩn bị lời thoại và lệnh cho video

**Thời điểm** `2026-11-30T12:22:01+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Chuẩn bị kịch bản có lời thoại và lệnh thực thi theo từng đoạn để tác giả ghi hình demo HW05.

### Kết quả

Codex chuẩn bị lời thoại, lệnh PowerShell và lời nhắc sử dụng Agent Skill. Các lệnh chạy lại dùng môi trường và thư mục kết quả riêng. Lượt thử trước khi quay dừng khi bộ nhớ khả dụng xuống dưới ngưỡng của runner.

## Lượt 10. Tích hợp video và bằng chứng demo

**Thời điểm** `2026-12-02T09:11:44+07:00`

**Công cụ** OpenAI Codex

### Yêu cầu

Đưa video do tác giả cung cấp vào hồ sơ, chốt tự đánh giá 100/100 và kiểm nguồn trước khi xuất PDF.

### Kết quả

Codex xác minh video mở được qua liên kết, ở chế độ Unlisted, dài 6 phút 41 giây và xác định mốc hiển thị workflow của Agent Skill. Raw JTL của lượt smoke demo có sáu sampler, 1.164 mẫu và 0 lỗi. Hồ sơ giữ phần demo riêng với các lượt đo dùng cho báo cáo. [Báo cáo của lượt demo](../23120262_Report.md#5-agent-skill), [raw JTL demo](../evidence/agent-skill-demo/smoke.jtl)
