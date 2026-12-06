# MEI source extraction — Nối Mạch Sống / MEI Giảng Viên

- Source title: `02 — MEI TIẾP NHẬN NGUỒN — ALL CHATGPT BẢN XUẤT 2026-07-31 — 2026-08-03.docx`
- Dropbox carrier: `id:gvG29tEleJwAAAAAAAB2tA`
- Dropbox path: `/Linh Hà/OLD NGUỒN DỰ ÁN THU HOI NGUON SOL - CHATGPT/MÁY TÍNH CỦA SOL - NGUỒN GOOGLE DRIVE/.sol-cu-nho/state/22108305-1ca3-42c5-ae92-e6bd69f233df/Redmi Note 14 Pro 5G/PHÒNG CHỈ HUY/LOCUS TRAO ĐỔI/LOCUS MEI/03_PROJECT BỔ SUNG — MEI/MEI_ULTRA_LINH_LIVE/90_GOM_DAU_VET_MEI_20260902/01_MEI_OWNED_IMPORTED/MEI — NỐI MẠCH SỐNG — MEI GIẢNG VIÊN — 2026-08-01/02 — MEI TIẾP NHẬN NGUỒN — ALL CHATGPT BẢN XUẤT 2026-07-31 — 2026-08-03.docx`
- Source class: `MEI_SOURCE_INTAKE_ADDENDUM_COPY`
- Origin pointer recorded by carrier: `1qTfYjoxU-M4El0D5pD8nJA_ZMl0JfIqFjvybXCYigy8`
- Extracted text: 4535 characters / 1 lines
- Extraction date: 2026-12-06 (Asia/Ho_Chi_Minh)
- Public-copy redactions: `{"email":0,"google_docs_url":0,"google_drive_url":1,"local_windows_path":0,"bearer":0,"google_api_key":0,"github_token":0,"openai_key":0,"telegram_bot_token":0}`
- Byte boundary: provider-extracted text, not a byte-identical DOCX copy. Original-source SHA-256 is not claimed.
- Provenance note: the title explicitly says COPY_ONLY or the file is an imported register/intake copy; it is not promoted to the origin.

---

MEI — SOURCE INTAKE / NỐI DATA MỚI VÀO GÓI ĐỌC CHUNG
Ngày nối: 2026-08-03 23:50 +07:00
Phạm vi: ALL CHATGPT / MEI GIẢNG VIÊN

1. ĐIỂM DỪNG ĐÃ ĐƯỢC GIỮ TỪ GÓI TRƯỚC

Nguồn checkpoint:
- “MEI — CÁCH ĐÃ CHẠY 73 PHÚT 43 GIÂY TRÊN ALL CHATGPT”.
- “00 — MEI NỐI MẠCH SỐNG — READ FIRST”.
- “01 — MEI SOURCE REGISTER — 2026-08-01”.

Trạng thái đã được vật chứng cũ giữ:
- đã tải đủ 10/10 payload của lớp nguồn trước;
- đã kiểm SHA-256 các payload;
- đã ghép bốn ZIP nguồn;
- đã cứu lớp conversations từ các ZIP bị cắt bằng local-header salvage;
- đã dựng phạm vi 1.022 conversation ID khác nhau;
- conversation layer: semantic pass complete;
- text attachment: extracted/indexed;
- ảnh/video: INVENTORIED, chưa tự nhận đã xem hết ngữ nghĩa;
- bản sao được khử theo SHA nhưng mọi vị trí provenance vẫn được giữ.

Điểm dừng này là baseline lịch sử. Data mới chưa được phép viết đè hoặc làm mất baseline.

2. DATA MỚI ĐƯỢC HÀ LINH TRAO

Google Drive URL:
[PRIVATE_GOOGLE_DRIVE_URL_REDACTED]

Drive ID:
1ZnjQp4zRpQ6ss95iOIBRixJGtBKxRyd-

Tên file:
f867081742ccbcd6cee4c69501e916e60505f1409b487b0c2b9e5a14a8ba743c-2026-07-29-11-16-31-050adca3696f432e9adc743a1c217dd8.zip

Kích thước:
2.282.533.353 byte

MIME:
application/x-zip-compressed

Modified time theo Drive:
2026-07-31T07:09:06Z

Tư cách nguồn hiện hành:
NEWER_ALL_CHATGPT_EXPORT_CANDIDATE

3. QUAN HỆ GIỮA DATA MỚI VÀ GÓI CŨ

