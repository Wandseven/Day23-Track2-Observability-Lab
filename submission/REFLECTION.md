# Day 23 Lab Reflection

> Fill in each section. Grader reads the "What I'd change" paragraph closest.

**Student:** Nguyễn Tuấn Kiệt

**Submission date:** 2026-05-11

**Lab repo URL:** https://github.com/Wandseven/Day23-Track2-Observability-Lab.git

---

## 1. Hardware + setup output

Paste output of `python3 00-setup/verify-docker.py`:

```
Docker:        OK  (29.3.1)
Compose v2:    OK  (5.1.1)
RAM available: 7.62 GB (OK)
Ports free:    OK
Report written: 00-setup/setup-report.json
```

---

## 2. Track 02 — Dashboards & Alerts

### 6 essential panels (screenshot)

Drop `submission/screenshots/dashboard-overview.png`.

### Burn-rate panel

Drop `submission/screenshots/slo-burn-rate.png`.

### Alert fire + resolve

| When | What | Evidence |
|---|---|---|
| _T0_ | killed `day23-app`         | screenshot `alertmanager-firing.png` |
| _T0+90s_ | `ServiceDown` fired   | screenshot `slack-firing.png` |
| _T1_ | restored app              | — |
| _T1+60s_ | alert resolved        | screenshot `slack-resolved.png` |

### One thing surprised me about Prometheus / Grafana

Surprised by how Alertmanager grouping works, but even more surprised by how Docker's image layering affects development—I spent time troubleshooting code changes that weren't being reflected because the app container didn't have a volume mount, requiring a full rebuild to see the new tracing logic.

---

## 3. Track 03 — Tracing & Logs

### One trace screenshot from Jaeger

Drop `submission/screenshots/jaeger-trace.png` showing `predict` span nesting `embed-text → vector-search → generate-tokens` spans.

### Log line correlated to trace

Paste the log line and the trace_id it links to:

```json
{"model": "llama3-mock", "input_tokens": 4, "output_tokens": 24, "quality": 0.896, "duration_seconds": 0.3015, "trace_id": "fe992dda8963884bd0dbdc90c5791ffb", "event": "prediction served", "level": "info", "timestamp": "2026-05-11T04:27:30.370289Z"}
```

Trace ID: `fe992dda8963884bd0dbdc90c5791ffb`

### Tail-sampling math

If service produces $N$ traces/sec, with $E$ errors, $S$ slow (>2s), and $H$ healthy/fast:
Fraction kept = $(E + S + 0.01 * H) / N$.
Our policy keeps 100% of errors and slow traces, and 1% of healthy/fast traces to minimize storage while keeping diagnostic signal.

---

## 4. Track 04 — Drift Detection

### PSI scores

Paste `04-drift-detection/reports/drift-summary.json`:

```json
{
  "prompt_length": { "psi": 3.461, "drift": "yes" },
  "embedding_norm": { "psi": 0.0187, "drift": "no" },
  "response_length": { "psi": 0.0162, "drift": "no" },
  "response_quality": { "psi": 8.8486, "drift": "yes" }
}
```

### Which test fits which feature?

- **prompt_length**: PSI/KL (detects distribution shift in text inputs).
- **embedding_norm**: KS (detects small distribution shifts in continuous values).
- **response_quality**: PSI (critical for monitoring model regression).

---

## 5. Track 05 — Cross-Day Integration

### Which prior-day metric was hardest to expose? Why?

The llama.cpp metrics from Day 20 were hardest because the server doesn't expose Prometheus metrics natively. We had to use a sidecar scraper to transform its JSON health/metrics into a Prometheus-readable format.

---

## 6. The single change that mattered most

The addition of the `inference_quality_score` as a Prometheus Gauge was the single most impactful change. While standard RED metrics (Rate, Error, Duration) tell us if the service is "up", they don't tell us if the AI is "hallucinating" or providing low-quality answers. By piping the evaluation score directly into our metrics stack, we can alert on model regression in real-time.

This connects to the concept of the "Fourth Pillar" of observability mentioned in the deck—AI-specific metrics that go beyond system health to capture business/model value.
