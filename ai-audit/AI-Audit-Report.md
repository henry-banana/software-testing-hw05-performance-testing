# AI Audit Report

## Khai báo AI

> I use AI tools for the following tasks.

OpenAI Codex hỗ trợ đọc đề, khảo sát SUT, thiết kế workflow, sinh CSV và JMX, viết runner, điều phối JMeter CLI, phân tích raw JTL, kiểm lại percentile, chuẩn bị báo cáo, đề xuất Continuous Performance Testing và xây Agent Skill. Các run được thực thi trên máy cục bộ TDTHOA theo yêu cầu của sinh viên 23120262. Apache JMeter, Node.js, Python và psutil tạo dữ liệu thực thi. Playwright dựng screenshots từ console thật và resource sample theo PID.

Sinh viên chịu trách nhiệm review kết luận, chỉnh AI Critique và reflection theo nhận định của mình, xác nhận AI level, quay video, ký biểu mẫu, chọn điểm tự đánh giá và nộp bài.

## Nhật ký tương tác

OpenAI Codex là công cụ AI chính. Thời gian dùng UTC+7. Prompt, output hiển thị, artifact và cách kiểm chứng được ghi trong [AI-LOG.md](AI-LOG.md).

### Lượt 01, đọc đề và dựng khung

`2026-11-24T12:33:02+07:00`

- Codex đọc đề HW05, đối chiếu repo cũ, đề xuất JMeter, workflow, cấu trúc evidence và checklist.
- Rubric và deliverable được kiểm trực tiếp với đề Markdown trích từ PDF.
- Workflow ban đầu được thay sau khi đối chiếu bài của Phúc Hoàng.

### Lượt 02, biểu mẫu và đối chiếu workflow

`2026-11-24T12:39:10+07:00`

- Codex chuẩn bị AI-03, AI-04 và AI-05 theo mẫu môn học.
- Workflow được đổi sang đọc danh sách, product detail, add-to-cart, checkout và xác nhận order mới trong history để khác phương án search công khai của teammate.

### Lượt 03, thực thi các task

`2026-11-24T13:46:25+07:00`

- Codex tạo fixture, runner, ba JMX và smoke profile.
- Smoke phát hiện giá product sai và Java 25 không chạy Groovy assertion. Bản đo cuối dùng fixture đã kiểm và Java 21.
- JMeter tạo Load, Stress, Spike, Endurance JTL và HTML report. psutil tạo resource CSV.
- Phân tích độc lập sửa lỗi gọi `pct1ResTime` là p95 và phân biệt metric toàn lượt với metric theo phase.
- Theo yêu cầu `dùng playwright`, Codex tạo screenshots từ console và resource data có timestamp, PID và run ID.

### Lượt 04, audit trạng thái và lập kế hoạch pre-PDF

`2026-11-29`

- Codex đọc lại chat gốc, repo local, đề bài và repo tham khảo.
- Audit phát hiện local ahead remote 8 commit, hai file phân tích riêng bị xóa, PDF và ZIP review cũ không còn trong `hw05`.
- Sinh viên xác nhận hai file phân tích riêng không phải deliverable và chọn tiếp tục dùng Playwright screenshots như các homework trước.

### Lượt 05, hoàn thiện nguồn pre-PDF

`2026-11-29T22:55:29+07:00`

- Codex hợp nhất AI claim và phần correction vào main report, bỏ dependency vào hai file phân tích riêng.
- Checklist, README, report, AI Audit, biểu mẫu, Agent Skill, runbook và quality gate được cập nhật.
- Không xuất PDF, không tạo ZIP cuối và không push.

## Phân loại đóng góp

| Artifact | Công cụ hoặc người thực hiện | Kiểm chứng |
| --- | --- | --- |
| CSV, JMX, runner và analysis scripts | Codex hỗ trợ thiết kế và viết | Git log, smoke, JTL, HTML và preflight |
| Load, Stress, Spike và Endurance samples | Apache JMeter thực thi trên SUT local | Raw JTL, console, metadata và HTML report |
| CPU và RAM | psutil đọc theo PID Node và Java | `resources.csv`, timestamp và run metadata |
| Screenshots | Playwright dựng từ console thật, resource sample và DxDiag fields | PNG, source CSV, console và JSON |
| Phân tích và báo cáo | Codex soạn từ raw artifact | Script tính lại, metric JSON và link nguồn |
| Review cá nhân, reflection, AI Critique cuối | Sinh viên 23120262 | Xác nhận trước khi ký và xuất PDF |
| Video, chữ ký, điểm tự đánh giá và nộp Moodle | Sinh viên 23120262 | Video Unlisted, biểu mẫu đã ký và Moodle |

## Cách xác minh đầu ra AI

- Parse JMX bằng XML và kiểm đúng sáu sampler, listener và filename.
- Chạy smoke trước phép đo chính thức.
- Tính lại p95, error rate và RPS từ raw JTL.
- So raw JTL với JMeter HTML statistics.
- So run01 với run02 để nhận diện run-to-run variation.
- Đối chiếu optimization với query và storage hiện tại của SUT.
- Dùng checksum để phát hiện JTL bị thay đổi khi đóng gói.
- Quét link, placeholder, word count và dữ liệu nhạy cảm trước PDF.

## Công cụ và dữ liệu

| Công cụ | Mục đích |
| --- | --- |
| OpenAI Codex | Thiết kế, code, phân tích, review và tài liệu |
| Apache JMeter 5.6.3 | Sinh request sample, JTL và HTML report |
| Java Temurin 21.0.10 | Runtime JMeter đã xác minh |
| Node.js 24.16.0 | Chạy backend EShop |
| Python | Runner, JTL analysis, plot và preflight |
| psutil | CPU và working set theo PID |
| Playwright | Screenshot console, resource data, hardware fields và issue |

Fixture chỉ dùng tài khoản, password, địa chỉ và order tổng hợp. JTL không lưu response body, token hoặc authorization header.

## Biểu mẫu

- [AI-03, Khai báo sử dụng AI](<[AI-03] - FIT@HCMUS - AI Disclosure Form_Vn.md>)
- [AI-04, Bài suy ngẫm](<[AI-04] - FIT@HCMUS - AI Reflective Statement_Vn.md>)
- [AI-05, Bảng kiểm quyền riêng tư](<[AI-05] - FIT@HCMUS - AI Privacy Checklist_Vn.md>)
- [AI Critique](AI-Critique.md)

Trạng thái hiện tại là pre-PDF. Sinh viên cần review nội dung mang tính cá nhân, xác nhận AI level, điền ngày và ký trước khi xuất bản cuối.
