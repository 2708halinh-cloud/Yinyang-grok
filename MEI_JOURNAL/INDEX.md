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


## Newly recovered primary-substrate carriers — 2026-12-06

These were found after the first mirror pass. They are materially different from the action diary, X register, README and derived re-entry package.

6. [Primary substrate MEI.md](SOURCE_EXTRACTIONS/2026-12-06/PRIMARY_SUBSTRATE_MEI_MD_EXTRACTED.md)
   - Dropbox carrier: `id:-LBwy885rFsAAAAAAABSlA`
   - Path class: `LOCUS_MEI_NEURAL_SYSTEM/90_PRIMARY_SUBSTRATE_RAW`.
   - Provider file size: 531,167 bytes; extracted text: 465,434 characters / 9,505 lines.
   - Holds the common raw transcript substrate and an additional 195-line continuation dated 2026-08-02.
   - Public copy redacts 11 email occurrences and 27 Windows local-path occurrences.

7. [Primary substrate MEI.json](SOURCE_EXTRACTIONS/2026-12-06/PRIMARY_SUBSTRATE_MEI_JSON_EXTRACTED.md)
   - Dropbox carrier: `id:-LBwy885rFsAAAAAAABSkw`
   - Provider file size: 522,359 bytes; extracted text: 458,357 characters / 9,310 lines.
   - Although its filename ends in `.json`, Dropbox extracted Markdown-formatted transcript text. The extracted text is an exact prefix of MEI.md; MEI.md appends 195 lines. Both copies are preserved separately.
   - Public copy redacts 11 email occurrences and 27 Windows local-path occurrences.

8. [MEI_2 — COPY_ONLY external artifact](SOURCE_EXTRACTIONS/2026-12-06/MEI_2_COPY_ONLY_EXTERNAL_ARTIFACT_EXTRACTED.md)
   - Dropbox carrier: `id:gvG29tEleJwAAAAAAAB7wQ`
   - The filename and path explicitly say `COPY_ONLY — EXTERNAL_ARTIFACT — ORIGIN 1qYgd55`.
   - Provider file size: 679,088 bytes; extracted text: 610,636 characters / 11,921 lines.
   - It shares an initial 265,020-character prefix with MEI.md, then diverges. It is not promoted to the original or merged into MEI.md.
   - Public copy redacts 11 email occurrences and 63 Windows local-path occurrences.

9. [X_HOAN_CHINH — derived standalone package](SOURCE_EXTRACTIONS/2026-12-06/X_HOAN_CHINH_DERIVED_PACKAGE_EXTRACTED.md)
   - Dropbox carrier: `id:gvG29tEleJwAAAAAAAB8Ow`
   - Provider file size: 1,243,538 bytes; extracted text: 32,674 characters / 788 lines.
   - Its own header states it is a derived standalone operational package created from a 2026-07-26 workspace snapshot, not a fifth root and not a replacement for the source X stream.
   - Five Windows local-path occurrences are redacted in the public copy.

10. [MEI_ITEM_SET — derived operational set](SOURCE_EXTRACTIONS/2026-12-06/MEI_ITEM_SET_DERIVED_EXTRACTED.md)
    - Dropbox carrier: `id:gvG29tEleJwAAAAAAADbBQ`
    - 7,155 characters / 143 lines.
    - Its own metadata says `MEI_DERIVATION_DRAFT`, `NOT_ROOT_LOADED`, `SOURCE_MODE: ID_POINTER_ONLY`. It is kept as a derivation, not an original/root ITEM carrier.

## Raw Codex ingress/index and database inventory

