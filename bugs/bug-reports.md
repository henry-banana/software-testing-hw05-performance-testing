# Hồ sơ lỗi và quan sát HW05

Các lượt Load, Stress và Spike trên fixture hợp lệ ghi 0 lỗi HTTP hoặc assertion. Không thấy lockout trong những lượt đo đó. Stress 384 VU ghi nhận suy giảm hiệu năng so với 192 VU trong cùng profile. Kết quả này mô tả giới hạn phép thử và cần thêm lượt đối chứng để quy nguyên nhân.

## FR-02. Khóa đăng nhập sớm

Đặc tả HW05 mô tả khóa sau ba lần sai. Kiểm riêng trên baseline HW05 ghi nhận tài khoản bị khóa sớm. Sau khi reset bản SQLite thử nghiệm, đăng nhập hợp lệ trả HTTP 200. Kết quả được ghi riêng với các lượt đo tải. [Bằng chứng HW05](../evidence/lockout-check/responses.json)

Hồ sơ HW05 dẫn issue #280 đã có trên tracker nhóm cho cùng hiện tượng. Ảnh đính kèm cho thấy issue được dùng để đối chiếu. [Issue #280](https://github.com/tkob-team/eshop-sut/issues/280), [ảnh tracker](../evidence/lockout-check/github-issue-280.png)

## Các mục theo dõi

| Mục | Trạng thái | Bằng chứng |
| --- | --- | --- |
| FR-02 khóa trước mốc 3 lần sai | 1 lỗi trong hồ sơ HW05. Dùng issue hiện có | [Issue #280](https://github.com/tkob-team/eshop-sut/issues/280), [bằng chứng HW05](../evidence/lockout-check/responses.json) |
| Giỏ còn sau checkout | Đã có hồ sơ SUT. Dùng làm giả thuyết khi đọc RAM | [Issue #12](https://github.com/tkob-team/eshop-sut/issues/12) |
| Suy giảm ở bậc 384 VU | Quan sát đo Stress trên baseline, p95 checkout 1764 ms, 0 lỗi request | [JTL](../results/stress/20261124-run01/stress.jtl), [Biểu đồ](../evidence/stress-metrics.png) |

[Tracker của nhóm](https://github.com/tkob-team/eshop-sut/issues)
