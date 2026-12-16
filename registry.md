# Radmin registry - FIT4110 Buoi 3 D4

| Vai tro | Ma nhom | IP Radmin | Port | Trang thai |
|---|---|---:|---:|---|
| Provider endpoint do nhom cung cap | D4 | 26.129.221.86 | 8000 | GET /health tra 200 tu may dieu khien |
| Provider adapter cua may dieu khien | D4 | 26.72.131.250 | 8000 | GET /health tra 200 noi bo; can xac nhan co phai provider thuc khong |
| Consumer candidate | D3 | 26.141.222.218 | 8000 | Probe tu may dieu khien timeout; chua co request consumer |
| Consumer candidate | D2 | 26.148.31.99 | 8000 | Probe tu may dieu khien timeout; chua co request consumer |

Contract: `http://26.129.221.86:8000` (provider URL user specified). Do not publish this internal registry publicly; repository must be Private.
