# Checklist HW05 trước khi xuất PDF

Checkpoint hiện tại là hoàn thiện toàn bộ nguồn Markdown và bằng chứng kỹ thuật để sinh viên review. Chưa xuất PDF, chưa tạo ZIP cuối và chưa nộp Moodle.

## 1. Phạm vi và môi trường

- [x] Ghim SUT tại commit `de0f48f5b40939692e7029943295d44788f617ea`.
- [x] Dùng một workflow sáu bước bao phủ auth-heavy, read-heavy và transactional.
- [x] Đối chiếu với workflow search và checkout công khai của Phúc Hoàng. Workflow này khác ở bước đọc danh sách, product detail, add-to-cart và xác nhận `orderId` mới trong lịch sử.
- [x] Dùng 384 tài khoản tổng hợp, một identity riêng cho mỗi VU đang hoạt động.
- [x] Chạy backend trên SQLite được seed lại giữa các lượt và dùng Java 21 cho JMeter.
- [ ] Sinh viên xác nhận phạm vi không trùng với tất cả thành viên còn lại của nhóm.
- [ ] Sinh viên kiểm deadline và giới hạn tệp trên Moodle.

## 2. Task 1, Load, Stress và Spike

- [x] Có ba JMX đúng quy ước tên `23120262_{Scenario}_20261124.jmx`.
- [x] Ba plan dùng cùng sáu sampler và assertion theo response contract.
- [x] Ba plan dùng ba listener khác nhau: Summary Report, Aggregate Report và View Results Tree.
- [x] Fixture và request được data-driven bằng CSV.
- [x] Có smoke thành công 1.194 sample, 0 lỗi, sau hai lần phát hiện lỗi dữ liệu và Java.
- [x] Có hai lượt Load, Stress và Spike, kèm JTL, HTML, console, metadata và resource CSV.
- [x] Có Endurance 96 VU với plateau 12 phút, JTL, HTML và số liệu theo phút.
- [x] Đã tính độc lập sample count, error rate, throughput và percentile từ JTL.
- [x] Đã ghi rõ 96 VU là mức Stress cao nhất đạt ngưỡng ở cả hai lượt.
- [x] Đã ghi rõ 384 VU vượt ngưỡng latency dù không có lỗi HTTP hoặc assertion.
- [x] Có Playwright screenshots cho Load, Stress, Spike, Endurance và thông tin DxDiag.
- [x] Có bảng phần cứng và hostname TDTHOA.
- [x] Có hồ sơ lockout, reset và issue đối chiếu.
- [ ] Sinh viên review các tham số, assertion và kết luận trước khi ký hồ sơ.
- [ ] Sinh viên quay video YouTube Unlisted tối thiểu 6 phút, có giọng tiếng Việt, công cụ và resource monitor trong cùng khung.

## 3. Task 2, AI analysis và misinterpretation hunt

- [x] Giữ claim AI và phần sửa trực tiếp trong báo cáo chính, không phụ thuộc file phân tích riêng.
- [x] Sửa lỗi gọi `pct1ResTime` là p95. Trên Load, trường này là p90 9 ms, còn p95 toàn JTL là 11 ms.
- [x] Phân biệt percentile toàn lượt, theo pha và theo sampler.
- [x] Phân biệt HTTP success với đạt performance threshold.
- [x] So sánh run01 và run02 để tránh kết luận từ một lần đo.
- [x] Phân loại đề xuất index, SQLite WAL, connection pool và caching theo mã SUT.
- [x] Có AI Critique 200 đến 300 từ để sinh viên review.
- [ ] Sinh viên chỉnh giọng văn và xác nhận AI Critique phản ánh nhận định của mình.

## 4. Task 3, Continuous Performance Testing

- [x] Có flow chart.
- [x] Có commit filter và scheduled full run.
- [x] Có cặp baseline và candidate dùng cùng fixture, runtime và runner.
- [x] Có p95 regression gate, error gate và sample minimum.
- [x] Có retry, đảo thứ tự chạy và quy tắc xác nhận hai trên ba lượt.
- [x] Có thảo luận cost, false alarm, noise và giới hạn fixture.

## 5. Agent Skill

- [x] Có `SKILL.md` với phạm vi, input, output, workflow và guardrails.
- [x] Có worked example dùng order workflow thật.
- [x] Có checklist xác minh raw JTL và report.
- [x] Có kịch bản demo end-to-end.
- [ ] Sinh viên quay đoạn dùng skill trong video và ghi timestamp.

## 6. AI Audit và biểu mẫu

- [x] Có Mandatory Disclosure.
- [x] Có AI Audit Report, AI Log và contribution matrix.
- [x] AI Log ghi prompt, output, thời gian, artifact và cách kiểm chứng.
- [x] AI-03 được điền phần có căn cứ.
- [x] AI-04 có bản nháp suy ngẫm dựa trên bằng chứng để sinh viên review.
- [x] AI-05 đánh dấu các mục có thể kiểm chứng và để riêng cam kết cá nhân.
- [x] Không dùng file phân tích Task 2 riêng. Claim và correction được giữ trực tiếp trong main report và AI Audit.
- [ ] Sinh viên xác nhận AI level, review phần suy ngẫm, điền ngày và ký biểu mẫu.

## 7. Quality gate pre-PDF

- [x] Parse được ba JMX và đủ sáu sampler.
- [x] Các run chính có `status=completed`, JTL và HTML index.
- [x] Có script preflight kiểm artifact, link, word count và SHA256 JTL.
- [x] Có manifest dry-run, chưa cần PDF.
- [x] Requirements liệt kê đủ dependency của runner, plot và PDF exporter.
- [x] Tài liệu setup dùng `D:\Cache\Temp` cho runtime tạm.
- [ ] Chạy lại preflight sau khi sinh viên điền video và biểu mẫu.

## 8. Chờ sau khi sinh viên review

- [ ] Điền video URL và timestamp vào README, report và kịch bản demo.
- [ ] Chốt điểm tự đánh giá ba chữ số.
- [ ] Xuất sáu PDF cuối.
- [ ] Tạo `23120262_HW05_AI_Performance_<SelfAssessedGrade>.zip`.
- [ ] Giải nén và kiểm manifest, link, checksum và dung lượng.
- [ ] Push các commit còn local lên public repository.
- [ ] Nộp Moodle và chuẩn bị vấn đáp 5 đến 7 phút.
