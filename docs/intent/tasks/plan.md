# Implementation Plan: Dialog lobi kasus 1 (M9 V1)

Source spec: `docs/intent/SPEC-m9-dialog-lobi.md`
Source intent: `docs/intent/m9-dialog-lobi.md`

> Catatan: spec berstatus proposed, tetapi pemilik proyek meminta pengerjaan berurutan 1-2-3, lalu meminta langsung mulai Task 1. Plan ini disusun dari spec tersebut tanpa menunggu giliran persetujuan terpisah.

## Overview

Menghasilkan babak lobi yang bisa dimainkan: dialog Zayn dan Lily, wawancara kru sisa lewat narasi, dan dua bukti PRD §7.5. Tiap task adalah irisan vertikal yang meninggalkan game dalam keadaan bisa dimainkan, lalu langsung di-commit dan di-push sebagai checkpoint.

## Architecture Decisions

- **Dialog dulu, data kemudian.** ID bukti dan label aksi ditetapkan saat menulis dialog; `data.rpy` merekam keputusan itu.
- **Kru sisa tanpa label nama.** Dialog mereka disampaikan lewat narasi, sesuai keputusan pemilik proyek. Tidak ada `Character` baru untuk karakter latar.
- **Tanpa mekanik baru.** Semua pencatatan lewat `temukan_bukti()`, `def_bukti`, `def_hotspot`, `def_firasat`, dan `def_analisis` yang sudah ada. Tidak ada fungsi/layar baru di `cases/`.
- **`data.rpy` memakai `init python:` (prioritas 0).** Registry dan `def_*` ada di `init -40`, jadi urutan init aman (`docs/ARCHITECT.md` §4).
- **Label aksi diverifikasi dini.** `periksa_label_hotspot("c01_lobi")` gagal keras di developer mode bila label belum ada; karenanya label dialog dibuat sebelum hotspot didaftarkan.
- **Lantai atas ditunda.** M9.4 resmi mencakup lobi + lantai atas; V1 ini hanya lobi supaya irisan tetap kecil dan teruji.

## Dependency Graph

```
Task 1 (lobi + buku keluhan + data bukti pertama)
        │
        ▼
Task 2 (wawancara kru + data bukti kedua)
        │
        ▼
Task 3 (firasat lobi + penyelarasan deskripsi)
        │
        ▼
Task 4 (sambung alur dari briefing)
        │
        ▼
Task 5 (verifikasi + catatan milestone)
```

Task 1 dan 2 menyentuh `b2_lobi.rpy` dan `data.rpy`; keduanya harus berurutan. Task 3 menambah firasat tanpa mengubah label. Task 4 bergantung pada label dan data yang valid.

## Task List

### Phase 1: Irisan pertama — buku keluhan

- [x] **Task 1 — Lobi, buku keluhan, dan bukti pertama**
  - `b2_lobi.rpy`: `c01_b2_lobi`, dialog pembuka, `c01_lobi_buku_keluhan`.
  - `data.rpy`: `def_bukti("c01_keluhan_tamu", ...)` + `def_hotspot` buku.
  - Commit + push.

### Checkpoint: Task 1
- [x] Lint bersih.
- [x] `periksa_label_hotspot("c01_lobi")` lolos.
- [x] Bukti pertama bisa didapat dari label aksi.

### Phase 2: Irisan kedua — wawancara kru

- [x] **Task 2 — Wawancara kru sisa dan bukti kedua**
  - `b2_lobi.rpy`: `c01_lobi_penjaga`, `c01_lobi_housekeeping` dengan narasi tanpa label nama.
  - `data.rpy`: `def_bukti("c01_kehilangan_2008", ...)` + dua `def_hotspot`.
  - Commit + push.

### Checkpoint: Task 2
- [x] Lint bersih; dua bukti bisa didapat.
- [x] Tidak ada nama korban/pelaku atau jawaban twist.

### Phase 3: Firasat

- [x] **Task 3 — Firasat lobi dan penyelarasan data**
  - `data.rpy`: 3 entri `def_firasat("c01_lobi", ...)` dengan `teks_samar`; deskripsi bukti diselaraskan dengan dialog final.
  - Commit + push.

### Checkpoint: Task 3
- [x] `Tanya Lily` menampilkan firasat berurutan dan versi samar saat ketakutan tinggi.

### Phase 4: Penyambungan dan verifikasi

- [x] **Task 4 — Sambung briefing ke lobi**
  - `script.rpy`: `call c01_b2_lobi` setelah briefing.
  - `b1_briefing.rpy`: hapus penanda `"Bersambung."`.
  - Commit + push.

- [x] **Task 5 — Verifikasi dan catatan milestone**
  - Lint, smoke test headless, manual Launcher (manual menunggu pemilik).
  - `docs/MILESTONES.md`: catat kemajuan M9.4 bagian lobi; lantai atas menyusul.
  - Commit + push.

### Checkpoint: Selesai
- [x] Semua Success Criteria spec yang bisa diverifikasi otomatis terpenuhi; uji Launcher menunggu pemilik.
- [ ] Human review sebelum commit/push terakhir.

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Hotspot merujuk label yang belum ada → `periksa_label_hotspot` gagal | High | Label aksi dibuat di task yang sama dengan `def_hotspot`; smoke test memanggil validasi saat masuk lobi |
| Urutan init salah → `def_bukti` belum terdefinisi | Medium | `data.rpy` memakai `init python:` (0), bukan `init -40`; core sudah `init -40` |
| Dialog membocorkan twist (pelaku/korban/cara jasad) | High | Tinjau tiap baris terhadap AGENTS 7.1–7.2; Suhendra tidak tahu basement, kru hanya memberi gangguan + kehilangan samar |
| Area hotspot terlalu kecil untuk sentuhan | Medium | Pakai koordinat contoh ARCHITECT §7.3 yang sudah melebihi `TOKEN_COMPONENT_HOTSPOT_MIN_SIZE` |
| Commit/push tiap task mengganggu bila remote berubah | Low | Instruksi pemilik proyek: commit + push per task, reset bila conflict |

## Open Questions

- Tidak ada. Keputusan kru tanpa label nama sudah final.
