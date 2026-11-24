# Hồ sơ lỗi và quan sát HW05

Các lượt Load, Stress và Spike trên fixture hợp lệ ghi 0 lỗi HTTP hoặc assertion. Không thấy lockout trong những lượt đo đó. Stress 384 VU ghi nhận suy giảm hiệu năng so với 192 VU trong cùng profile. Kết quả này mô tả giới hạn phép thử và cần thêm lượt đối chứng để quy nguyên nhân.

## FR-02. Khóa đăng nhập sớm

Đặc tả HW05 mô tả khóa sau ba lần sai. Trên một tài khoản tổng hợp vừa tạo, hai request sai liên tiếp trả 401. Request tiếp theo với mật khẩu đúng trả 403 và thông báo khóa. Sau khi dừng process Node của bản thử, khởi động lại cho SQLite seed mới và tạo lại cùng tài khoản tổng hợp, đăng nhập đúng trả 200 và có token. Bài kiểm riêng này nằm ngoài bộ đo tải.

Mã hiện tại cộng 2 lần thử cho mỗi lần sai và khóa khi bộ đếm đạt 3. Nhóm đã có issue mô tả đúng hành vi này. Kết quả kiểm được lưu tại repo bài làm. [Issue #280](https://github.com/tkob-team/eshop-sut/issues/280), [Ảnh issue chụp bằng Playwright](../evidence/lockout-check/github-issue-280.png), [Phản hồi kiểm lockout và reset](../evidence/lockout-check/responses.json)

## Các mục theo dõi

| Mục | Trạng thái | Bằng chứng |
| --- | --- | --- |
| FR-02 khóa trước mốc 3 lần sai | Đã đối chiếu issue hiện hữu. 0 issue mới | [Issue #280](https://github.com/tkob-team/eshop-sut/issues/280) |
| Giỏ còn sau checkout | Đã có hồ sơ SUT. Dùng làm giả thuyết khi đọc RAM | [Issue #12](https://github.com/tkob-team/eshop-sut/issues/12) |
| Suy giảm ở bậc 384 VU | Quan sát đo Stress trên baseline, p95 checkout 1764 ms, 0 lỗi request | [JTL](../results/stress/20261124-run01/stress.jtl), [Biểu đồ](../evidence/stress-metrics.png) |

[Tracker của nhóm](https://github.com/tkob-team/eshop-sut/issues), [Mẫu issue](issue-template.md)