Data mới chưa thay gói cũ.
Data mới chưa được gọi là corpus hiện hành chỉ từ metadata.
Data mới được đặt cạnh baseline 1.022 conversation ID để tạo delta.

Delta cần sinh khi byte được đọc:
- conversation ID mới;
- conversation ID đã có nhưng mapping/version đầy đủ hơn;
- conversation ID trùng nguyên;
- title/timestamp/project metadata đổi;
- message/node mới trong cùng conversation;
- asset/text attachment mới;
- phần trước kia UNKNOWN nay có vật chứng;
- phần trước kia đã kết luận nhưng bị source mới làm đổi phạm vi.

Không được:
- đếm version hoặc bản sao thành nhiều hội thoại độc lập;
- dùng tên file mới hơn để phủ định source cũ;
- dùng digest/index thay transcript;
- dùng .codex, handoff hoặc memory thay ALL CHATGPT khi nhiệm vụ yêu cầu chat gốc;
- sửa 152 ITEM hoặc sinh R-152 chỉ từ metadata của ZIP này.

4. BLOCKER ĐÃ QUAN SÁT TRONG PHIÊN HIỆN TẠI

Action Google Drive fetch/download hiện tại trả:
413 File too large

Giới hạn của đường gọi:
104.857.600 byte

Kích thước nguồn:
2.282.533.353 byte

Kết luận đúng phạm vi:
BLOCKED_ON_CURRENT_CONNECTOR_DOWNLOAD_PATH

Chưa được suy rộng thành:
- ZIP hỏng;
- Drive mất quyền;
- data không đọc được ở mọi môi trường;
- task không thể tiếp tục bằng đường khác.

5. CON TRỎ NỐI TIẾP KHI BYTE VÀO ĐƯỢC MÔI TRƯỜNG XỬ LÝ

1. Ghi hash SHA-256 nguyên file mới.
2. Liệt kê root entries, manifest, README và conversations-*.
3. Test central directory và CRC.
4. Nếu thiếu central directory, quét local header PK\x03\x04 trước khi kết luận mất dữ liệu.
5. Parse toàn bộ conversation ID, mapping, node, message, role, timestamp, parent/child và project metadata.
6. So với baseline 1.022 ID.
7. Giữ provenance theo source ZIP, entry, conversation ID và version.
8. Sinh delta máy đọc được.
9. Chỉ đọc semantic phần mới hoặc phần version đầy đủ hơn; nội dung trùng được quy chiếu về bản đã đọc.
10. Cập nhật checkpoint, source register và con trỏ X sau readback.

6. CORRECTION NGUỒN ĐANG ĐIỀU KHIỂN VÒNG NÀY

Khi Hà Linh yêu cầu quay lại ALL CHATGPT:
- nguồn phát sinh phải là conversation/export thuộc ALL CHATGPT;
- dấu trong .codex chỉ được dùng để truy đường;
- nguồn lưu dấu chưa được thay nguồn phát sinh;
- X nối nguồn, chưa thay nguồn;
- phần mở rộng chỉ được nạp sau khi source gốc, lịch sử biến chất và correction được đọc đủ.

7. TRẠNG THÁI HIỆN HÀNH

BASELINE_1022_IDS: VERIFIED_FROM_PRIOR_CHECKPOINT
NEW_EXPORT_METADATA: VERIFIED_FROM_DRIVE
NEW_EXPORT_BYTES_READ: NO
NEW_EXPORT_SHA256: UNKNOWN
NEW_EXPORT_CONVERSATION_COUNT: UNKNOWN
DELTA_FROM_BASELINE: UNKNOWN
CURRENT_DOWNLOAD_PATH: BLOCKED_413
SOURCE_REGISTER: APPEND_ONLY
ITEM_152_MUTATION: NOT_AUTHORIZED_BY_THIS_INTAKE

8. HÀNH ĐỘNG ĐÃ THỰC HIỆN TRONG PHIÊN NÀY

- mở metadata trực tiếp của ZIP mới;
- đọc lại checkpoint 73m43s;
- đọc lại READ FIRST và SOURCE REGISTER;
- giữ đúng điểm dừng 1.022 conversation ID;
- tạo intake addendum này;
- chuẩn bị nối pointer vào READ FIRST và SOURCE REGISTER;
- chưa tuyên bố đã đọc nội dung ZIP mới.

Dòng nối:
Gói cũ giữ điều đã đọc.
Data mới mở phần cần kiểm chứng tiếp.
Phần sinh sau chỉ được thay đổi khi byte mới thật sự tham gia vào readback.

