**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**

**CS423 / CSC15003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**

**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

# Biểu mẫu Khai báo Sử dụng AI

*Đính kèm cho mọi bài tập có dùng AI ở bất kỳ mức nào.*

*Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC15003 Kiểm chứng Phần mềm.*

## 1. Thông tin Môn học & Sinh viên

| Mục               | Giá trị                                |
|-------------------|----------------------------------------|
| Môn học:          | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Mã bài tập:       | HW05-AI |
| Tên bài tập:      | Performance Testing |
| Cấp độ AI (1–5):  | Cấp 4 theo thỏa thuận sử dụng AI của môn |
| Ngày:             | 30/11/2026 |
| Họ tên sinh viên: | Tống Dương Thái Hòa |
|                   |                                        |
| MSSV:             | 23120262 |

## 2. Câu hỏi Khai báo

### 1. Công cụ AI đã dùng:

*Liệt kê mọi công cụ AI dùng cho bài tập này (ví dụ AI Tool (e.g., ChatGPT, Claude, Gemini), ChatGPT, GitHub Copilot, Cursor, Gemini).*

OpenAI Codex hỗ trợ đọc đề, thiết kế test, viết script, phân tích JTL và biên tập hồ sơ. Apache JMeter tạo request sample, raw JTL và HTML report. psutil đo CPU và RAM theo PID. Playwright chụp ảnh từ console và số liệu tài nguyên trong lúc chạy. [AI Audit Report](AI-Audit-Report.md)

### 2. Giai đoạn nào của bài tập có dùng AI:

*Tick tất cả: [ ] brainstorm [ ] outline [ ] viết nháp [ ] phản hồi [ ] sửa chữa [ ] code [ ] phân tích dữ liệu [ ] thiết kế đồ hoạ [ ] khác (ghi rõ).*

[x] brainstorm [x] outline [x] viết nháp [x] phản hồi [x] sửa chữa [x] code [x] phân tích dữ liệu [x] thiết kế đồ hoạ [x] khác. Codex còn hỗ trợ điều phối JMeter CLI và chuẩn bị script thu ảnh bằng chứng.

### 3. Prompt / nhiệm vụ chính cho AI:

*Dán nguyên văn 2–3 prompt quan trọng nhất. Để xem đầy đủ, đính kèm Phụ lục A (prompt_log.md).*

Trích nguyên văn phần yêu cầu liên quan từ hai lượt làm việc.

> dùng playwright

> vậy hãy bắt đầu thực hiện tasks đi, có thắc mắc gì thì hỏi 1 lượt luôn

Nhật ký ghi thời điểm và kết quả của từng lượt. Các yêu cầu trong nhật ký được diễn đạt lại để dễ đọc. [AI Log](AI-LOG.md)

### 4. Phần cụ thể AI đóng góp:

*Càng cụ thể càng tốt. Ví dụ: 'AI sinh TC01–TC15 ở Mục 3.2; tôi viết lại TC04 và TC11; AI KHÔNG đóng góp vào Mục 1, 2, 4, hoặc AI Critique.'*

Codex soạn ba file JMX cho Load, Stress và Spike, CSV dành cho 384 tài khoản tổng hợp, runner, script phân tích JTL và script thu bằng chứng. Codex cũng hỗ trợ thực thi các lượt đo, soạn báo cáo, AI Critique, đề xuất pipeline và Agent Skill. Số liệu thực thi đến từ JMeter và bộ thu mẫu tài nguyên. [Test plan](../test-plans/README.md), [kết quả đo](../results/README.md), [bảng đóng góp](AI-Audit-Report.md#tương-tác-và-sản-phẩm)

### 5. Cách tôi rà soát / chỉnh sửa / xác minh đầu ra AI:

*Mô tả phương pháp xác minh (chạy test, kiểm tra spec, hỏi TA, tra RFC, đối chiếu ISTQB syllabus, v.v.).*

Quy trình kiểm chứng dùng smoke qua đủ sáu sampler, đối chiếu giá fixture với API và kiểm lại runtime sau lỗi Groovy. p95 được tính bằng nearest rank từ JTL gốc và so với dashboard. Hai lượt Stress được đối chiếu trước khi kết luận về ngưỡng tải. SHA-256 dùng để kiểm tính toàn vẹn của bảy JTL. [Báo cáo chính](../23120262_Report.md), [cách sửa các sai lệch](AI-Audit-Report.md#sai-lệch-đã-phát-hiện-và-cách-sửa)

### 6. Trích dẫn (nếu môn yêu cầu):

*Môn Kiểm chứng Phần mềm dùng phong cách IEEE. Ví dụ: Anthropic. (2026). AI Tool (e.g., ChatGPT, Claude, Gemini) \[Large language model\]. https://claude.ai*

[1] OpenAI, Codex [AI coding agent], các phiên làm việc ngày 24, 29 và 30/11/2026. [Nhật ký sử dụng AI](AI-LOG.md)

## 3. Cam đoan Trung thực

*Bằng việc ký tên dưới đây, tôi cam đoan thông tin khai báo ở trên là chính xác và đầy đủ. Tôi hiểu rằng việc không khai báo hoặc khai báo sai lệch về việc dùng AI sẽ bị coi là vi phạm liêm chính học thuật và có thể dẫn đến điểm 0 cho bài tập cùng việc bị chuyển lên hội đồng kỷ luật.*

## Chữ ký

| Họ tên sinh viên (in hoa): | TỐNG DƯƠNG THÁI HÒA |
|----------------------------|----------------------------------------|
| MSSV:                      | 23120262 |
| Lớp / Khoá:                | Software Testing - CQ2023/3 |
| Môn học:                   | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên:                | Lam Quang Vu, Tran Duy Hoang, Tran Thi Bich Hanh, Truong Phuoc Loc và Ho Tuan Thanh |
| Ngày:                      | 30/11/2026 |
| Chữ ký:                    | ![Chữ ký sinh viên][image1] |

## Tham khảo

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.

- ISTQB Foundation Level Syllabus (latest version).

- Hardman, P. (2025). A Post-AI Learning Taxonomy.

- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

- Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.

- Anthropic (2025). Building reliable AI test agents — engineering blog.

- DeepEval & Promptfoo documentation — testing frameworks for LLM systems.

[image1]: signature.png
