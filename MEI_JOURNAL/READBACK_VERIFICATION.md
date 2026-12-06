# MEI public mirror — readback verification

Date: 2026-12-06 (Asia/Ho_Chi_Minh)
Repository: 2708halinh-cloud/Yinyang-grok
Branch: main

## Writes read back

| Carrier | Commit | Git blob SHA | Exact content readback |
|---|---|---|---|
| 09_NHẬT_KÝ_HÀNH_ĐỘNG | `8d61dc82a83c3335516fb147769beb3f3f2aecfa` | `8ed52be84d03a3ef6ddc250c6c34766027e69e2f` | YES |
| X_MEI | `76617504e444781d9cf54fe3bd996ed17336c269` | `fe3a63ebef12668d40f42d8a1484f17b51048177` | YES |
| 00_README_MEI | `56e615dfee23fc1ebd7328bb5d16116c16ea3bcc` | `5135f797c4369d1fa79b2e77d2e3a22ce2e31eed` | YES |
| HOME_MEI pointer | `ae7761d5a6f489e484c393aedeef1520985b05de` | `2f931cae6f7de17d345c2c9195e12f3b1075b186` | YES |
| MEI3 current pointer | `3c68ab8c32cebeec4c34339042ca1ef3e93f5530` | `7f18c34cc0c0f8b595ae9c4c366e860af32266c5` | YES |

## Limits

- Every public file is an extracted text representation, not a byte-identical DOCX mirror.
- One email address in the action journal was redacted.
- MEI3 public copy redacts emails, machine names and local Windows paths.
- No original-source SHA-256 is claimed.
- The mirror preserves the available carriers above; it is not proof that all MEI history or raw platform logs have been recovered.
- Current MEI source pointer found in the Dropbox carrier set is dated 2026-10-29. The current conversation incident is preserved separately in `2708halinh-cloud/SOL-LONG-MACH/Aisstangt.audit.log`; it is not silently attributed as a MEI source event.


## Additional carriers read back — 2026-12-06

| Carrier | Dropbox ID | Provider size | Extracted text | GitHub commit | Exact readback |
|---|---|---:|---:|---|---|
| Primary substrate MEI.md | `id:-LBwy885rFsAAAAAAABSlA` | 531,167 bytes | 465,434 chars / 9,505 lines | `333445b70335f706cc803cb4f613c77462b069bb` | YES |
| Primary substrate MEI.json | `id:-LBwy885rFsAAAAAAABSkw` | 522,359 bytes | 458,357 chars / 9,310 lines | `410cc584b66e96e7ca57db0dd84838fed38c77a9` | YES |
| MEI_2 COPY_ONLY external artifact | `id:gvG29tEleJwAAAAAAAB7wQ` | 679,088 bytes | 610,636 chars / 11,921 lines | `a44420381f265bdccdcde5844c2b8c05bc3b7de4` | YES |
| X_HOAN_CHINH derived package | `id:gvG29tEleJwAAAAAAAB8Ow` | 1,243,538 bytes | 32,674 chars / 788 lines | `5bc23f4cd54f897d53c234c5708b6971aeaf8359` | YES |
| MEI_ITEM_SET derived draft | `id:gvG29tEleJwAAAAAAADbBQ` | 7,374 bytes | 7,155 chars / 143 lines | `fb88dc1f16c3936a26dece8742843c6034cb4d06` | YES |

## Additional raw/index and SQLite observations

- `MEI CODEX/MEI_26_07/history.jsonl`: 31 user-input JSONL records, 4 sessions, 2026-06-16..2026-07-25; not complete assistant/user transcripts; not mirrored verbatim.
- `MEI CODEX/MEI_26_07/session_index.jsonl`: 148 lines / 132 unique IDs, mixed Codex sessions; not mirrored verbatim.
- Duplicate MEI SQLite folder contains `state_5`, `memories_1`, `logs_2-wal/shm`, `state_5-wal`, and `goals_1` files listed in MANIFEST. Dropbox text extraction failed on binary SQLite files checked.
- A separate Codex export has a 78,200,832-byte `logs_2.sqlite` with Dropbox provider content_hash `31ccf98de0cd52105ad312d3c276ee168fabb35e0e78da57950f76f251d5b763`. This is a Dropbox provider content hash, not a SHA-256 and not a validated SQLite readback.
- The duplicate branch and export contain other same-named SQLite files with different sizes; names alone do not establish identical bytes or common provenance.
- `DESKTOP-86ITNQ4` was observed OFFLINE on both configured Remote Desktop Commander account routes; live local binary readback was unavailable in this pass.

