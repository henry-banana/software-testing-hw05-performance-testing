**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**

**CS423 / CSC15003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**

**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

# Bài Suy ngẫm về Sử dụng AI

*Bắt buộc cho Project lớn, Seminar, Đồ án Tốt nghiệp. Áp dụng khi bài nộp ở Cấp độ AI 4 hoặc 5.*

*Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC13003 Kiểm chứng Phần mềm.*

## 1. Thông tin Project & Tác giả

| Mục                            | Giá trị                                |
|--------------------------------|----------------------------------------|
| Môn học:                       | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Tên Project / Đồ án:           | HW05 Performance Testing |
| Thành viên nhóm (nếu là nhóm): | Bài cá nhân |
| Họ tên sinh viên:              | Tống Dương Thái Hòa |
| MSSV:                          | 23120262 |
| Ngày nộp:                      |                                        |

## 2. Câu hỏi Suy ngẫm

### 1. AI đã hỗ trợ công việc của bạn như thế nào?

*Mô tả cụ thể AI đóng góp ở đâu trong project: thiết kế test, brainstorm scenario, sinh code, phân tích log, triage defect, viết tài liệu, chuẩn bị slide, v.v.*

Codex hỗ trợ xác định workflow đặt hàng, tạo fixture và ba test plan, điều phối bảy lượt đo, tính lại số liệu, giải thích sai lệch và soạn báo cáo. Cùng một workflow được dùng cho Load, Stress và Spike để so sánh ảnh hưởng của các profile tải. [AI Log](AI-LOG.md), [test plan](../test-plans/README.md)

### 2. Bạn chấp nhận / từ chối / sửa gì từ đầu ra AI?

*Liệt kê đề xuất AI bạn dùng, đề xuất bạn loại bỏ, và cách bạn điều chỉnh cho phù hợp với spec, nguyên tắc ISTQB, hoặc phân tích của bạn.*

Thiết kế được giữ gồm một tài khoản tổng hợp trên mỗi VU và ba listener riêng. Fixture được sửa theo giá từ API, còn runtime được chuyển sang Java 21 sau lỗi Groovy ở lượt smoke. Đề xuất PostgreSQL connection pool bị loại vì baseline dùng SQLite. Index cho order history được giữ làm phương án cần đo đối chứng. [Đánh giá tối ưu](AI-Audit-Report.md#đánh-giá-đề-xuất-tối-ưu)

### 3. Bạn nhận ra lỗi / bias / giới hạn nào trong đầu ra AI?

*Ví dụ cụ thể: AI bịa hàm, sai boundary, miss security case, hiểu sai metric (p95 vs top 5%), bịa trích dẫn, v.v.*

Ở Load run01, Codex đọc nhầm `pct1ResTime` thành p95. Giá trị đó là p90 9 ms trong dashboard, còn p95 của toàn bộ 8.622 sample là 11 ms. Ở Stress, p95 của 20.000 sample cuối cao hơn p95 toàn lượt. Việc đọc con số mà bỏ qua phạm vi đo có thể dẫn đến kết luận sai về ngưỡng tải. [AI Critique](AI-Critique.md), [raw JTL](../results/README.md)

### 4. Bạn xác minh thông tin / nguồn / claim của AI như thế nào?

*Mô tả phương pháp xác minh (chạy test, kiểm tra spec, tra RFC, hỏi TA, đối chiếu công cụ khác, thực thi trên SUT thật).*

Smoke kiểm tra luồng thực thi qua đủ sáu sampler. Số sample và tỷ lệ lỗi được đối chiếu với JMeter, còn percentile được tính lại từ JTL gốc. Các kết luận về ngưỡng tải dùng cả hai lượt Stress và số liệu mỗi phút của Endurance. Đề xuất index được kiểm qua SQLite query plan để xác định phương án đem đo đối chứng. [Báo cáo chính](../23120262_Report.md), [query plan](../evidence/sqlite-query-plan.json)

### 5. Bạn học được điều gì qua project này mà nếu chỉ chấp nhận đầu ra AI thì sẽ không học được?

*Suy ngẫm về đóng góp trí tuệ của chính bạn. AI đã định hình (hay không) sự hiểu của bạn về testing như thế nào? Một nguyên tắc bạn sẽ giữ cho tương lai?*

Bài học từ HW05 là mỗi kết luận về hiệu năng cần ghi rõ workload, cửa sổ mẫu, chỉ số và ngưỡng đánh giá. Bậc 192 VU đạt trong một lượt Stress nhưng vượt ngưỡng ở lượt lặp. Bậc 96 VU đạt trong cả hai lượt và trong plateau Endurance 12 phút. Đây là mức cao nhất đã xác nhận với điều kiện đo của HW05. [Stress run01](../results/stress/20261124-run01/metrics.json), [Stress run02](../results/stress/20261124-run02/metrics.json), [Endurance](../results/endurance/20261124-run01/metrics.json)

## 3. Các Cấp độ AI đã dùng

Đánh dấu mọi cấp độ đã áp dụng ở bất kỳ giai đoạn nào:

- [ ] Cấp 1 – Không AI

- [x] Cấp 2 – AI cho chuẩn bị

- [x] Cấp 3 – AI cho phản hồi / chỉnh sửa

- [x] Cấp 4 – AI hỗ trợ sản xuất

- [ ] Cấp 5 – AI là phương pháp cốt lõi

## 4. Chữ ký Tác giả

*Bằng việc ký dưới đây, tôi cam đoan bài suy ngẫm này trung thực và phản ánh chính xác cách AI được dùng trong project. Tôi chịu hoàn toàn trách nhiệm trí tuệ cho sản phẩm cuối.*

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
