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