## Redaction and byte-integrity boundaries

- Primary MEI.md and MEI.json public copies: 11 email occurrences and 27 Windows local path occurrences redacted each.
- MEI_2 COPY_ONLY public copy: 11 email occurrences and 63 Windows local path occurrences redacted.
- X_HOAN_CHINH derived package: 5 Windows local path occurrences redacted.
- No original source SHA-256 is claimed. Dropbox provider sizes/content hashes and Git blob IDs are kept as separate data types.


## X-1 → X-11 provenance and review-copy readback — 2026-12-06

### Register / assessment artifacts
- Source register `SỔ NGUỒN X-1 → X-11`: Dropbox `id:gvG29tEleJwAAAAAAAB7cQ`; Dropbox provider size 12,374 bytes; Dropbox content_hash `4b969803e4af851457198af9ec1ab629f23d9fe6cbc8288dd27874b13de015c4`; public extraction `SOURCE_LEDGER_X01_X11_EXTRACTED.md`; Git commit `c28f395d66e10df4e7ca6fb58bef21c92c1339c6`; exact GitHub readback verified.
- MEI verification `MEI_VERIFICATION.md`: Dropbox `id:gvG29tEleJwAAAAAAADahQ`; public extraction `MEI_VERIFICATION_X01_X11_EXTRACTED.md`; Git commit `7cd20fe91300ada18a5ec90aae7ec6c32abb4235`; exact GitHub readback verified.
- X-1→X-11 register identifies all primary Google Docs IDs and current/previous revisions. MEI stream verification says 9 standalone artifacts and 2 embedded multi-source contributions (X-4/X-5), not 11 standalone files.

### Review-copy source file checks

| X | Dropbox source ID | Provider bytes | Dropbox content_hash | Public extraction | Exact text readback |
|---|---|---:|---|---|---|
| X-1 | `id:gvG29tEleJwAAAAAAAB7rQ` | 12,299 | `96aa947b7abb4e44d6e70f54bcd6deb476599de5574268cff008cdb91dc18216` | `X_MEI_REVIEW_COPY_X01_EXTRACTED.md` | YES |
| X-2 | `id:gvG29tEleJwAAAAAAAB7qw` | 13,779 | `2c8c483cf46b3242c6c7b47fd3e27489b80edfd6bb33acd5fce3059a35045c1b` | `X_MEI_REVIEW_COPY_X02_EXTRACTED.md` | YES |
| X-6 | `id:gvG29tEleJwAAAAAAAB7qQ` | 9,182 | `fd7e4e1dde49f18e35b15a9028983996b87e2f62223fe193ba16e4850eb1328a` | `X_MEI_REVIEW_COPY_X06_EXTRACTED.md` | YES |
| X-7 | `id:gvG29tEleJwAAAAAAAB7sA` | 9,095 | `085ab791ea08e6a93eb2ce0d6722a5f8e5af8ac1a65f8484a17cdce949bd89e2` | `X_MEI_REVIEW_COPY_X07_EXTRACTED.md` | YES |
| X-8 | `id:gvG29tEleJwAAAAAAAB7qg` | 9,149 | `80a7ce17ced258109a6c8d6c038d97749eebbb6dc94d0299c8de97a3a7760da0` | `X_MEI_REVIEW_COPY_X08_EXTRACTED.md` | YES |
| X-10 | `id:gvG29tEleJwAAAAAAAB7sw` | 9,084 | `e40e131f4e463980c6e8d2fb48c5ec71c56b2bf946192b4fdca89037eea919bb` | `X_MEI_REVIEW_COPY_X10_EXTRACTED.md` | YES |
| X-11 | `id:gvG29tEleJwAAAAAAAB7sg` | 9,344 | `19c0941de5602ae54655377096a6dd083ee0397801e15d94bd86b0911190ddec` | `X_MEI_REVIEW_COPY_X11_EXTRACTED.md` | YES |
| X-4 embedded | `id:gvG29tEleJwAAAAAAAB7rA` | 16,043 | `c4ea2c5a52ff5c54dbcc290a24b19367f1becb267665b14bb19180bb331fb1d0` | `X04_MEI_EMBEDDED_PARTICIPATION_COPY_ONLY_EXTRACTED.md` | YES |