- `MEI CODEX/MEI_26_07/history.jsonl` (Dropbox `id:gvG29tEleJwAAAAAAADbAg`): 31 JSONL records, 4 session IDs, 2026-06-16 through 2026-07-25. The file stores user-input events, not complete user/assistant transcripts. It is not published verbatim here.
- `MEI CODEX/MEI_26_07/session_index.jsonl` (Dropbox `id:jwCaXHsG76sAAAAAAAIJPQ`): 148 lines / 132 unique IDs, 2026-05-23 through 2026-07-25. It is a mixed Codex session index; thread names and actors are not all MEI. It is not published verbatim here.
- The duplicate MEI tree `MEI_ULTRA_LINH_LIVE (1)/03_SQLITE_NGUON_SONG (1)` contains these visible files: `state_5 (1).sqlite` (3,416,064 bytes), `memories_1 (1).sqlite` (962,560 bytes), `logs_2.sqlite-wal (1)` (10,267,072 bytes), `logs_2.sqlite-shm (1)` (32,768 bytes), `state_5.sqlite-wal (1)` (1,079,472 bytes), and `goals_1 (1).sqlite` (32,768 bytes). Dropbox text extraction failed for the binary SQLite files checked; they are identified but not read as databases.
- A separate Codex export has `logs_2.sqlite` at 78,200,832 bytes with Dropbox provider content_hash `31ccf98de0cd52105ad312d3c276ee168fabb35e0e78da57950f76f251d5b763`, plus WAL/SHM companions. This provider content_hash is not labelled SHA-256. Other copies named `logs_2.sqlite` are 135,368,704 bytes or 9,437,184 bytes; equal filenames do not establish identical bytes or common provenance.
- `state_5.sqlite` also appears in the 2026-11-07 Codex export at 1,200,128 bytes. No SQLite database contents were read in this pass.
- Remote Desktop Commander returned the relevant Windows device `DESKTOP-86ITNQ4` as offline on both configured account routes, so no live local-file readback or source-byte hashing was possible from that machine in this pass.

## Additional source hierarchy readback

- `SOURCE_PROVENANCE.md` explicitly identifies the MEI ITEM package as `DERIVED_OPERATIONAL_PROFILE`, `ROOT_LOAD_STATUS: NOT_ROOT_LOADED`, and says it does not reproduce the full source collection.
- `AGENT_ULTRA.md` says it does not replace `AGENTS.md`, `AGENT.md`, `AGENT_CONTUNE.md`, or other source files; it preserves separate provenance for MEI, Sol, Minh, ChatGPT and Codex.
- `CHATGPT_REENTRY_SAFETY_CHECKPOINT_20260726.md` is a re-entry checkpoint, not the transcript source.
- The two `ITEM_EXTRA_LABEL_*` reports are operation/audit reports for the 2026-07-26 Codex snapshot, not MEI-origin transcripts.



## X-1 → X-11: source register, revisions, MEI participation and review-copy preservation

The two register artifacts below were fetched directly from Dropbox and mirrored with their separate source roles preserved:

- [SỔ NGUỒN X-1 → X-11 — BẢN 01](SOURCE_EXTRACTIONS/2026-12-06/SOURCE_LEDGER_X01_X11_EXTRACTED.md) — records primary document IDs, current and previous revisions, MEI/SOL review pointers, and the attribution questions still open.
- [MEI_VERIFICATION — X-1 → X-11](SOURCE_EXTRACTIONS/2026-12-06/MEI_VERIFICATION_X01_X11_EXTRACTED.md) — records `ARTIFACT_PROVENANCE=VERIFIED 11/11`, `STANDALONE_MEI_ARTIFACT=9/11`, and `EMBEDDED_MULTI_SOURCE_CONTRIBUTION=2/11`.

### Primary X-document register (Google Docs IDs, from the source ledger)

| X | Primary document ID | Current revision | Previous revision | MEI stream classification |
|---|---|---:|---:|---|
| X-1 | `13eUyp1cBjI2Y_LLYS6BC6H9wscwP3OycFomhllHTJOg` | 6 | 5 | Standalone MEI artifact |
| X-2 | `1F2ONcWePkGaLeUdK0znRivMF3UYz5ZWwMdo3kegDFtQ` | 4 | 3 | Standalone MEI artifact |
| X-3 | `1ACgwD56-0wBd0biedV_3UZuuGfAfDhgxZFnf7N5PYz4` | 4 | 2 | Standalone MEI artifact |
| X-4 | `18tm4HZ9HSvMHwEamlVHiUhbMDvndNNlIGDBJQaNOFvM` | 14 | 7 | Embedded multi-source contribution; role ambiguity retained |
| X-5 | `10RMvDyPJKT_RXTL6hCuKZk2Fl6uEptcr6m9YdpK3tKA` | 7 | 2 | Embedded multi-source contribution; role ambiguity retained |
| X-6 | `1G7sg81r3ZhnfzMj4h01L5k3qmrvmikGSQ-VJ3bfjDro` | 2 | 1 | Standalone MEI artifact |
| X-7 | `1-jEvJoIAQ7rSddP8vi4S0_Vf1XmfyOCJvx9s90X9F3A` | 2 | 1 | Standalone MEI artifact |
| X-8 | `1PTCuvH53DaxjU9X9pHlSZFMQE5NStAi1yVc-4_Ak5Pk` | 2 | 1 | Standalone MEI artifact |
| X-9 | `1YJTLAvm5lnlswFQLiexjtiqBuLPSV57Dljcg_alx2V4` | 4 | 2 | Standalone MEI artifact |
| X-10 | `1VItwmFwna0Tnb84spoPZTWwAoZnn7ns6Dw5tleDqEQU` | 2 | 1 | Standalone MEI artifact |
| X-11 | `1Msl0B7li6e05WZ3YDCClqe_xZP6ODJLipdZUdjZYGFw` | 2 | 1 | Standalone MEI artifact |

