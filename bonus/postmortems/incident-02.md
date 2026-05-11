# Postmortem: Incident-02 — The Slow Death (Latency Spike)

**Date:** 2026-05-11
**Status:** Resolved
**Severity:** Warning -> Critical

## 1. Summary
Thời gian phản hồi (p99 latency) của endpoint `/predict` tăng đột biến từ 300ms lên hơn 3s trong vòng 2 phút do bị tràn ngập bởi hàng loạt request đồng thời (concurrent requests).

## 2. Timeline
- **05:01:59**: Chaos script kích hoạt 200 luồng gửi request đồng thời.
- **05:02:45**: Prometheus ghi nhận `http_request_duration_seconds` vượt ngưỡng 2s.
- **05:03:15**: Alert `HighLatency` bắn về Slack.
- **05:04:30**: Lưu lượng truy cập giảm dần, hệ thống ổn định trở lại.

**Time to Detection (TTD):** 76 giây.
**Time to Mitigation (TTM):** 151 giây.

## 3. Detection
Phát hiện qua Panel "p99 Latency" trên Dashboard Grafana. Đường biểu đồ vượt qua ngưỡng cảnh báo màu cam (2s). 

## 4. Root Cause Analysis
Hệ thống sử dụng Uvicorn với một worker duy nhất. Khi nhận 200 request cùng lúc, hàng đợi của Event Loop bị nghẽn (Blocking). Jaeger Traces cho thấy các span `predict` bị kéo dài bất thường ngay cả ở các tác vụ tính toán nhẹ.

## 5. Action Items
- [ ] **Scale Out**: Tăng số lượng Uvicorn workers lên bằng số CPU cores (`--workers 4`).
- [ ] **Rate Limiting**: Triển khai middleware giới hạn số lượng request từ một client trong một khoảng thời gian.
- [ ] **Monitoring**: Thêm metric theo dõi độ dài hàng đợi (Queue length) của Event Loop.
