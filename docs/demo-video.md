# Kịch bản quay demo HW05

Quay khoảng 7 phút. Mở PowerShell hoặc JMeter cạnh Task Manager. Chọn tiến trình Node có PID khớp cột `backend_pid` trong `resources.csv` của lượt đang quay. Đặt tiêu đề cửa sổ và zoom để đọc được cả CLI lẫn tài nguyên trong cùng khung. Dùng giọng tiếng Việt của sinh viên.

| Thời lượng | Nội dung cần trình bày |
| --- | --- |
| 0:00 đến 0:50 | Giới thiệu MSSV, EShop, commit, Node, Java, JMeter, máy và fixture tổng hợp |
| 0:50 đến 2:15 | Áp dụng Agent Skill cho nhóm transactional. Chỉ CSV, token, add-to-cart, checkout và kiểm orderId trong lịch sử. Chạy smoke thật và so JTL với assertion |
| 2:15 đến 3:20 | Load. Chỉ profile 16 VU, CLI và tiến trình Node trong cùng khung. Mở Summary Report và JTL đã thu |
| 3:20 đến 4:25 | Stress. Giải thích các bậc VU và bậc nào đạt hoặc vượt tiêu chí. Chỉ Aggregate Report, CPU và RAM |
| 4:25 đến 5:35 | Spike. Giải thích tải nền, đỉnh, hạ tải và kết quả kiểm hồi phục. Chỉ View Results Tree với mẫu từ lượt Spike |
| 5:35 đến 6:30 | Endurance. Chỉ cửa sổ 12 phút, RPS, p95, peak working set và thay đổi kích thước lịch sử đơn |
| 6:30 đến 7:00 | Một nhận định AI đã kiểm lại từ JTL, một đề xuất khả thi và điểm còn giới hạn |

Nếu quay lượt mới, nói rõ đâu là lượt demo và đâu là số liệu trong báo cáo. Để video ở chế độ YouTube Unlisted. Ghi link và mốc minh họa skill vào README và báo cáo. Playwright screenshots cho Load, Stress, Spike, Endurance và DxDiag đã có trong hồ sơ. Video vẫn phải cho thấy công cụ và resource monitor trong cùng khung theo yêu cầu đề.

## Dùng lại bộ chụp Playwright

Ảnh có sẵn trong [thư mục bằng chứng](../evidence/README.md). Để chụp lại, cài package `playwright` ở thư mục công cụ và trỏ `HW05_PLAYWRIGHT_ROOT` vào thư mục chứa `node_modules`. Chạy runner trong một terminal và script chụp trong terminal khác. Ví dụ với Load, script đợi đến khoảng giây 38 rồi chụp đầu ra CLI và số liệu từ hai tiến trình còn chạy.

```powershell
node scripts/capture_evidence.mjs run results/load/demo-load evidence/load-demo.png 38
```

Máy cần Chrome. Ảnh Playwright lấy từ stdout của JMeter và mẫu CPU/RAM theo PID. Khi thu video, dùng Task Manager bên cạnh cửa sổ đang hiển thị JMeter. Screenshot Playwright và video có vai trò khác nhau, vì video bổ sung giọng nói và thao tác của sinh viên.
