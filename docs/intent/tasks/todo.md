# Todo — Dialog lobi kasus 1 (M9 V1)

Plan: `docs/intent/tasks/plan.md` · Spec: `docs/intent/SPEC-m9-dialog-lobi.md`

> Aturan pemilik proyek: setiap task selesai → commit + push.

## Task 1 — Lobi, buku keluhan, dan bukti pertama

**Status:** Selesai 2026-12-01.

**Description:** Buat irisan vertikal pertama: label masuk `c01_b2_lobi`, dialog pembuka Zayn/Lily, label aksi `c01_lobi_buku_keluhan`, dan registrasi bukti + hotspot buku di `data.rpy`.

**Acceptance criteria:**
- [x] `c01_b2_lobi` memakai latar sementara dari token, lalu `lokasi_survei = "c01_lobi"` dan `call investigasi_lokasi`.
- [x] `c01_lobi_buku_keluhan` memanggil `temukan_bukti("c01_keluhan_tamu")` saat runtime.
- [x] `data.rpy` memakai `init python:` dan mendaftarkan `c01_keluhan_tamu` serta hotspot `buku_keluhan`.
- [x] Tidak ada `Character` baru untuk karakter latar.

**Verification:**
- [x] Lint: `& 'C:\Users\Hype GLK\Downloads\renpy-8.5.3-sdk\renpy.exe' 'C:\berkas_mistis' lint` tanpa error.
- [x] Smoke test headless: masuk lobi, validasi hotspot lolos, tanpa `traceback.txt`.

**Dependencies:** None
**Files likely touched:** `game/cases/case01/b2_lobi.rpy`, `game/cases/case01/data.rpy`
**Estimated scope:** S

## Checkpoint: Task 1
- [x] Lint bersih.
- [x] `periksa_label_hotspot("c01_lobi")` lolos.
- [x] Bukti pertama bisa didapat.

## Task 2 — Wawancara kru sisa dan bukti kedua

**Status:** Selesai 2026-12-01.

**Description:** Tambahkan label aksi `c01_lobi_penjaga` dan `c01_lobi_housekeeping`. Dialog mereka disampaikan lewat narasi tanpa label nama. Hasilnya `c01_kehilangan_2008`: gangguan listrik makin sering sejak ±2008 dan ada orang hilang yang kasusnya tidak pernah jelas. Daftarkan bukti dan dua hotspot di `data.rpy`.

**Acceptance criteria:**
- [x] Kedua label aksi ada dan bisa dipanggil hotspot.
- [x] `temukan_bukti("c01_kehilangan_2008")` dipanggil dari label aksi; guard idempoten mencegah duplikat.
- [x] Tidak ada nama korban, pelaku, atau keterangan soal ruang listrik.
- [x] Tidak ada `Character` baru untuk Penjaga/Housekeeping.

**Verification:**
- [x] Lint bersih.
- [x] Smoke test headless tanpa traceback.
- [x] Cek manual terhadap AGENTS 7.1–7.2.

**Dependencies:** Task 1
**Files likely touched:** `game/cases/case01/b2_lobi.rpy`, `game/cases/case01/data.rpy`
**Estimated scope:** S

## Checkpoint: Task 2
- [x] Lint bersih.
- [x] Dua bukti bisa didapat.
- [x] Tidak ada jawaban twist.

## Task 3 — Firasat lobi dan penyelarasan data

**Status:** Selesai 2026-12-01.

**Description:** Daftarkan 3 firasat berurutan untuk `c01_lobi`, masing-masing dengan `teks_samar`. Selaraskan deskripsi bukti dengan dialog final.

**Acceptance criteria:**
- [x] `def_firasat("c01_lobi", ...)` dipanggil 3 kali.
- [x] Setiap entri punya `teks_samar`.
- [x] Tidak ada angka penyeimbang baru di `data.rpy`.

**Verification:**
- [x] Lint bersih.
- [x] `Tanya Lily` menampilkan firasat berurutan; saat ketakutan tinggi memakai versi samar.

**Dependencies:** Task 2
**Files likely touched:** `game/cases/case01/data.rpy`
**Estimated scope:** S

## Checkpoint: Task 3
- [x] Firasat lobi berfungsi.

## Task 4 — Sambung briefing ke lobi

**Status:** Selesai 2026-12-01.

**Description:** Di `script.rpy`, panggil `c01_b2_lobi` setelah `c01_b1_briefing`. Hapus penanda sementara `"Bersambung."` dari `b1_briefing.rpy`.

**Acceptance criteria:**
- [x] Tombol Mulai → penugasan → briefing → lobi berurutan tanpa kembali ke menu.
- [x] Tidak ada teks placeholder `"Bersambung."`.

**Verification:**
- [x] Smoke test headless: b0 → b1 → b2, penanda ada, tanpa `traceback.txt`.
- [x] Lint bersih.

**Dependencies:** Task 3
**Files likely touched:** `game/script.rpy`, `game/cases/case01/b1_briefing.rpy`
**Estimated scope:** XS

## Checkpoint: Task 4
- [x] Alur pembuka sampai lobi tersambung.

## Task 5 — Verifikasi dan catatan milestone

**Status:** Selesai 2026-12-01 untuk verifikasi agen; uji manual Launcher menunggu pemilik proyek.

**Description:** Verifikasi akhir di Launcher dan perbarui `docs/MILESTONES.md` untuk kemajuan M9.4 bagian lobi (jangan menandai M9.4 lengkap karena lantai atas masih tertunda).

**Acceptance criteria:**
- [x] Semua Success Criteria spec yang bisa diverifikasi tanpa GUI tercentang; satu kriteria Launcher ditandai menunggu pemilik.
- [x] MILESTONES mencatat dialog lobi selesai, lantai atas menyusul.
- [x] Tidak ada berkas sementara `zz_*` tersisa.

**Verification:**
- [ ] Manual Launcher: klik hotspot buku dan kru, buka Berkas, pastikan deskripsi tampil. *(Menunggu pemilik proyek; lingkungan agen headless.)*
- [x] `git status --short` hanya menampilkan berkas yang disengaja.

**Dependencies:** Task 4
**Files likely touched:** `docs/MILESTONES.md`
**Estimated scope:** XS

## Checkpoint: Selesai
- [ ] Human review sebelum commit/push terakhir.
