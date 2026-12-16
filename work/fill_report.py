from docx import Document
from docx.shared import Pt
from pathlib import Path

src = Path(r'C:\Users\ADMIN\Downloads\FIT4110_Buoi3_LabReport.docx')
out = Path(r'C:\Lap3\FIT4110_Buoi3_LabReport_D4_partial.docx')
doc = Document(src)

def set_p(p, text):
    runs = p.runs
    if runs:
        runs[0].text = text
        for r in runs[1:]:
            r.text = ''
    else:
        p.add_run(text)

def set_cell(cell, text):
    p = cell.paragraphs[0]
    set_p(p, text)
    for para in cell.paragraphs[1:]:
        set_p(para, '')
    for run in p.runs:
        run.font.size = Pt(7.5)

repl = {
2: 'Đội:   ☐ EventHub A   ☒ AssetDesk B        Mã nhóm:  D4',
3: 'Lớp:  Chưa cung cấp   Ngày: 15/12/2026',
4: 'Provider, chạy API và giữ log:  Chưa phân công',
5: 'Consumer, gửi request:  Chưa phân công (D3/D2 hỗ trợ)',
6: 'Thư ký, ghi phiếu và dựng kho:  Chưa phân công',
7: 'FE hoặc BFF, nếu có:  Chưa thử',
8: 'Tệp hợp đồng và phiên bản:  openapi.yaml, OpenAPI 3.0.3',
9: 'Endpoint nhóm chọn kiểm chứng:  GET /v1/device-handovers/HD001',
14: 'Nhóm D4 phụ trách phân hệ bàn giao thiết bị trong AssetDesk.',
15: 'Luồng tổng: đặt mượn → bàn giao thiết bị → trả thiết bị.',
17: 'Bước đã làm: chạy API bàn giao và kiểm tra request/response tại provider.',
18: 'Bước còn chờ: consumer gọi chéo Radmin; nối với nhóm/BE khác.',
19: 'Nhóm cung cấp API cho:  Chưa xác định   Nhóm mình gọi API của: Chưa xác định',
20: 'Sơ đồ:   FE/BFF chưa thử → BE D4 /v1/device-handovers → BE khác chưa xác định → kết quả chưa kiểm',
23: 'Provider, mã máy:  Chưa xác nhận   IP Radmin: 26.129.221.86   Cổng: 8000',
24: 'Consumer, mã máy:  D3 26.141.222.218 / D2 26.148.31.99   Cùng mạng: Chưa kiểm từ consumer',
25: 'Lệnh chạy server:  .\\run_server.ps1   Bind 0.0.0.0?  Có trong mã mẫu',
38: 'BE1:  D4   path: /v1/device-handovers   kết quả: local tests đạt',
39: 'BE2:  Chưa xác định   path: Chưa xác định   kết quả: Chưa thử',
40: 'Đã có:  ☒ client dòng lệnh tạm   ☐ FE hiển thị dữ liệu và lỗi   ☐ chưa thử',
42: 'Khi một BE lỗi: FE/client hai BE chưa thử; chưa có kết quả người dùng.',
43: 'Không kết luận màn hình lỗi khi chưa kiểm thử.',
45: 'Còn thiếu: consumer gọi D3/D2 qua Radmin, ảnh response và log có cùng ID,',
46: 'FE/BFF nối hai BE và bằng chứng GitHub private trước khi hoàn tất luồng.',
51: 'Đường dẫn kho:   Chưa tạo (GitHub private)',
52: 'Chế độ kho:  Chưa tạo          Đã mời giảng viên:  Chưa',
53: 'Mã commit cuối đã push:  Chưa có',
54: 'Thời điểm push:  Chưa push',
57: '☒  README.md đã điền số liệu hiện có; phần consumer/GitHub ghi đang chờ',
58: '☒  openapi.yaml, src/, postman/collection.json, registry.md, tickets.md, .gitignore',
59: '☒  postman/environment.example.json chỉ có URL mẫu và key để trống',
60: '☐  evidence/ đủ bốn ảnh: chưa có ảnh consumer/provider/log/case error',
61: '☒  Không có mật khẩu hay API key thật trong bộ dự án',
62: '☒  Không có environment.json thật, .env hay cơ sở dữ liệu',
63: '☐  Ảnh bằng chứng chưa chụp',
64: '☒  Dữ liệu thử trong bộ mã là dữ liệu giả',
68: '☐ Đạt  — chưa đủ bằng chứng consumer, log chung ID và ca lỗi chéo máy.',
69: '☒ Đạt một phần  — API chạy và ca local đã kiểm; liên máy/GitHub còn thiếu.',
70: '☐ Chưa kiểm  — đã có các kết quả provider local được ghi lại.',
72: 'Lý do: API provider và ca local đã kiểm; consumer chưa gửi request qua Radmin,',
73: 'chưa có ảnh/log chéo máy và chưa tạo kho GitHub private.',
}
for i, text in repl.items():
    set_p(doc.paragraphs[i], text)

