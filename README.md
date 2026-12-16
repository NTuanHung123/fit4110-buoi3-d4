# FIT4110 Buoi 3 - D4 Device Handover API

## Nhom
- Ma nhom: D4
- Thanh vien:
  - Dong Duc Hoang, 1871020258
  - Nong Ngon Hai, 1871020212
  - Bui Van Minh, 1871020397
  - Nguyen Tuan Hung, 1871020283
- Vai tro provider/consumer/thu ky: chua duoc nhom phan cong trong thong tin da nhan.

## Hop dong va API
- OpenAPI: `openapi.yaml` (OpenAPI 3.0.3)
- Provider URL do nhom cung cap: `http://26.129.221.86:8000`
- Endpoints: `GET /health`, `GET /v1/device-handovers/{handoverId}`, `POST /v1/device-handovers`
- Xac thuc theo hop dong: header `X-API-Key`; moi request duoc truy vet bang `X-Request-Id`.
- Python backend mau: `src/server.py`; khoi dong local bang `.\run_server.ps1`.

## Ket qua da kiem
- Local provider: health 200, business GET 200/401, POST 201/400/401/403/409, GET not found 404. Log ca local: `evidence/local-verification.txt` va `test_local_results.txt`.
- Provider URL 26.129.221.86:8000/health da tra 200 khi goi tu may dieu khien. IP adapter Radmin tren may dieu khien la 26.72.131.250.
- Consumer candidate D3 26.141.222.218 va D2 26.148.31.99 chua phan hoi tren cong 8000 khi probe tu may dieu khien. Consumer can tu gui request toi provider de hoan tat minh chung cheo may.

## Consumer can lam
1. Tren may D3 hoac D2, mo Postman va import `postman/collection.json`.
2. Dat `baseUrl` thanh `http://26.129.221.86:8000` va dat API key demo duoc provider cap trong local environment (khong export/chia se key).
3. Gui `GET /health`, sau do `GET /v1/device-handovers/HD001` voi `X-Request-Id` doc nhat.
4. Gui mot ca loi rieng, vi du GET voi ma khong ton tai; ghi response, status, requestId.
5. Provider tim cung requestId trong terminal/log. Luu anh consumer va anh log vao `evidence/`.

Khong danh dau dat cho request localhost hoac request do chinh provider tu goi vao IP Radmin cua minh.

## Chua hoan tat
- Request success va error tu may consumer qua Radmin, cung anh consumer/provider khop requestId.
- Dien vai tro, ten/lop neu can vao phieu Lab.
- Tao GitHub repository private, moi giang vien, push commit va ghi hash. Chua co username nhom/giang vien.
- FE/client hai BE va downstream la phan phu thuoc/tu chon, chua co bang chung.

Chi push vao kho Private. Khong dua API key that, environment that, database hoac thong tin ca nhan vao Git.
## Request from a consumer PC
On one D3/D2 consumer computer, open PowerShell and run the health check first:

```powershell
curl.exe -i -H "X-Request-Id: D3-D4-health-01" http://26.129.221.86:8000/health
```

Then import `postman/collection.json` into Postman, set the local `baseUrl` to `http://26.129.221.86:8000`, and set the provider-approved lab API key in the local environment. Send the GET request and one error case. Do not export or commit the environment containing the key. Send the provider the exact X-Request-Id so they can find it in their terminal log.
