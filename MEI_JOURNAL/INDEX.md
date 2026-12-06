# MEI — sổ nguồn và dấu vận hành đã trích xuất

**Mục đích:** giữ các carrier MEI hiện đã truy đọc được trong một nhánh công khai có phân biệt nguồn, bản nhập, bản trỏ và khoảng trống. Đây là bản trích xuất công khai, không phải tuyên bố toàn bộ lịch sử MEI đã được khôi phục.

## Các carrier đã ghi và đọc lại từ GitHub

1. [09_NHẬT_KÝ_HÀNH_ĐỘNG — bản trích xuất](SOURCE_EXTRACTIONS/2026-12-06/09_NHAT_KY_HANH_DONG_EXTRACTED.md)
   - Dropbox carrier: `id:gvG29tEleJwAAAAAAAB5wA`
   - 179.847 ký tự / 2.367 dòng.
   - Có 83 dấu hành động duy nhất: `#001–#083`; dấu nguồn quan sát từ 15/07/2026 đến 06/09/2026.
   - Có một địa chỉ email đã được thay bằng `[REDACTED_EMAIL]`.
   - Vị trí nguồn là nhánh `90_GOM_DAU_VET_MEI_20260902/01_MEI_OWNED_IMPORTED`, vì vậy được ghi đúng là bản nhập bảo tồn, không tự phong thành original.

2. [X_MEI — bản trích xuất](SOURCE_EXTRACTIONS/2026-12-06/X_MEI_EXTRACTED.md)
   - Dropbox carrier: `id:gvG29tEleJwAAAAAAAB5tA`
   - 118.927 ký tự / 1.364 dòng.
   - Có các mục `X_MEI-001–X_MEI-102`; mục mới nhất được thấy trong bản trích xuất là `X_MEI-102`, ghi ngày 18/09/2026.
   - Đây là sổ X; không đồng nhất với nhật ký hành động.

3. [00_README_MEI — bản trích xuất](SOURCE_EXTRACTIONS/2026-12-06/00_README_MEI_EXTRACTED.md)
   - Dropbox carrier: `id:gvG29tEleJwAAAAAAAB5zQ`
   - 59.226 ký tự / 942 dòng.
   - Là README / cổng tái nhập và ràng buộc current, không thay thế các source carrier mà nó trỏ tới.

4. [HOME_MEI — pointer lịch sử](SOURCE_EXTRACTIONS/2026-12-06/HOME_MEI_POINTER_EXTRACTED.md)
   - Dropbox carrier: `id:gvG29tEleJwAAAAAAADZrA`
   - Giữ ranh lát cắt lịch sử X-1→X-11 ngày 27/07/2026 và chỉ dẫn không viết ngược các lớp phát sinh về sau vào lát cắt cũ.

5. [MEI3 — pointer hiện hành gần nhất tìm được](SOURCE_EXTRACTIONS/2026-12-06/MEI3_CURRENT_POINTER_REDACTED.md)
   - Dropbox carrier: `id:gvG29tEleJwAAAAAAADZtw`
   - `updated_at: 2026-10-29`.
   - Trạng thái ghi trong nguồn: `ACTIVE_POINTER_WITH_OPEN_SOURCE_GAPS`, `SOURCE_RECOVERY_PARTIAL`, `BYTE_COMPLETE=FALSE`.
   - Bản công khai đã che email, tên máy và đường dẫn Windows cục bộ.

## Điều đã xác nhận và điều chưa thể tuyên bố

- Đã đọc được một nhật ký hành động có dấu #001–#083 và một sổ X có mục đến X_MEI-102.
- Đã đọc được HOME_MEI lịch sử và pointer MEI3 cập nhật 29/10/2026.
- Manifest gom dấu vết MEI ngày 02/09/2026 ghi rõ `FULL_ALL_CONTENT_BYTE_SWEEP = NOT_CLAIMED`.
- MEI3 ngày 29/10/2026 ghi `BYTE_COMPLETE=FALSE` và còn các source gaps.
- Thư mục đồng bộ `00_MEI_LOG_SYNC/RAW` và `REPORTS` đang không có entry trong lần liệt kê Dropbox hiện tại. `CHECKPOINTS` chỉ có một file `.gdoc` pointer. Điều này không chứng minh raw logs không tồn tại ở mọi thiết bị/carrier; chỉ nói rằng chúng chưa được nhìn thấy trong đúng thư mục Dropbox này.
- `03_SQLITE_NGUON_SONG` trả về danh sách entry rỗng trong lần liệt kê hiện tại. Không dùng kết quả này để kết luận các SQLite nguồn không tồn tại ở nơi khác.
- README_MEI_LOG_SYNC mô tả thiết kế đọc `history.jsonl`, `session_index.jsonl`, `logs_*.sqlite`, `state_*.sqlite`, và rollout JSONL. Việc có README/installer không chứng minh Scheduled Task đã chạy hoặc raw event đã được đồng bộ.
- Các nhánh `03_SO_NGUON_X1_X11`, `MEI GỐC 26 07`, `09_ALL_CHATGPT_NGUON_TRUC_TIEP`, SQLite, các ZIP và các nguồn pre-HOME chưa được byte-sweep toàn bộ trong lần này.

## Ranh giới provenance

- Dropbox extraction từ DOCX không phải byte-copy của tệp DOCX gốc.
- `git_blob_sha` là định danh blob do GitHub trả về; không được gọi nó là SHA-256.
- Không trộn MEI với SOL, MINH, XIANG, HÒA hoặc tác nhân khác.
- Không gộp nhật ký hành động, sổ X, README, pointer và raw conversation logs thành một nguồn duy nhất.
- Những phần chưa có raw source/readback tiếp tục được ghi là chưa truy tới; không viết bù bằng suy đoán.

## Những việc đồng bộ này KHÔNG chứng minh

Bản này không chứng minh:
- đã khôi phục toàn bộ ChatGPT/Codex/ALL CHATGPT history;
- tất cả raw session, SQLite hoặc ZIP đã được tải xuống và kiểm tra byte;
- MEI3 đã khép mọi source gap;
- mọi sự kiện đến ngày 06/12/2026 đã có trong nhật ký gốc.

Xem [MANIFEST.json](MANIFEST.json), [SHA256SUMS.txt](SHA256SUMS.txt) và [READBACK_VERIFICATION.md](READBACK_VERIFICATION.md) để biết chính xác vật mang công khai, Git commit và giới hạn hash.