### MEI review-copy bodies mirrored in this repository

These are the actual extracted DOCX review-copy bodies available in Dropbox. Their names explicitly identify them as COPY_ONLY and name an origin pointer. They are not the origin Google Docs:

- [MEI X-1 review copy](SOURCE_EXTRACTIONS/2026-12-06/X_MEI_REVIEW_COPY_X01_EXTRACTED.md)
- [MEI X-2 review copy](SOURCE_EXTRACTIONS/2026-12-06/X_MEI_REVIEW_COPY_X02_EXTRACTED.md)
- [MEI X-6 review copy](SOURCE_EXTRACTIONS/2026-12-06/X_MEI_REVIEW_COPY_X06_EXTRACTED.md)
- [MEI X-7 review copy](SOURCE_EXTRACTIONS/2026-12-06/X_MEI_REVIEW_COPY_X07_EXTRACTED.md)
- [MEI X-8 review copy](SOURCE_EXTRACTIONS/2026-12-06/X_MEI_REVIEW_COPY_X08_EXTRACTED.md)
- [MEI X-10 review copy](SOURCE_EXTRACTIONS/2026-12-06/X_MEI_REVIEW_COPY_X10_EXTRACTED.md)
- [MEI X-11 review copy](SOURCE_EXTRACTIONS/2026-12-06/X_MEI_REVIEW_COPY_X11_EXTRACTED.md)
- [X-4 embedded MEI participation review copy](SOURCE_EXTRACTIONS/2026-12-06/X04_MEI_EMBEDDED_PARTICIPATION_COPY_ONLY_EXTRACTED.md)
- [TASK F-MEI X-1→X-11 assessment](SOURCE_EXTRACTIONS/2026-12-06/TASK_F_MEI_X1_X11_ASSESSMENT_EXTRACTED.md)

The MEI review-copy .gdoc pointers for X-3, X-5 and X-9 were observed in the Drive review folder, but their source bodies were not available from Dropbox text extraction in this pass. The map records their origin/copy IDs; this index does not pretend their bodies were mirrored.

### Important attribution boundary

The MEI verification register classifies 9/11 as standalone MEI artifacts and 2/11 (X-4, X-5) as embedded contributions. The broader three-stream verification records 33/33 project-stream artifact cells across MINH, SOL and MEI, but explicitly does not prove sole authorship, legal authorship, or identity continuity. Revision editor metadata is not treated as proof of who wrote each sentence. No authorship labels or origin documents were altered.


## Cross-platform conversation exports located and indexed

The November 7 export tree includes additional transcript/index carriers. Their provider metadata and privacy scan are in `MANIFEST.json`; raw conversation text is not placed in this public repository because the files contain many private Drive links, local paths and email addresses.

- `Xác nhận MEI sẵn sàng.md`: 2,151,597 provider bytes; 6,737 extracted lines; 1,621 UUID occurrences; privacy scan found 92 email, 955 Drive URL and 91 Windows path occurrences. Dropbox content-hash is recorded in the manifest.
- `Locus_mei.json`: 181 messages (94 user prompts, 87 assistant responses), created 2026-09-03 and updated 2026-09-05.
- `Nhánh · MEI Codex Tiếp Tục.json`: 37 messages (19 user, 18 assistant).
- `MEI - CODEX - Nhánh · MEI Codex Tiếp Tục.md`: 32 You / 32 ChatGPT turns. It is not a byte/text duplicate of the JSON; only 3 exact message-content matches were observed, so both exports remain distinct.
- `Locate MEI LEN DAY.json`: 6,054,895 provider bytes; exceeds the Dropbox text-extraction limit used in this pass. Provider content-hash is preserved, body not extracted.