# Contract/code matrix
T = doc.tables
matrix = [
 ['Mục','Theo OpenAPI v1','Trong code đang chạy','Khớp hay lệch'],
 ['Method + path','GET /health; GET /v1/device-handovers/{handoverId}; POST /v1/device-handovers','Các route trên có trong backend mẫu','☒ Khớp (backend mẫu)'],
 ['Trường bắt buộc trong body','deviceId, sender, receiver, handoverDate, condition','Backend kiểm tra đủ 5 trường','☒ Khớp'],
 ['Response thành công + status','Health 200; GET 200; POST 201','Backend local đã trả 200/201','☒ Khớp'],
 ['Response lỗi + status','400, 401, 403, 404, 409; thêm 500/503 trong hợp đồng','Đã kiểm local 400/401/403/404/409; 500/503 chưa thử','☒ Khớp một phần; T-02'],
]
for ri,row in enumerate(matrix):
    for ci,txt in enumerate(row): set_cell(T[0].rows[ri].cells[ci],txt)

trials = [
 ['/health tại provider','http://127.0.0.1:8000/health','200, status UP','evidence/local-verification.txt','☒ Đạt (local)'],
 ['Endpoint v1 tại provider','GET http://127.0.0.1:8000/v1/device-handovers/HD001','200; cùng ID trong test/log local','evidence/local-verification.txt','☒ Đạt (local)'],
 ['/health từ consumer qua Radmin','http://26.129.221.86:8000/health','200 khi probe từ máy điều khiển; không phải consumer','evidence/radmin-address-checks.txt','☐ Chưa thử từ consumer'],
 ['Endpoint v1 từ consumer qua Radmin','http://26.129.221.86:8000/v1/device-handovers/HD001','Chưa có request consumer; demo-admin trả 401 tại IP này','tickets.md, T-01/T-02','☐ Chưa thử'],
]
for ri,row in enumerate(trials,1):
    for ci,txt in enumerate(row): set_cell(T[1].rows[ri].cells[ci],txt)

success = ['Provider local → API local','GET http://127.0.0.1:8000/v1/device-handovers/HD001','Không có body; API key demo local','200, trả phiếu HD001','buoi3-D4-local-get-01','Có dòng log local được ghi trong evidence','evidence/local-verification.txt','Phiếu mẫu HD001 tồn tại']
error = ['Provider local → API local','GET http://127.0.0.1:8000/v1/device-handovers/HD999','API key demo local; mã không tồn tại','404 HANDOVER_NOT_FOUND','buoi3-D4-local-404-01','Có dòng log local được ghi trong evidence','evidence/local-verification.txt','Request tới server nhưng không có phiếu HD999']
for ri,label in enumerate(['','Ca thành công','Ca lỗi']):
    if ri==0: continue
for row_i,val in enumerate(success,1): set_cell(T[2].rows[row_i].cells[1],val)
for row_i,val in enumerate(error,1): set_cell(T[2].rows[row_i].cells[2],val)

# Other cases: use concise factual observed results
other = [
 ['Body sai hoặc thiếu trường','400','400 Bad Request','INVALID_HANDOVER_DATA; buoi3-D4-local-400-01','☒ Đạt local'],
 ['ID không tồn tại','404','404 Not Found','HANDOVER_NOT_FOUND; buoi3-D4-local-404-01','☒ Đạt local'],
 ['Xung đột nghiệp vụ','409','409 Conflict','HANDOVER_CONFLICT; buoi3-D4-local-409-01','☒ Đạt local'],
 ['Thiếu API key','401','401 Unauthorized','UNAUTHORIZED; buoi3-D4-local-401-01','☒ Đạt local'],
 ['API key thiếu quyền','403','403 Forbidden','FORBIDDEN; buoi3-D4-local-403-01','☒ Đạt local'],
 ['BE phụ thuộc tạm dừng','Chưa thử','Chưa thử','Chưa có dịch vụ phụ thuộc/route được xác nhận','☒ Chưa thử'],
 ['BE phụ thuộc khôi phục, /health','200','Chưa thử','Chưa thử dịch vụ phụ thuộc','☒ Chưa thử'],
]
for ri,row in enumerate(other,1):
    for ci,txt in enumerate(row): set_cell(T[3].rows[ri].cells[ci],txt)# Contract uses X-API-Key rather than JWT/token.
set_cell(T[3].rows[4].cells[0], 'Thiếu API key')
set_cell(T[3].rows[5].cells[0], 'API key thiếu quyền')

# Tickets
rows = [
 ['T-01','Consumer D3/D2 gọi GET /health và GET v1 tới 26.129.221.86:8000','Kỳ vọng có response; từ consumer chưa có kết quả','Chưa có consumer ID/ảnh; consumer cần gửi','Consumer/provider, chưa phân công','☐ Chưa'],
 ['T-02','GET HD001 tới 26.129.221.86 với demo-admin mẫu','Kỳ vọng demo key được chấp nhận; thực tế 401','401 UNAUTHORIZED','Provider cấp lab key đúng; không ghi key vào phiếu','☐ Chưa'],
 ['T-03','Tạo kho private và mời giảng viên','Kỳ vọng private repo + collaborator; chưa tạo','Chưa có URL/commit','Thư ký, chưa phân công','☐ Chưa'],
]
for ri,row in enumerate(rows,1):
    for ci,txt in enumerate(row): set_cell(T[4].rows[ri].cells[ci],txt)

# Improve readability in dense data tables while preserving the template's table and cell styles.
for table in T:
    for row in table.rows[1:]:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(0)
                for run in p.runs:
                    run.font.size = Pt(7.5)

while doc.paragraphs and not doc.paragraphs[-1].text.strip():
    last = doc.paragraphs[-1]._element
    last.getparent().remove(last)
doc.save(out)
print(out)


