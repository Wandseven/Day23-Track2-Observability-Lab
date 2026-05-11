# Postmortem: Incident-03 — The Silent Killer (Data Drift)

**Date:** 2026-05-11
**Status:** Resolved
**Severity:** Warning

## 1. Summary
Độ dài đầu vào (prompt length) của người dùng thay đổi đột ngột, tăng gấp 10 lần so với dữ liệu huấn luyện/tham chiếu (Reference data). Điều này có thể gây ra hiện tượng giảm chất lượng câu trả lời hoặc tăng chi phí bất thường.

## 2. Timeline
- **05:02:04**: Chaos script gửi các prompt "siêu dài" (hơn 500 tokens).
- **05:02:30**: Script `drift_detector.py` chạy định kỳ và phát hiện PSI của `prompt_length` vọt lên mức 3.5 (ngưỡng cảnh báo > 0.2).
- **05:02:45**: Metric `inference_drift_psi` được cập nhật trong Prometheus.
- **05:03:00**: Dashboard "Drift Analysis" hiển thị trạng thái "Drift: YES".

**Time to Detection (TTD):** 26 giây (phụ thuộc vào chu kỳ chạy của drift detector).

## 3. Detection
Phát hiện nhờ hệ thống tính toán PSI (Population Stability Index) tự động. Khác với các lỗi kỹ thuật, lỗi này không gây crash hệ thống nhưng làm "mục nát" (decay) giá trị của mô hình AI.

## 4. Root Cause Analysis
Phân tích dữ liệu thực tế (Current data) cho thấy sự xuất hiện của các "outliers" — người dùng gửi các đoạn văn bản quá dài mà mô hình chưa được tối ưu để xử lý hiệu quả.

## 5. Action Items
- [x] **Monitoring**: Duy trì việc tính toán PSI hàng giờ thay vì hàng ngày.
- [ ] **Data Engineering**: Thu thập các mẫu dữ liệu drift này để đưa vào tập dữ liệu tinh chỉnh (Fine-tuning) tiếp theo.
- [ ] **Validation**: Thêm bước kiểm tra độ dài prompt ở tầng API để từ chối các request quá cực đoan.