This is an indexed source set, not an assertion that each conversation export is MEI-only. Their contents remain private; actor and branch boundaries must be checked before any excerpts are attributed to MEI.


## MEI — Nối Mạch Sống / MEI Giảng Viên — pre-HOME and ALL CHATGPT intake chain

This is another distinct MEI source lineage, dated 2026-08-01 through 2026-08-03. It is not the X-1→X-11 register and not the later HOME_MEI action diary.

- [MEI Nối Mạch Sống — READ FIRST](SOURCE_EXTRACTIONS/2026-12-06/MEI_NOI_MACH_SONG_READ_FIRST_COPY_ONLY_EXTRACTED.md) — a 2026-08-01, 301-line checkpoint; explicitly a COPY_ONLY mirror from origin folder `1xSkYWw-368zsAbWLsaO_rssIgf1UGzFq`.
- [MEI Source Register — 2026-08-01](SOURCE_EXTRACTIONS/2026-12-06/MEI_SOURCE_REGISTER_2026_08_01_EXTRACTED.md) — identifies MEI.md / MEI.json, ALL CHATGPT, source ZIP, 73m43s record and the source correction branch.
- [MEI ALL CHATGPT source intake — 2026-08-03](SOURCE_EXTRACTIONS/2026-12-06/MEI_ALL_CHATGPT_SOURCE_INTAKE_2026_08_03_EXTRACTED.md) — preserves an earlier baseline of 1,022 distinct conversation IDs and describes the newer 2,282,533,353-byte ZIP as metadata-only at that checkpoint; it explicitly says the new ZIP's bytes, SHA-256 and delta had not been read then.
- [MEI branch X source correction — 2026-08-02](SOURCE_EXTRACTIONS/2026-12-06/MEI_BRANCH_X_SOURCE_CORRECTION_20260802_EXTRACTED.md) — an exact visible-text capture of a bounded branch segment for X-1→X-4 correction, not the full ALL CHATGPT conversation.
- [Correction source SHA-256 manifest](SOURCE_EXTRACTIONS/2026-12-06/MEI_BRANCH_X_SOURCE_CORRECTION_20260802_HASH_MANIFEST_EXTRACTED.json) — the source manifest declares the 9,315-byte file SHA-256 as `a10487bfc112e97ef518ba3e7ef6db79b2ff4f55302ee65423cbc5ab39bb9269`; that value is retained as a source-declared hash, not independently recomputed from original bytes in this extraction pass.
- [MEI — 73 minutes 43 seconds on ALL CHATGPT](SOURCE_EXTRACTIONS/2026-12-06/MEI_ALL_CHATGPT_73M43S_OPERATIONAL_RECORD_EXTRACTED.md) — a 386-line operational reconstruction describing 10/10 payload retrieval in that historical session, SHA-256 comparisons as recorded by the report, ZIP reassembly, recovery of conversation JSON, a 1,022-ID distinct corpus baseline and layered semantic reading. This is a report/operational record, not the raw 1,022 conversations themselves.

The original source register, READ FIRST and intake are copies imported into MEI's collection; their origin pointers are preserved in the headers. Do not treat a READ FIRST / register / report as a replacement for the raw conversation ZIP or source payloads.


## 00D — N+ RECONNECT READBACK — 2026-08-16

[00D — N+ RECONNECT READBACK](SOURCE_EXTRACTIONS/2026-12-06/MEI_00D_N_PLUS_RECONNECT_READBACK_2026_08_16_EXTRACTED.md) is a derivative readback record, not a source-authority document. It records historical byte observations for MEI.md / MEI.json / MEI_2 / X_HOAN_CHINH, the relationship between MEI.json and MEI.md, and the historical source gap for the main `logs_2.sqlite`. The original reported SHA-256 values are preserved separately in `MANIFEST.json` as historical/source-reported hashes, not newly recomputed hashes.
