# Nhật ký tương tác AI

Múi giờ Việt Nam, UTC+7, ngày 24/11/2026. Công cụ là Codex. Thời điểm ghi theo lúc bắt đầu lượt trong lịch sử chat. Kết quả dạng tệp được dẫn cùng các quyết định và sửa đổi quan sát được.

## 12:33:02. Đọc đề và dựng khung

Prompt nguyên văn.

````text
[@mattpocock-skills](plugin://mattpocock-skills@mattpocock) Xem yêu cầu bài tập [hw05](hw05/) và lên list toàn bộ cần làm và setup cái [software-testing-hw05-performance-testing](hw05/software-testing-hw05-performance-testing/) . Có thể tham khảo từ những hw cũ ví dụ [@Chuẩn bị cấu trúc HW04](thread://01a1e79b-ecdf-79e2-8bf7-1c31ee4291ae?hostId=local) ....

Chỗ đặt issues là ở [https://github.com/tkob-team/eshop-sut](https://github.com/tkob-team/eshop-sut).

Tìm những repo bài tập tương tự trên github để tham khảo trước nữa.

Giờ liệt kê đi.
````

Đầu ra của Codex là checklist 31 việc, rubric 100 điểm, cấu trúc báo cáo, data, bằng chứng và audit, cùng so sánh bốn repo. Codex đề xuất JMeter và ghi chưa chốt workflow với nhóm. [Checklist ban đầu](https://github.com/henry-banana/software-testing-hw05-performance-testing/blob/4a07b5d/TASKS.md), [Nguồn đã khảo sát](../docs/references.md)

## 12:39:10. Biểu mẫu và đối chiếu workflow

Prompt nguyên văn.

````text
Ê copy từ [templates](templates/) 3 cái ai kia cho giống mấy cái hw cũ đi m, xem bạn t nữa [https://github.com/nphoang-itus/hw05-performance-testing](https://github.com/nphoang-itus/hw05-performance-testing)
````

Codex sao chép nguyên bản AI-03, AI-04 và AI-05 tiếng Việt. Đối chiếu repository của Phúc Hoàng cho thấy luồng search và checkout đã được thành viên đó khai báo. Codex đề xuất duyệt danh sách và kiểm mã đơn vừa tạo trong lịch sử. [Các biểu mẫu](AI-Audit-Report.md), [Workflow](../docs/test-workflow.md)

## 13:46:25. Thực hiện các task

Prompt nguyên văn.

````text
[@mattpocock-skills](plugin://mattpocock-skills@mattpocock) Làm tasks đi, xong r báo t
````

Codex triển khai theo các bước dưới đây. Các bước do Codex thực hiện trong một lượt được ghi riêng với prompt của người dùng.

| Bước thực tế | Đầu ra và xác minh của Codex |
| --- | --- |
| Dựng fixture và chốt hợp đồng API | CSV có 384 danh tính tổng hợp. Lượt đầu bị chặn ở giá product 5. Sửa theo seed EShop. Lượt tiếp theo gặp lỗi Groovy class-file 69 với Java 25. Dùng Java 21 và có 1194 sample smoke, 0 lỗi, đủ sáu label. [Runner](../scripts/run_scenario.py) |
| Chọn profile và sinh plan | Một workflow cho Load, Stress và Spike, VU dùng tài khoản riêng. Có ba listener và ba dashboard. [Test plans](../test-plans/README.md), [Điều kiện đo](../docs/measurement-protocol.md) |
| Đo và xác minh JTL | Codex chạy CLI trên máy cục bộ. Giữ JTL, HTML, metadata, CSV tài nguyên. Tra lockout đã có issue và kiểm riêng hành vi sau reset. [Kết quả](../results/README.md), [Hồ sơ lỗi](../bugs/bug-reports.md) |
| Phân tích và phản biện | Đối chiếu p95 từ JTL và nguồn JMeter. Sửa lỗi đặt nhãn cho `pct1ResTime`, kiểm ảnh hưởng cửa sổ 20000 mẫu và phân loại tối ưu SQLite. [Phân tích AI](AI-Analysis-Draft.md), [Đối chiếu](AI-Analysis-Review.md) |
| Đề xuất và chuẩn bị demo | Lưu đồ chạy theo commit hoặc theo lịch, đề xuất cách xác nhận regressions, skill dùng lại và kịch bản để sinh viên thu video. [Đề xuất](../docs/continuous-performance-testing.md), [Kịch bản](../docs/demo-video.md) |

Trong lượt thực hiện, người dùng phản hồi nguyên văn `dùng playwright` khi Codex hỏi về cách thu ảnh. Sau phản hồi, Codex thu ảnh endurance lúc 14:10:13, tạo ảnh từ trường trong export DxDiag và thực hiện ba lượt riêng có run ID 20261124-run02 để thu màn hình khi process còn chạy. [Bằng chứng](../evidence/README.md)

Phần sinh viên cần điền sau khi kiểm thực tế. Ghi nhận xét riêng về fixture, thông số tải, JTL, báo cáo lỗi và đề xuất. Ghi ngày giờ của bất kỳ tương tác AI bổ sung nào theo cùng cấu trúc.
