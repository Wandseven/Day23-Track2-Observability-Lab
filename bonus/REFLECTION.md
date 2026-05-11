# Bonus Challenge Reflection

## 1. Điều gì làm bạn ngạc nhiên nhất?
Tôi thực sự bất ngờ về sự khác biệt giữa **Time to Detection (TTD)** trên lý thuyết và thực tế. Mặc dù chúng ta thiết lập alert rule rất chặt chẽ, nhưng độ trễ của việc scrape dữ liệu (Prometheus scrape interval) và việc gom nhóm cảnh báo (Alertmanager group_wait) có thể làm chậm quá trình thông báo thêm 30-60 giây. Trong một hệ thống quy mô lớn, 60 giây này có thể tương đương với hàng nghìn khách hàng bị ảnh hưởng.

Ngoài ra, việc quan sát "Silent Killer" (Data Drift) cho thấy Observability không chỉ là về hạ tầng (CPU/RAM) mà còn là về **Chất lượng dữ liệu**. Hệ thống có thể hoàn toàn "xanh" về mặt kỹ thuật (200 OK) nhưng vẫn đang "hỏng" về mặt giá trị nếu dữ liệu đầu vào bị trôi lệch.

## 2. Nếu có thêm 8 giờ nữa, bạn sẽ xây dựng cái gì tiếp theo?
Tôi sẽ tập trung vào **"Automated Remediation" (Tự động khắc phục)**:
- Kết nối Prometheus Alert với một Webhook có khả năng kích hoạt **Kubernetes HPA** (Horizontal Pod Autoscaler) để tự động tăng số lượng instance khi phát hiện Latency Spike.
- Xây dựng một **Shadow Pipeline**: Khi phát hiện Drift, hệ thống tự động đẩy một phần traffic sang một mô hình dự phòng (Backup model) hoặc một phiên bản đang thử nghiệm để so sánh kết quả.
- Tích hợp **Loki (Log Aggregation)** sâu hơn để từ Dashboard Grafana, tôi có thể click thẳng vào một điểm bất thường trên biểu đồ và xem ngay các dòng log chi tiết của request đó mà không cần tra cứu thủ công.

---
**On-call Engineer:** Nguyễn Tuấn Kiệt
**Project:** Day 23 Observability Bonus Challenge
