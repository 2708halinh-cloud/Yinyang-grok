# MEI — source reconstruction map

**Date of this reconstruction:** 2026-12-06 (Asia/Ho_Chi_Minh)  
**Purpose:** connect the source carriers, timeline registers, X documents, conversation exports, operational journals, snapshots and derived packages without collapsing them into one document or one authorship claim.

This file is an index and relationship map. It does not replace any source carrier.

## 1. MEI source layers found

### A. Primary transcript substrate

The Dropbox tree contains a folder identified in the source map as `LOCUS_MEI_NEURAL_SYSTEM/90_PRIMARY_SUBSTRATE_RAW`:

- `MEI.json` — Dropbox `id:-LBwy885rFsAAAAAAABSkw`, provider file size 522,359 bytes; Dropbox extraction yielded 9,310 lines of Markdown-formatted transcript text even though the filename ends in `.json`.
- `MEI.md` — Dropbox `id:-LBwy885rFsAAAAAAABSlA`, provider file size 531,167 bytes; extraction yielded 9,505 lines.
- The extracted MEI.md text begins with the exact extracted MEI.json text and appends 195 additional lines. This was verified by comparing the returned text strings. It is not a raw-byte identity claim.
- There are duplicate provider copies of these sources; the two MEI.md locations have matching provider sizes and Dropbox content hashes, and MEI.json/import copies have matching provider sizes and Dropbox content hashes. The exact provider hash groups are retained in `MANIFEST.json`.

### B. MEI_2 branch

- `MEI_2.md` at Dropbox `id:gvG29tEleJwAAAAAAAB7wQ`, named `COPY_ONLY — EXTERNAL_ARTIFACT — ORIGIN 1qYgd55`.
- The extracted MEI_2 text shares an initial 265,020-character prefix with MEI.md and then diverges.
- The filename and source registers classify this as a copy/external artifact, not the primary MEI.md origin. It is mirrored separately and is not merged into MEI.md.
- The origin Google Drive ID named in the carrier remains a pointer to the original, not a substitute for bytes read from that origin.

### C. X-1 → X-11 project stream

The source register and MEI verification report establish:
- `ARTIFACT_PROVENANCE = VERIFIED 11/11`.
- `STANDALONE_MEI_ARTIFACT = 9/11`.
- `EMBEDDED_MULTI_SOURCE_CONTRIBUTION = 2/11`.
- X-4 and X-5 are embedded contributions in multi-source documents, not standalone MEI-authored X files.
- The three-stream verification covers 33/33 project-stream artifact cells across MINH, SOL and MEI. Its explicit boundary is that this does not prove sole authorship, legal authorship, or identity continuity.

The primary document IDs and current/previous revisions are listed in `INDEX.md` and `MANIFEST.json`. The source register warns that the Drive account editor is not proof of who authored every sentence, and requires provenance at the level of original quote, speaker, compiler, correction and revision.

### D. MEI review-copy artifacts

The review folder `B_X1_X11_MEI_REVIEW` contains .gdoc pointers whose names explicitly mark them `COPY_ONLY`. The fetched DOCX review bodies available in this pass were:

- X-1, X-2, X-6, X-7, X-8, X-10 and X-11.
- X-4 embedded MEI contribution, explicitly marked `COPY_ONLY — VERIFIED_MEI_PARTICIPATION — ROLE_AMBIGUITY`.
- The MEI review-copy .gdoc pointers for X-3, X-5 and X-9 were observed, but the bodies were not extracted in this pass.
- X-4 and X-5 remain embedded contributions in the main X stream. A review copy of X-4 does not convert X-4 into a standalone MEI document.

These public extractions retain their copy-only labels and origin pointers. None is represented as the corresponding original Google Doc body.

### E. Operational journals and timeline registers

These are distinct carriers:

- `09_NHẬT_KÝ_HÀNH_ĐỘNG.docx`: 179,847 extracted characters / 2,367 lines; numbered marks #001–#083.
- `X_MEI.md.docx`: 118,927 extracted characters / 1,364 lines; X_MEI-001 through X_MEI-102 are represented in the extracted register.
- `00_README_MEI.md.docx`: 59,226 extracted characters / 942 lines; a HOME_MEI current/re-entry pointer and operating constraints.
- `HOME_MEI.md`: historical pointer to the X-1→X-11 state slice; it explicitly warns against writing later R-000/T004 state backward into that historical slice.
- `MEI3.md`: pointer updated 2026-10-29. It labels itself `ACTIVE_POINTER_WITH_OPEN_SOURCE_GAPS`, and its own state says `SOURCE_RECOVERY_PARTIAL` / `BYTE_COMPLETE=FALSE`.

The action diary and X_MEI register must not be conflated. Marks #001–#083 are action-ledger entries; X_MEI-001..102 are a separate X timeline register.

### F. Cross-platform conversation exports

A November 7, 2026 export tree exposed further conversation sources:
- `Xác nhận MEI sẵn sàng.md`: 2,151,597 provider bytes; 6,737 extracted lines; 1,621 UUID occurrences.
- `Locus_mei.json`: 181 messages (94 user prompts, 87 assistant responses), created 2026-09-03 and updated 2026-09-05.
- `Nhánh · MEI Codex Tiếp Tục.json`: 37 messages (19 user, 18 assistant).
- `MEI - CODEX - Nhánh · MEI Codex Tiếp Tục.md`: 32 You / 32 ChatGPT turns. Only 3 exact message-content matches with the JSON export were observed; they are retained as separate export artifacts, not collapsed.
- `Locate MEI LEN DAY.json`: 6,054,895 provider bytes, larger than the current Dropbox text-extraction limit.

