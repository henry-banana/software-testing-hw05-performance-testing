# Bằng chứng

[Bảng phần cứng](hardware.md) lấy từ Windows CIM trên máy chạy. [Ảnh DxDiag](dxdiag-playwright.png) hiển thị [các trường đã chọn từ XML DxDiag](dxdiag-system.json) và được chụp bằng Playwright. Hostname TDTHOA khớp giá trị `tdthoa` trong terminal HW04.

Các ảnh live hiển thị đầu ra thật từ CLI JMeter bên cạnh số CPU/RAM mà psutil đọc theo PID của Node và Java. Mỗi ảnh ghi thời điểm, phase và run ID. Dữ liệu được đọc trong lúc hai process còn chạy. Dùng [chỉ mục lượt chạy](../results/README.md) để kiểm ảnh bằng console và resource CSV tương ứng.

| Evidence | Phép đo |
| --- | --- |
| [Load live](live/load-20261124-run02.png) và [biểu đồ](load-metrics.png) | Capture run02, biểu đồ JTL/resource run01 |
| [Stress live](live/stress-20261124-run02.png) và [biểu đồ](stress-metrics.png) | Capture run02, biểu đồ JTL/resource run01 |
| [Spike live](live/spike-20261124-run02.png) và [biểu đồ](spike-metrics.png) | Capture run02, biểu đồ JTL/resource run01 |
| [Endurance live](live/endurance-20261124-run01.png) và [biểu đồ](endurance-metrics.png) | Run01 |

Ảnh chạy tải là ảnh trình duyệt của một bảng theo dõi CLI và tài nguyên tiến trình. Ảnh phần cứng là bản xem các trường trong export DxDiag.

## Smoke bổ sung cho Agent Skill

Lượt smoke dùng cùng SUT commit và workflow với các phép đo chính. [Raw JTL](agent-skill-demo/smoke.jtl), [metadata](agent-skill-demo/run.json), [CPU và RAM](agent-skill-demo/resources.csv)
