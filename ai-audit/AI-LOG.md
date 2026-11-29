# Nhật ký lời nhắc và đầu ra HW05

Nhật ký dùng múi giờ Việt Nam, UTC+7. Công cụ AI là OpenAI Codex. Output dài được ghi bằng kết luận hiển thị và liên kết tới artifact đầy đủ do lượt đó tạo ra.

## Lượt 01, 24/11/2026 12:33:02

### Prompt

```text
[@mattpocock-skills](plugin://mattpocock-skills@mattpocock) Xem yêu cầu bài tập [hw05](hw05/) và lên list toàn bộ cần làm và setup cái [software-testing-hw05-performance-testing](hw05/software-testing-hw05-performance-testing/) . Có thể tham khảo từ những hw cũ ví dụ [@Chuẩn bị cấu trúc HW04](thread://01a1e79b-ecdf-79e2-8bf7-1c31ee4291ae?hostId=local) ....

Chỗ đặt issues là ở [https://github.com/tkob-team/eshop-sut](https://github.com/tkob-team/eshop-sut).

Tìm những repo bài tập tương tự trên github để tham khảo trước nữa.

Giờ liệt kê đi.
```

### Output và kiểm chứng

Codex lập checklist, rubric 100 điểm, cấu trúc report, data, evidence và AI Audit. JMeter được chọn làm công cụ chính. Output được chuyển thành [TASKS.md](../TASKS.md), [references.md](../docs/references.md) và cấu trúc repo ban đầu. Workflow chưa được xem là chốt cho đến khi đối chiếu teammate.

## Lượt 02, 24/11/2026 12:39:10

### Prompt

```text
Ê copy từ [templates](templates/) 3 cái ai kia cho giống mấy cái hw cũ đi m, xem bạn t nữa [https://github.com/nphoang-itus/hw05-performance-testing](https://github.com/nphoang-itus/hw05-performance-testing)
```

### Output và kiểm chứng

Codex chuẩn bị AI-03, AI-04 và AI-05. Repo Phúc Hoàng dùng search và checkout. Workflow của bài này được đổi sang đọc danh sách, product detail, add-to-cart, checkout và xác nhận order mới trong history. [Workflow](../docs/test-workflow.md)

## Lượt 03, 24/11/2026 13:46:25

### Prompt

```text
[@mattpocock-skills](plugin://mattpocock-skills@mattpocock) Làm tasks đi, xong r báo t
```

### Phản hồi bổ sung của sinh viên

```text
dùng playwright
```

### Output và kiểm chứng

| Hoạt động | Output | Kiểm chứng |
| --- | --- | --- |
| Fixture và smoke | CSV 384 account, runner và smoke | Sửa giá product, dùng Java 21, 1.194 sample, 0 lỗi |
| Test plan | Load, Stress và Spike JMX | Đúng tên, cùng sáu sampler, ba listener khác nhau |
| Thực thi | JTL, HTML, console, run metadata và resource CSV | Run status completed, sample count và error count khớp |
| Endurance | 96 VU, plateau 12 phút | 325.629 sample trong plateau, 0 lỗi, p95 139 ms |
| AI analysis | Percentile, threshold và optimization review | Sửa p90/p95, so run01 với run02, kiểm code SUT |
| Evidence | Playwright PNG và plots | Có run ID, timestamp, PID và source data |
| Hồ sơ | Report, AI Audit, Critique, skill và packaging scripts | Link artifact và Git log |

[Main report](../23120262_Report.md), [results](../results/README.md), [evidence](../evidence/README.md)

## Lượt 04, 29/11/2026, audit trạng thái

### Prompt

```text
Check chat setup HW05, thư mục hw05 và repo tham khảo. Xem hiện tại ra sao, có cần setup gì thêm không và liệt kê yêu cầu bài tập.
```

### Output và kiểm chứng

Codex đọc lại chat gốc, local repo, đề và repo tham khảo. Audit xác nhận phần kỹ thuật chính đã có, nhưng local ahead remote 8 commit, hai file phân tích riêng bị xóa và không có PDF hoặc ZIP hiện tại. Toolchain để chạy lại thiếu JMeter và psutil, còn Java 21 vẫn có. Kết luận dùng direct repository inspection và `git ls-remote`.

## Lượt 05, 29/11/2026, lập kế hoạch pre-PDF

### Prompt

```text
[@mattpocock-skills](plugin://mattpocock-skills@mattpocock) Giờ hãy liệt kê toàn bộ tasks m sẽ làm để hoàn thành 100/100 cái bài này, và tất nhiên t sẽ bổ sung video vào sau đó. Mọi thứ đều dừng ở mức chưa xuất pdf thôi để t còn review lại. Có thể tham khảo lại những cái ai audit từ hw cũ.
```

### Output và kiểm chứng

Codex đối chiếu AI Audit HW03, HW04 và lập kế hoạch theo rubric. Sinh viên làm rõ rằng hai file phân tích riêng không phải yêu cầu và screenshots tiếp tục dùng Playwright như homework trước.

## Lượt 06, 29/11/2026 22:55:29, thực hiện pre-PDF

### Prompt

```text
[@mattpocock-skills](plugin://mattpocock-skills@mattpocock) vậy hãy bắt đầu thực hiện tasks đi, có thắc mắc gì thì hỏi 1 lượt luôn

Quyết định kèm theo của sinh viên: hai file AI Analysis riêng không phải yêu cầu; sinh viên chỉ quay video, còn screenshot dùng Playwright như các homework trước.
```

### Output và kiểm chứng

Codex hợp nhất misinterpretation hunt vào main report, xóa link tới hai file không bắt buộc, cập nhật README và self-assessment, mở rộng AI Audit và Agent Skill, thêm preflight và manifest dry-run. Không xuất PDF, không tạo ZIP cuối và không push. Kết quả được kiểm bằng parser, raw JTL, Markdown link check và Git diff.

## Phần sinh viên cần hoàn tất

- Review và chỉnh phần human judgement, AI Critique và reflection.
- Xác nhận workflow không trùng toàn nhóm.
- Xác nhận AI level, tick cam kết cá nhân, điền ngày và ký.
- Quay video có giọng tiếng Việt và thêm URL, timestamp.
- Kiểm Moodle, duyệt điểm tự đánh giá, rồi mới xuất PDF và đóng ZIP.