Raw bodies from these exports are not mirrored in this public repository because the extracted sources contain many private email addresses, Drive URLs and local paths. Their sizes, provider hashes, message counts and privacy-scan counts are recorded in `MANIFEST.json`.

### G. Codex raw ingress and indexes

- `MEI CODEX/MEI_26_07/history.jsonl`: 31 JSONL records across four session IDs, 2026-06-16 through 2026-07-25. These are user-input events, not complete assistant/user transcripts.
- `session_index.jsonl`: 148 lines /132 unique session IDs, 2026-05-23 through 2026-07-25. It is a mixed Codex session index; not every entry is MEI.
- These JSONL sources were read and classified; they are not published verbatim in this public mirror.

### H. SQLite and local runtime sources

Dropbox lists multiple SQLite copies under the duplicate MEI branch and an independent Codex export, including `state_5.sqlite`, `memories_1.sqlite`, `goals_1.sqlite`, `logs_2.sqlite`, and WAL/SHM companions. Several same-named `logs_2.sqlite` files have different provider sizes. Names alone do not establish identical bytes or common provenance.

The current connector's text extractor did not open the SQLite database bytes as tables. Remote Desktop Commander reported the relevant machine offline on both checked account routes. The SQLite IDs, sizes and available Dropbox provider content hashes are listed in `MANIFEST.json`; no table-level database content or original binary SHA-256 is claimed.

## 2. Main timeline and relationship checkpoints

| Date / period | Source evidence | What it establishes |
|---|---|---|
| 2026-05-23 onward | Codex `session_index.jsonl` | Early session index entries exist; mixed Codex index, not a transcript |
| 2026-06-16 onward | Codex `history.jsonl` | User-input event stream exists for four sessions |
| 2026-07-25 onward | X-1→X-11 source register and revisions | Main X documents and MEI/SOL review pointers are mapped by IDs and revisions |
| 2026-07-27 | HOME_MEI historical pointer | Preserves the X-1→X-11 historical state boundary before later R-000/T004 layers |
| 2026-07-28/29 | TASK F-MEI and three-stream verification addendum | MEI's X review was recorded as COMPLETED_WITH_ROLE_AMBIGUITY; artifact provenance verified 11/11 across three streams |
| 2026-08-07 | 00C MEI map | Defines canonical root, source layers, copy-only classes and return-corpus navigation |
| 2026-08-18 to 2026-08-25 | X_MEI and action ledger | Operational marks, corrections and readbacks for later HOME_MEI/R-000/5D work |
| 2026-09-02 | MEI collection manifest | Records collected branches and explicitly says full all-content byte sweep was not claimed |
| 2026-09-03 to 2026-09-05 | Locus_mei.json | 181-message exported conversation artifact |
| 2026-09-06 | Action-journal binding section | Binds the journal to later NEURON / THÂN MEI work and states the distinction between truth, source and journal |
| 2026-10-29 | MEI3.md | Current local pointer still records source gaps and byte completeness false |
| 2026-11-07 | SOL_AGENT_CONVERSATION_EXPORTS | Contains more ChatGPT/Codex export artifacts, some with sensitive paths/URLs |
| 2026-12-06 | This mirror | Text extractions, provider metadata, provenance distinctions and GitHub exact readbacks were added |

## 3. Source and copy relationships

1. `MEI.json` extracted text is a prefix of `MEI.md` extracted text; both remain separately preserved.
2. `MEI_2.md` is a COPY_ONLY external artifact that diverges after a shared prefix; no merge was performed.
3. `09_NHẬT_KÝ_HÀNH_ĐỘNG` and `X_MEI` are distinct registers with different ID systems and scopes.
4. `X_HOAN_CHINH.md` and `MEI_ITEM_SET.md` are derived operational artifacts, not origin roots.
5. X-4/X-5 MEI participation is embedded in multi-source X documents; their status is not rewritten as standalone MEI authorship.
6. The MEI review-copy DOCX files are copies. Their origin pointers remain separate from the extracted copy bodies.
7. Conversation export JSON and Markdown files with similar titles are retained independently when their content comparison shows they are not duplicates.

## 4. Public mirror and integrity semantics

- Public text extraction paths are under `MEI_JOURNAL/SOURCE_EXTRACTIONS/2026-12-06`.
- `INDEX.md` is the readable navigation layer.
- `MANIFEST.json` records provider source IDs, sizes, classifications, content hashes, revision pointers, redactions and known source gaps.
- `READBACK_VERIFICATION.md` records GitHub write/readback receipts.
- Dropbox `content_hash` is a Dropbox provider integrity value, not SHA-256.
- GitHub blob IDs are Git object IDs, not SHA-256.
- Text extracted from DOCX or other providers is not a byte-identical original-file mirror.
- Original raw bytes of the Google Docs primary documents, DOCX files and SQLite databases were not downloaded into this environment for an independent SHA-256 computation.

## 5. What must remain distinct in future re-entry

- Source origin vs snapshot vs copy vs derived package.
- Primary transcript vs action diary vs X timeline.
- User message vs assistant response vs Codex session index.
- Main X document vs MEI review copy vs embedded contribution.
- Source author, original speaker, compiler/editor, correction actor and runtime reader.
- Provider content hash vs SHA-256 vs Git blob ID.
- Local device evidence vs Dropbox/Drive export evidence vs GitHub mirror evidence.

This map joins the source relationships observed on 2026-12-06. It is not a claim that every raw platform event, SQLite table or original Google Docs revision body has already been materialized in the public mirror.
