# Postmortem: Incident-01 — The Dependency Failure (Error Storm)

**Date:** 2026-05-11
**Status:** Resolved
**Severity:** Critical

## 1. Summary
Dịch vụ `inference-api` trải qua một đợt bùng phát lỗi 503 liên tục trong vòng 5 phút, khiến tỉ lệ thành công của các request giảm xuống dưới 10%. Hệ thống cảnh báo đã phát hiện và thông báo qua Slack ngay lập tức.

## 2. Timeline (TTD/TTM)
- **05:01:24**: Chaos script bắt đầu gửi 100 request lỗi.
- **05:02:10**: Alert `ServiceDown` chuyển sang trạng thái `Firing` trong Alertmanager.
- **05:02:25**: Thông báo Slack `🚨 CRITICAL` được gửi đến đội ngũ On-call.
- **05:03:00**: Chaos script kết thúc.
- **05:04:00**: Hệ thống phục hồi, Slack gửi thông báo `✅ RESOLVED`.

**Time to Detection (TTD):** 46 giây.
**Time to Mitigation (TTM):** 96 giây (tự phục hồi sau khi ngừng chaos).

## 3. Detection
Sự cố được phát hiện bởi alert rule `ServiceDown` trong Prometheus, dựa trên metric `up == 0` hoặc tỉ lệ lỗi tăng vọt. Dashboard "AI Service Overview" hiển thị một đường dốc đỏ thẳng đứng trong biểu đồ "Error Rate".

## 4. Root Cause Analysis
Phân tích Jaeger Traces cho thấy các request bị lỗi ngay từ bước khởi đầu với mã lỗi 503. Nguyên nhân là do dependency giả lập (mock inference) bị ép buộc trả về lỗi thông qua cờ `fail=True`. Trong thực tế, điều này tương đương với việc Model Serving (vLLM/llama.cpp) bị treo hoặc quá tải.

## 5. Action Items
- [x] **Cải thiện Alert**: Giảm `group_wait` từ 30s xuống 10s để rút ngắn TTD.
- [ ] **Khắc phục**: Triển khai cơ chế Circuit Breaker để bảo vệ hệ thống khi dependency gặp lỗi.
- [ ] **Dashboard**: Thêm panel hiển thị trạng thái sức khỏe (Healthz) của các upstream dependencies.