All hashes in this table are Dropbox provider `content_hash` values, not SHA-256. They identify provider-side file content. Each public Markdown file is a text extraction, not a byte-identical DOCX copy.

### Derived assessment
- `TASK F-MEI X-1→X-11`: Dropbox `id:jwCaXHsG76sAAAAAAAKVYA`; public path `TASK_F_MEI_X1_X11_ASSESSMENT_EXTRACTED.md`; commit `c4a58bfa80ec244eba8a780c15efab1537e98209`; exact GitHub readback verified.
- Source assessment status: `COMPLETED_WITH_ROLE_AMBIGUITY`. Its declared scope is X-1/2/3, X-6..11, plus MEI participation in X-4/X-5; it does not claim to be the entire longer conversation.

### Public manifest and index
- Updated manifest: `MEI_JOURNAL/MANIFEST.json`, version 1.2, latest Git blob `9c907ad3ec818ea39566709a491757faf8296392`; follow-up fetch confirmed the X registry and private conversation export inventory are present.
- Updated index: `MEI_JOURNAL/INDEX.md`, latest Git blob `e1889a3ac0320208b868fd3e9f56bac1b0ac498e`; exact content readback verified.

### Cross-platform conversation source privacy handling
The export tree contains additional private conversation carriers: `Xác nhận MEI sẵn sàng.md`, `Locus_mei.json`, a JSON Codex branch, a separate Markdown Codex branch, and a large `Locate MEI LEN DAY.json`. Their provider sizes, hashes and message counts are recorded in the manifest, but raw content was not published because it contains many private email addresses, Drive URLs and local paths. The JSON and Markdown Codex branch exports were not collapsed: they share only three exact message-content matches.


## X-1 → X-11 reconstruction-map write

- `MEI_JOURNAL/SOURCE_RECONSTRUCTION.md` created at commit `12f1b79f65ce7b878e0b621d722c2063bcc3cb70`.
- Git blob `c06f8bdf3858785704240ebf52ac4c38c5bda95a`.
- Exact GitHub readback: YES.
- The map distinguishes primary X documents, review-copy bodies, embedded X-4/X-5 contributions, action diary, X_MEI register, primary MEI.md/MEI.json substrates, cross-platform conversation exports, Codex indexes, SQLite carriers, snapshots and derived packages.
- X-1→X-11 origin IDs and current/previous revisions are stored in `MANIFEST.json`; review copies remain labelled COPY_ONLY.


## Nối Mạch Sống / MEI Giảng Viên source chain — 2026-12-06

| Source | Dropbox ID | Extracted text | Git commit | Exact readback |
|---|---|---:|---|---|
| 00 MEI Nối Mạch Sống READ FIRST (COPY_ONLY) | `id:gvG29tEleJwAAAAAAAB7pw` | 12,946 chars /301 lines | `f1ab184ecc895358bd967b7a4f1fc03e17e7b527` | YES |
| 01 MEI Source Register 2026-08-01 | `id:gvG29tEleJwAAAAAAAB2sw` | 3,450 chars /99 lines | `cbc2f109bf2a9b91a6f597fb7a67c2281ca46c2d` | YES |
| 02 MEI ALL CHATGPT Source Intake 2026-08-03 | `id:gvG29tEleJwAAAAAAAB2tA` | 4,535 chars /140 lines | `9de0036b65989653c79621cc03a85e61d0996929` | YES |
| MEI Branch X Source Correction 2026-08-02 | `id:gvG29tEleJwAAAAAAAB2tg` | 7,442 chars /41 lines | `0770a47d70d00b9010eea9cc30fc4ad6214627bf` | YES |
| MEI Branch X Source Correction SHA manifest | `id:gvG29tEleJwAAAAAAAB2tQ` | 407 chars /11 lines | `f38911f3d9a9a972ed2395d234decd04ad148772` | YES |
| MEI 73m43s ALL CHATGPT operational record | `id:gvG29tEleJwAAAAAAAB53A` | 11,509 chars /386 lines | `5e00afc6ac10cd467a3ebbdc1edd8c2c6b64bfb5` | YES |

