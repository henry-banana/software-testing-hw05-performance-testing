# AI Audit Report

MSSV 23120262. Bài tập HW05 Performance Testing.

I use AI tools for the following tasks.

| Giai đoạn | Công cụ và đóng góp AI | Kiểm tra và sửa ghi nhận |
| --- | --- | --- |
| Đọc đề, đối chiếu repo cũ và setup | Codex đọc đề PDF và đề xuất bố cục, JMeter, workflow | Rubric Load đối chiếu trực tiếp với đề. Workflow đổi sau khi đọc README của Phúc Hoàng |
| Thiết kế và thực thi | Codex sinh JMX, CSV, runner và thực thi JMeter CLI | Giá sản phẩm sửa theo fixture. Dùng Java 21 sau lỗi Groovy. Kiểm đủ sáu bước bằng smoke |
| Phân tích JTL | Codex dùng output dashboard, dữ liệu gốc và script kiểm lại | Sửa cách đọc `pct1ResTime`, so cửa sổ JMeter với tập đủ, phân biệt lỗi và suy giảm latency |
| Giải pháp, đề xuất và trình bày | Codex đề xuất tối ưu, continuous testing, skill, kịch bản và xuất PDF | Đối chiếu truy vấn SQLite, mô hình kết nối và hướng dẫn JMeter. Kiểm cú pháp skill |
| Phần của sinh viên | Prompt và yêu cầu theo nhật ký | Điền phần tự review, phản biện bằng lời của sinh viên, chữ ký, điểm tự chấm và video sau khi thực hiện |

Công cụ thực thi và thu dữ liệu gồm Apache JMeter 5.6.3, Java Temurin 21, Node.js, Python và psutil. Dùng Windows CIM để thu thông số máy. Quyết định đo trên cùng host và loopback được ghi trong báo cáo. Test data hoàn toàn tổng hợp.

## Phụ lục tương tác và phân tích

- [Nhật ký prompt, thời gian và đầu ra](AI-LOG.md)
- [Phân tích AI Task 2](AI-Analysis-Draft.md)
- [Đối chiếu JTL và tối ưu](AI-Analysis-Review.md)
- [Bản nháp AI Critique](AI-Critique.md)

## Biểu mẫu tiếng Việt

- [AI-03. Khai báo sử dụng AI](<[AI-03] - FIT@HCMUS - AI Disclosure Form_Vn.md>)
- [AI-04. Bài suy ngẫm về sử dụng AI](<[AI-04] - FIT@HCMUS - AI Reflective Statement_Vn.md>)
- [AI-05. Bảng kiểm quyền riêng tư và sử dụng AI có trách nhiệm](<[AI-05] - FIT@HCMUS - AI Privacy Checklist_Vn.md>)