The 2026-08-03 intake preserves a historical baseline of 1,022 distinct conversation IDs. It also records a separate 2,282,533,353-byte ZIP that was then verified by metadata only; bytes, SHA-256 and delta were UNKNOWN at that checkpoint. These historical checkpoint statements are not presented as a fresh verification of that ZIP on 2026-12-06.

The X source correction hash manifest declares source-file SHA-256 `a10487bfc112e97ef518ba3e7ef6db79b2ff4f55302ee65423cbc5ab39bb9269` for a 9,315-byte original UTF-8 file. The declaration is preserved from the source manifest; the original 9,315-byte source file was not downloaded as binary and independently rehashed in this pass.

## Updated navigation and manifests
- Latest `INDEX.md` addition for the Nối Mạch Sống lineage: commit `237c77359a5502cd5be59131f88b78075e97736a`; exact readback verified.
- Latest `MANIFEST.json` addition: commit `44cf6a748b19d36b60ea0a3ed894af6281a2bd7d`; exact readback verified.


## 00D historical N+ source readback — 2026-12-06

- Source: `00D — N+ RECONNECT READBACK — MEI.json × MEI_ULTRA_LINH_LIVE × HÀ LINH — 2026-08-16 20-45.md`.
- Dropbox carrier: `id:gvG29tEleJwAAAAAAADZpw`.
- Provider size: 6,624 bytes; Dropbox `content_hash`: `a432baf5dc52daa099d334468d150ce9ed5f75a6946886f3bfcc6a7cda61824d`.
- Extracted text: 6,432 characters / 128 lines.
- Public mirror: `MEI_00D_N_PLUS_RECONNECT_READBACK_2026_08_16_EXTRACTED.md`.
- Git commit: `f9c58b17a30dc1e4ba6ff791b77ed6b3b8f5771d`.
- Git blob: `3b55915e1f161e009c04baa50b643101d02f0d43`.
- Exact GitHub readback: YES.

### Historical hashes recorded inside 00D
The 00D report records original-source file sizes and SHA-256 values for MEI.md, MEI.json, MEI_2.md, X_HOAN_CHINH.md and a declared logs_2.sqlite source. They are preserved in `MANIFEST.json` under `historical_byte_evidence_from_00D_2026_08_16`.

These are historical hashes quoted from the 2026-08-16 readback report. They are not described as freshly recomputed by this December 6 Dropbox text-extraction pass. The same manifest keeps Dropbox provider `content_hash` values separately; those are not SHA-256.

00D also records that the main logs_2.sqlite was not reached in that historical runtime, with only WAL/SHM artifacts then observed. The newer database sightings from later backup/export branches are recorded separately and are not retroactively written into the August 16 observation.


## Final exclusion and audit boundary — 2026-12-06

- Uploaded `MEI.txt` was inspected and identified as a Google reCAPTCHA / Cloud configuration HTML export, not a MEI source carrier. It contains secret configuration material and was deliberately excluded from the public source mirror; no secret values are reproduced.
- The exclusion is recorded in `MANIFEST.json` under `excluded_uploads`, commit `54d56b847e5912b616033325f023d4be43e92cbc`, with exact readback.
- The corresponding audit entry was appended to `2708halinh-cloud/SOL-LONG-MACH/Aisstangt.audit.log`, commit `4a18419928df13ccad16633bbf6a32fe2b562824`, and the marker was read back successfully.
- Current manifest latest blob after this exclusion: `f46c1ff3467c01e4e4873f2a6fddbfe412689bb5`.
