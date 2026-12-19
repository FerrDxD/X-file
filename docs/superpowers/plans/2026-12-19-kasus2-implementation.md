# Kasus 2 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implementasi folder `game/cases/case02/` berisi data, script, dan label untuk kasus "Kuyang di Kampung Banten" — 5 lokasi, 5 bukti, 2 simpul analisis, 4 ending + jalur menyerah, menggunakan mesin inti yang sudah ada (hotspot loop, branch choice, kronologi, analisis bukti, meteran, firasat, koordinator). **Tambahan:** Flow otomatis menu utama (kasus berikutnya) + Galeri Ending.

**Architecture:** Data-driven seperti Kasus 1. `data.rpy` mendefinisikan semua konstanta (BUKTI, HOTSPOT, FIRASAT, ANALISIS, LOKASI, KRONOLOGI). Script per babak (`b0`–`b9`) memanggil API inti: `call investigasi_lokasi`, `menu:` branch choice, `call screen kronologi`, `call screen analisis`, `selesaikan_kasus`, `catat_kasus_menyerah`. Tidak ada mekanik/layar baru — hanya konten. Flow controller di `script.rpy` + helper di `core/endings.rpy`. Galeri & pilih kasus sebagai screen UI baru.

**Tech Stack:** Ren'Py 8.5.3 (locked), Python 3 (bundled), `game/core/` API frozen per `ARCHITECT.md` §7.10.

**Spec:** `docs/superpowers/specs/2026-12-19-kasus2-design.md`

---

## Global Constraints

- **Ren'Py 8.5.3** — versi dikunci (A9, `ARCHITECT.md` §13 butir 1)
- **State yang berubah wajib `default`** (save/rollback)
- **Konstanta definisi (`BUKTI`, `HOTSPOT`, `FIRASAT`, `ANALISIS`, `ENDINGS`) tidak diubah runtime** (A5)
- **ID yang sudah dirilis tidak diganti nama** (kompatibilitas save)
- **Penamaan:** label `c02_b2_kandang`, bukti `c02_jejak_rapi`, flag `c02_kandang_selesai`, aset `bg_c02_kandang.webp`
- **Semua angka penyeimbang di `game/core/tuning.rpy`** — tidak hardcode di script kasus
- **Dilarang `threading` / `renpy.invoke_in_thread()`** (build web)
- **Teks pemain: bahasa Indonesia** untuk Zayn, Lily, Koordinator, narasi, dan firasat Lily; para warlok (Basuki, Ibu Sari, Kang Rudi) memakai basa Sunda lemes
- **Canon AGENTS.md §7:** IHM swasta, supranatural cover, pelaku manusia, korban manusia, tidak eksplisit, koordinator tidak fisik, peringatan konten wajib
- **Jangan edit `game/ui/tokens.rpy` manual** (dihasilkan dari `design-token.json`)
- **Lint bersih sebelum commit** (`renpy.exe <folder> lint` → `log.txt`)

---

## Review Focus

| Input / Kondisi | Perilaku yang Diharapkan | Task yang Menguji |
|---|---|---|
| Pemain baru (belum pernah main) | Klik Mulai → Kasus 1 | Task 12 |
| Pemain selesai Kasus 1 (ending Baik/Netral/Buruk) | Kembali menu utama → Klik Mulai → **Kasus 2** | Task 12 |
| Pemain jalanin jalur **Menyerah** Kasus 1 | `c01_menyerah` tidak dihitung "selesai" → Klik Mulai → **Kasus 1** | Task 12 |
| Semua kasus selesai (c01 + c02) | Klik Mulai → Screen **Pilih Kasus** muncul | Task 12 |
| Tombol "Galeri Ending" di menu utama | Buka screen galeri, tampil status 4 ending per kasus | Task 13 |
| Pemain klik hotspot di kandang 3× | Setiap klik: `on_aksi_investigasi()` dipanggil → ketakutan +2, ambang dicek; bukti `c02_jejak_rapi` ditemukan → notifikasi, masuk berkas | Task 3 |
| Pemain pilih opsi non-metodis di rumah warga/sesepuh | Rasionalitas -25, ketakutan +`TAKUT_BRANCH` (dari tuning), `cek_ambang()` dipicu | Task 4, 5 |
| Pemain selesaikan rumah sesepuh → analisis `benar` → kebun terbuka | Gate: `semua_bukti_lokasi("c02_rumah_sesepuh") and hasil_analisis.get("c02") == "benar"` → polaroid kebun muncul di papan | Task 6 |
| Pemain gagal analisis (salah) → pilih "Gali kuburan" | `terapkan_penalti(RASIO_PENALTI_SALAH)` → rollback diblokir, ending `c02_buruk` | Task 7, 8 |
| Pemain tekan ponsel di papan kapan saja | `screen konfirmasi_menyerah` → konfirmasi → `catat_kasus_menyerah("c02")` → `c02_menyerah` ending, tidak ada laporan/bayaran | Task 9 |
| Build web + HP | Semua hotspot ≥64px (touch target), meter overlay tidak menutupi konten, audio `ambient`/`sfx` berbunyi setelah interaksi pertama | Task 11 (M11) |

---

## Task 1: `data.rpy` — Konstanta Kasus 2

**Files:**
- Create: `game/cases/case02/data.rpy`

**Interfaces:**
- Consumes: `def_bukti`, `def_hotspot`, `def_firasat`, `def_analisis`, `def_lokasi`, `def_menyerah` dari `core/evidence.rpy`, `core/investigation.rpy`, `core/firasat.rpy`, `core/deduction.rpy`, `core/navigation.rpy` (init -40)
- Produces: Registry global `BUKTI`, `HOTSPOT`, `FIRASAT`, `ANALISIS["c02"]`, `KRONOLOGI_ITEMS`, `KRONOLOGI_KUNCI`, lokasi papan `c02_balai`, `c02_kandang`, `c02_rumah_warga`, `c02_rumah_sesepuh`, `c02_kebun`, flag `c02_*` di `core/state.rpy`

- [ ] **Step 1: Write failing lint check (placeholder)**
  - Run: `renpy.exe . lint` → expect: "case02/data.rpy not found" (file belum ada)

- [ ] **Step 2: Implement `data.rpy` per spec §3, §4, §5, §7, §10**
  - `def_bukti` 5× (ID, judul, deskripsi, lokasi)
  - `def_hotspot` untuk `c02_kandang` (3) + `c02_kebun` (3)
  - `def_firasat` 3 tingkat × 5 lokasi (`c02_kandang`, `c02_rumah_warga`, `c02_rumah_sesepuh`, `c02_kebun`, `c02_balai`)
  - `def_analisis("c02", [...], benar, sebagian)` per spec §4
  - `def_lokasi` 5× dengan `syarat` progresif (kandang → rumah warga → rumah sesepuh → kebun butuh analisis benar)
  - `def_menyerah("c02", "c02_b9_menyerah")`
  - `KRONOLOGI_ITEMS` 8 item, `KRONOLOGI_KUNCI` urutan yang benar
  - Flag `default` untuk state kasus (spec §10)

- [ ] **Step 3: Run lint to verify**
  - Run: `renpy.exe . lint` → `log.txt` bersih (0 error/warning)

- [ ] **Step 4: Commit**
  ```bash
  git add game/cases/case02/data.rpy
  git commit -m "feat(case02): add data.rpy — bukti, hotspot, firasat, analisis, lokasi, kronologi"
  ```

---

## Task 2: `b0_penugasan.rpy` + `b1_briefing.rpy` — Penugasan & Briefing

**Files:**
- Create: `game/cases/case02/b0_penugasan.rpy`
- Create: `game/cases/case02/b1_briefing.rpy`

**Interfaces:**
- Consumes: `pesan()` / `telepon()` dari `core/comms.rpy`, `def_lokasi("c02_balai", ...)` dari data.rpy, `c02_balai_diperkenalkan` flag
- Produces: Label `c02_b0_penugasan` (koordinator assign), `c02_b1_briefing` (Basuki di balai desa), set `c02_balai_diperkenalkan = True`, jump ke `papan_navigasi("c02")`

- [ ] **Step 1: Write `b0_penugasan.rpy`**
  - `label c02_b0_penugasan:`
  - Koordinator via `pesan("koordinator", "...")` — 4 bulan setelah kasus 1, kasus baru di Banten
  - Zayn & Lily reaksi singkat
  - `return`

- [ ] **Step 2: Write `b1_briefing.rpy`**
  - `label c02_b1_briefing:`
  - `scene bg_c02_balai with dissolve`
  - Basuki (karakter `basuki`, NPC kiri) briefing: ternak hilang, ketukan kaca, warga bilang kuyang
  - Zayn tanya prosedural; Lily tidak nyaman
  - `$ c02_balai_diperkenalkan = True`
  - `call papan_navigasi("c02")`
  - `return`

- [ ] **Step 3: Lint & quick compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → `*.rpyc` update, no `errors.txt`

- [ ] **Step 4: Commit**
  ```bash
  git add game/cases/case02/b0_penugasan.rpy game/cases/case02/b1_briefing.rpy
  git commit -m "feat(case02): add b0_penugasan, b1_briefing — penugasan koordinator & briefing Basuki"
  ```

---

## Task 3: `b2_kandang.rpy` — Hotspot Loop Kandang Ternak

**Files:**
- Create: `game/cases/case02/b2_kandang.rpy`

**Interfaces:**
- Consumes: `call investigasi_lokasi` dari `core/investigation.rpy`, `lokasi_survei = "c02_kandang"`, hotspot `jejak_masuk`, `pintu_kandang`, `sudut_pakan` dari data.rpy, `temukan_bukti("c02_jejak_rapi")`, flag `c02_kandang_selesai`
- Produces: Label `c02_b2_kandang` (hotspot loop), `c02_kandang_jejak_masuk` (bukti), `c02_kandang_pintu`/`c02_kandang_pakan` (flavor), set `c02_kandang_selesai = True` saat kembali ke papan

- [ ] **Step 1: Write `b2_kandang.rpy`**
  - `label c02_b2_kandang:`
    - `scene bg_c02_kandang with dissolve`
    - `$ lokasi_survei = "c02_kandang"`
    - `if not c02_kandang_diperkenalkan:` dialog pembuka Zayn/Lily → `$ c02_kandang_diperkenalkan = True`
    - `call investigasi_lokasi`
    - `$ c02_kandang_selesai = True`
    - `return`
  - `label c02_kandang_jejak_masuk:`
    - Zayn catat jejak rapi, Lily merasakan bau darah
    - `$ temukan_bukti("c02_jejak_rapi")`
    - `return`
  - `label c02_kandang_pintu:` / `label c02_kandang_pakan:` — flavor text, no bukti, `return`

- [ ] **Step 2: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 3: Commit**
  ```bash
  git add game/cases/case02/b2_kandang.rpy
  git commit -m "feat(case02): add b2_kandang — hotspot loop kandang ternak (3 hotspot, 1 bukti)"
  ```

---

## Task 4: `b3_rumah_warga.rpy` — Branch Choice Rumah Warga Saksi

**Files:**
- Create: `game/cases/case02/b3_rumah_warga.rpy`

**Interfaces:**
- Consumes: `menu:` branch choice (4 opsi, 1 metodis), `tambah_rasionalitas()`, `tambah_ketakutan(TAKUT_BRANCH)` dari `core/meters.rpy`, `temukan_bukti("c02_ketukan_kaca")`, flag `c02_rumah_warga_selesai`, `c02_rumah_warga_diperkenalkan`
- Produces: Label `c02_b3_rumah_warga` (branch choice), set `c02_rumah_warga_selesai = True`, bukti `c02_ketukan_kaca` ditemukan via opsi metodis

- [ ] **Step 1: Write `b3_rumah_warga.rpy`**
  - `label c02_b3_rumah_warga:`
    - `scene bg_c02_rumah_warga with dissolve`
    - `$ lokasi_survei = "c02_rumah_warga"` (untuk meter/firasat)
    - `if not c02_rumah_warga_diperkenalkan:` pembuka → flag
    - `menu:` 4 opsi (posisi metodis diacak: `renpy.random.shuffle` atau logika acak)
      - Metodis: "Tanyakan detail ketukan..." → `$ tambah_rasionalitas(10)` → `$ temukan_bukti("c02_ketukan_kaca")` → dialog detail
      - 3× Terburu-buru: `$ tambah_rasionalitas(-25)` → `$ tambah_ketakutan(TAKUT_BRANCH)` → dialog non-bukti
    - `$ c02_rumah_warga_selesai = True`
    - `return`

- [ ] **Step 2: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 3: Commit**
  ```bash
  git add game/cases/case02/b3_rumah_warga.rpy
  git commit -m "feat(case02): add b3_rumah_warga — branch choice wawancara Ibu Sari (1 metodis, 3 terburu-buru)"
  ```

---

## Task 5: `b4_rumah_sesepuh.rpy` — Branch Choice Rumah Sesepuh

**Files:**
- Create: `game/cases/case02/b4_rumah_sesepuh.rpy`

**Interfaces:**
- Consumes: `menu:` branch choice (4 opsi, 1 metodis), `tambah_rasionalitas()`, `tambah_ketakutan(TAKUT_BRANCH)`, `temukan_bukti("c02_cerita_sesepuh")`, flag `c02_rumah_sesepuh_selesai`, `c02_rumah_sesepuh_diperkenalkan`
- Produces: Label `c02_b4_rumah_sesepuh`, set `c02_rumah_sesepuh_selesai = True`, bukti `c02_cerita_sesepuh` ditemukan via opsi metodis

- [ ] **Step 1: Write `b4_rumah_sesepuh.rpy`**
  - `label c02_b4_rumah_sesepuh:`
    - `scene bg_c02_rumah_sesepuh with dissolve`
    - `$ lokasi_survei = "c02_rumah_sesepuh"`
    - `if not c02_rumah_sesepuh_diperkenalkan:` pembuka Kang Rudi → flag
    - `menu:` 4 opsi (metodis diacak)
      - Metodis: "Tanyakan perbedaan kuyang asli vs ini" → `$ tambah_rasionalitas(10)` → `$ temukan_bukti("c02_cerita_sesepuh")` → dialog penjelasan Kang Rudi
      - 3× Terburu-buru: `$ tambah_rasionalitas(-25)` → `$ tambah_ketakutan(TAKUT_BRANCH)` → dialog non-bukti
    - `$ c02_rumah_sesepuh_selesai = True`
    - `return`

- [ ] **Step 2: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 3: Commit**
  ```bash
  git add game/cases/case02/b4_rumah_sesepuh.rpy
  git commit -m "feat(case02): add b4_rumah_sesepuh — branch choice obrolan Kang Rudi (1 metodis, 3 terburu-buru)"
  ```

---

## Task 6: `b5_kebun.rpy` — Hotspot Loop Kebun (Kuburan)

**Files:**
- Create: `game/cases/case02/b5_kebun.rpy`

**Interfaces:**
- Consumes: `call investigasi_lokasi`, `lokasi_survei = "c02_kebun"`, hotspot `tanah_terganggu`, `pohon_tua`, `lubang_gali` (tersembunyi sampai analisis benar), `temukan_bukti("c02_tanah_terganggu")`, `temukan_bukti("c02_jasad_pisau_catatan")`, flag `c02_kebun_diperkenalkan`, `c02_kebun_selesai`, gate via `def_lokasi` syarat di data.rpy
- Produces: Label `c02_b5_kebun`, `c02_kebun_tanah` (bukti 4), `c02_kebun_pohon` (flavor), `c02_kebun_gali` (bukti 5 — hanya jika analisis benar), set `c02_kebun_selesai = True`

- [ ] **Step 1: Write `b5_kebun.rpy`**
  - `label c02_b5_kebun:`
    - `scene bg_c02_kebun with dissolve`
    - `$ lokasi_survei = "c02_kebun"`
    - `if not c02_kebun_diperkenalkan:` pembuka (Lily merasa berat) → flag
    - `call investigasi_lokasi` (hotspot `tanah_terganggu` & `pohon_tua` selalu ada; `lubang_gali` hanya muncul bila `hasil_analisis.get("c02") == "benar"` — cek di `def_hotspot` syarat atau di label aksi)
    - `$ c02_kebun_selesai = True`
    - `return`
  - `label c02_kebun_tanah:` → `$ temukan_bukti("c02_tanah_terganggu")` → `return`
  - `label c02_kebun_pohon:` → flavor tali di cabang → `return`
  - `label c02_kebun_gali:` → `$ temukan_bukti("c02_jasad_pisau_catatan")` → Zayn/Lily reaksi (tertahan, hormat) → `return`

- [ ] **Step 2: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 3: Commit**
  ```bash
  git add game/cases/case02/b5_kebun.rpy
  git commit -m "feat(case02): add b5_kebun — hotspot loop kebun/kuburan (2 bukti, 1 flavor, gate analisis benar)"
  ```

---

## Task 7: `b6_analisis.rpy` — Kronologi + Analisis di Balai Desa

**Files:**
- Create: `game/cases/case02/b6_analisis.rpy`

**Interfaces:**
- Consumes: `call screen kronologi(KRONOLOGI_ITEMS, ...)` dari `core/kronologi.rpy` + `ui/screen_kronologi.rpy`, `evaluasi_kronologi(urutan, KRONOLOGI_KUNCI)` (murni), `call screen analisis("c02")` dari `core/deduction.rpy` + `ui/screen_analisis.rpy`, flag `c02_analisis_selesai`
- Produces: Label `c02_b6_analisis`, kronologi retry hingga benar, lalu analisis bukti → hasil tersimpan di `hasil_analisis["c02"]` (`benar`/`sebagian`/`salah`)

- [ ] **Step 1: Write `b6_analisis.rpy`**
  - `label c02_b6_analisis:`
    - `scene bg_c02_balai with dissolve` (malam)
    - Zayn: "Sebelum simpulkan, susun kronologinya."
    - `call screen kronologi(KRONOLOGI_ITEMS, judul="Kronologi Kasus C02")`
    - `$ urutan = _return`
    - `if urutan is None:` (pemain keluar) → `return` (kembali ke papan)
    - `$ benar = evaluasi_kronologi(urutan, KRONOLOGI_KUNCI)`
    - `if not benar:` → Lily/Zayn komentar salah → `jump c02_b6_analisis` (retry, no soft-lock)
    - Kronologi benar → Zayn ringkas → `call screen analisis("c02")`
    - `$ c02_analisis_selesai = True`
    - `return`

- [ ] **Step 2: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 3: Commit**
  ```bash
  git add game/cases/case02/b6_analisis.rpy
  git commit -m "feat(case02): add b6_analisis — kronologi debrief + analisis bukti di balai desa"
  ```

---

## Task 8: `b7_penyelesaian.rpy` — Pilihan Ending + Laporan

**Files:**
- Create: `game/cases/case02/b7_penyelesaian.rpy`

**Interfaces:**
- Consumes: `hasil_analisis["c02"]` (dari analisis), `menu:` 3 pilihan ending, `selesaikan_kasus({"kasus": "c02", "cara": ...})` dari `core/endings.rpy`, `call screen laporan` dari `ui/screen_laporan.rpy`, flag `c02_kasus_selesai`
- Produces: Label `c02_b7_penyelesaian`, mapping analisis × pilihan → ending ID, `laporan_terakhir` terisi, `persistent.endings` update

- [ ] **Step 1: Write `b7_penyelesaian.rpy`**
  - `label c02_b7_penyelesaian:`
    - `scene bg_c02_balai with dissolve` (pagi)
    - Zayn lapor ke Basuki: baca `hasil_analisis.get("c02")` apa adanya (`benar`/`sebagian`/`salah`/kosong)
    - `menu:` (caption: "Apa keputusanmu?")
      - "Gali kuburan" → `$ cara = "pemakaman"`
      - "Lapor ke Basuki (tanpa gali)" → `$ cara = "pengusiran"`
      - "Tutup kasus" → `$ cara = "tutup"`
    - `$ laporan = selesaikan_kasus({"kasus": "c02", "cara": cara})`
    - `call screen laporan`
    - `$ c02_kasus_selesai = True`
    - `return`

- [ ] **Step 2: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 3: Commit**
  ```bash
  git add game/cases/case02/b7_penyelesaian.rpy
  git commit -m "feat(case02): add b7_penyelesaian — pilihan ending (gali/lapor/tutup) + laporan kasus"
  ```

---

## Task 9: `b8_penutup.rpy` + `b9_menyerah.rpy` — Penutup & Jalur Menyerah

**Files:**
- Create: `game/cases/case02/b8_penutup.rpy`
- Create: `game/cases/case02/b9_menyerah.rpy`

**Interfaces:**
- Consumes: `laporan_terakhir["ending"]` (`c02_baik`/`c02_netral`/`c02_buruk`), `mulai_panggilan`, `bicara_telepon`, `akhiri_panggilan` dari `core/comms.rpy`, `catat_kasus_menyerah("c02")` dari `core/endings.rpy`, `renpy.full_restart()`
- Produces: `c02_b8_penutup` (telepon koordinator per ending → `full_restart`), `c02_b9_menyerah` (ponsel → konfirmasi → `catat_kasus_menyerah` → `full_restart`)

- [ ] **Step 1: Write `b8_penutup.rpy`**
  - `label c02_b8_penutup:` (pembungkus)
    - `scene Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with dissolve` (layar hitam, no sprite)
    - `call c02_b8_percakapan`
    - `renpy.full_restart()`
  - `label c02_b8_percakapan:`
    - `$ mulai_panggilan("koordinator")`
    - Cabang per `laporan_terakhir["ending"]`:
      - `c02_baik`: Koordinator puji, bayar cair, "Keadilan lewat bukti."
      - `c02_netral`: Koordinator netral, bayar cair tapi "Masih ada yang tersisa."
      - `c02_buruk`: Koordinator kecewa, bayar minimal/tidak cair, "IHM gagal."
    - `$ akhiri_panggilan()`
    - `return`

- [ ] **Step 2: Write `b9_menyerah.rpy`**
  - `label c02_b9_menyerah:` (pembungkus)
    - `scene Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with dissolve`
    - `call c02_b9_percakapan`
    - `renpy.full_restart()`
  - `label c02_b9_percakapan:`
    - `$ mulai_panggilan("koordinator")`
    - Koordinator: "Kasus dihentikan. Bukan diselesaikan. Tidak ada pencairan."
    - `$ catat_kasus_menyerah("c02")` (block rollback, ending `c02_menyerah`)
    - `$ akhiri_panggilan()`
    - `return`

- [ ] **Step 3: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 4: Commit**
  ```bash
  git add game/cases/case02/b8_penutup.rpy game/cases/case02/b9_menyerah.rpy
  git commit -m "feat(case02): add b8_penutup, b9_menyerah — telepon koordinator per ending + jalur menyerah"
  ```

---

## Task 10: Integrasi ke `script.rpy` & Karakter (Kasus 2 Only)

**Files:**
- Modify: `game/characters.rpy` (tambah `define basuki`, `define ibu_sari`, `define kang_rudi`)
- **Catatan:** `script.rpy` flow controller di-handle di Task 12

**Interfaces:**
- Consumes: Karakter NPC untuk dialog
- Produces: Definisi karakter siap pakai

- [ ] **Step 1: Tambah karakter di `characters.rpy`**
  - `define basuki = Character("Basuki", color="#D1D5DE")` (NPC kiri, no sprite yet)
  - `define ibu_sari = Character("Ibu Sari", color="#D1D5DE")`
  - `define kang_rudi = Character("Kang Rudi", color="#D1D5DE")`

- [ ] **Step 2: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 3: Commit**
  ```bash
  git add game/characters.rpy
  git commit -m "feat(case02): add NPC characters (Basuki, Ibu Sari, Kang Rudi)"
  ```

---

## Task 11: Verifikasi Manual (Playtest) — M11 Scope

**Files:** (tidak ada file baru, hanya verifikasi)

**Interfaces:**
- Consumes: Seluruh implementasi Task 1–10
- Produces: Bukti jalur lengkap ke 4 ending + menyerah, meteran berfungsi, save/load/rollback OK, build web + HP

- [ ] **Step 1: Jalankan game di Ren'Py Launcher**
  - Mulai kasus 2 → penugasan → briefing → papan → kandang (3 hotspot) → rumah warga (branch choice) → rumah sesepuh (branch choice) → analisis (kronologi + analisis) → kebun (2 bukti) → penyelesaian (3 ending) → penutup
  - Uji jalur **menyerah** di tengah investigasi (ponsel → konfirmasi)
  - Uji **meteran**: rasionalitas turun saat salah analisis/terburu-buru, ketakutan naik per aksi & firasat, ambang terpicu (blackout/ kedip lampu)
  - Uji **save/load** di tengah hotspot loop & branch choice
  - Uji **rollback** terblokir setelah penalti analisis salah

- [ ] **Step 2: Build web + uji browser**
  - Launcher → Web (Beta) → Build Web Application → `web.zip`
  - Buka di Chrome desktop, Firefox, Chrome Android / Safari iOS
  - Cek: hotspot sentuh ≥48px, meter overlay tidak overlap, audio `ambient`/`sfx` bunyi setelah interaksi pertama

- [ ] **Step 3: Commit verifikasi (tag manual)**
  ```bash
  git tag -a case02-playtest-ok -m "Case02 playtest passed: 4 ending + menyerah, meteran, save/load, web OK"
  ```

---

## Task 12: Flow Otomatis Menu Utama + Screen Pilih Kasus

**Files:**
- Modify: `game/core/endings.rpy` (tambah helper `daftar_kasus_selesai`, `kasus_berikutnya`, `label_start_kasus`)
- Modify: `game/script.rpy` (ubah `label start` jadi flow controller; tambah `label start_c01`, `label start_c02`)
- Create: `game/ui/screen_pilih_kasus.rpy`

**Interfaces:**
- Consumes: `persistent.endings`, `label_start_kasus` mapping
- Produces: Flow otomatis kasus berikutnya, screen pilih kasus saat semua selesai

- [ ] **Step 1: Tambah helper di `core/endings.rpy`**
  ```renpy
  init python:
      def daftar_kasus_selesai():
          selesai = set()
          for e in persistent.endings:
              if e.startswith("c") and "_" in e and not e.endswith("_menyerah"):
                  selesai.add(e.split("_")[0])
          return sorted(selesai, key=lambda x: int(x[1:]))

      def kasus_berikutnya():
          semua_kasus = ["c01", "c02"]  # tambah c03 dst pasca-MVP
          selesai = daftar_kasus_selesai()
          for k in semua_kasus:
              if k not in selesai:
                  return k
          return None

      def label_start_kasus(case_id):
          return {
              "c01": "start_c01",
              "c02": "start_c02",
          }.get(case_id, "start_c01")
  ```

- [ ] **Step 2: Ubah `label start` di `script.rpy` + tambah label start per kasus**
  ```renpy
  label start:
      $ next_case = kasus_berikutnya()
      if next_case:
          jump expression label_start_kasus(next_case)
      else:
          call screen pilih_kasus
          $ chosen = _return
          if chosen:
              jump expression label_start_kasus(chosen)
          else:
              jump start

  label start_c01:
      call c01_b0_penugasan
      call c01_b1_briefing
      call papan_navigasi("c01")
      return

  label start_c02:
      call c02_b0_penugasan
      call c02_b1_briefing
      call papan_navigasi("c02")
      return
  ```

- [ ] **Step 3: Buat `game/ui/screen_pilih_kasus.rpy`**
  - Screen modal, tag menu, zorder 100
  - Background `Solid(TOKEN_PRIMITIVE_COLOR_INK__950)`
  - Vbox center, spacing 24
  - Judul "Semua kasus terselesaikan." + "Pilih kasus untuk dimainkan ulang:"
  - Loop dinamis dari `["c01", "c02"]` → textbutton dengan label + ending status
  - Tombol "Kembali ke Menu" → `Return(None)`
  - Style pakai token (touch target 48px, choice_button style)

- [ ] **Step 4: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 5: Commit**
  ```bash
  git add game/core/endings.rpy game/script.rpy game/ui/screen_pilih_kasus.rpy
  git commit -m "feat(flow): auto case progression + pilih_kasus screen when all done"
  ```

---

## Task 13: Galeri Ending

**Files:**
- Create: `game/ui/screen_galeri_ending.rpy`
- Modify: `game/screens.rpy` (tambah tombol "Galeri Ending" di menu utama)
- Modify: `game/core/endings.rpy` (perluas `def_ending` dengan field `teks_laporan`, `teks_koordinator` untuk preview galeri)
- Modify: `game/cases/case01/data.rpy` & `game/cases/case02/data.rpy` (update `def_ending` calls dengan field baru)

**Interfaces:**
- Consumes: `persistent.endings`, `ENDINGS` registry, token UI
- Produces: Screen galeri ending accessible dari menu utama

- [ ] **Step 1: Perluas `def_ending` di `core/endings.rpy`**
  - Tambah parameter opsional: `teks_laporan`, `teks_koordinator`, `judul`
  - Simpan ke `ENDINGS[ending_id]` dict lengkap

- [ ] **Step 2: Update `def_ending` calls di `case01/data.rpy` & `case02/data.rpy`**
  - Tambah field `teks_laporan` (ringkasan laporan Zayn), `teks_koordinator` (dialog koordinator), `judul` (nama ending)
  - Contoh Kasus 2:
    ```renpy
    def_ending("c02_baik", {
        "judul": "Keadilan Lewat Bukti",
        "teks_laporan": "Jasad ditemukan di kuburan buru-buru di kebun. Pisau & catatan harian mengungkap pelaku: warga kampung sebelah yang mencuri ternak & menakuti warga. Polisi ditangkap pelaku.",
        "teks_koordinator": "Baik. Bayaran dicairkan. 'Keadilan lewat bukti, bukan legenda.'",
        "alasan": "pemakaman",
        "cara": "pemakaman",
    })
    ```

- [ ] **Step 3: Buat `game/ui/screen_galeri_ending.rpy`**
  - Screen modal, tag menu, zorder 100
  - Background `Solid(TOKEN_PRIMITIVE_COLOR_INK__950)`
  - Viewport scrollable
  - Per kasus (c01, c02): header + grid 2×2 ending (baik, netral, buruk, menyerah)
  - Setiap ending: icon ●/○, label, warna biru/muted, preview teks laporan kalau achieved
  - Tombol "Tutup" → `Return()`

- [ ] **Step 4: Tambah tombol "Galeri Ending" di `screens.rpy` (main menu)**
  - Di main menu vbox, setelah tombol "Mulai" / "Lanjutkan"
  - `textbutton "Galeri Ending" action ShowMenu("galeri_ending")`

- [ ] **Step 5: Lint & compile**
  - Run: `renpy.exe . lint` → bersih
  - Run: `renpy.exe . --compile` → ok

- [ ] **Step 6: Commit**
  ```bash
  git add game/core/endings.rpy game/cases/case01/data.rpy game/cases/case02/data.rpy game/ui/screen_galeri_ending.rpy game/screens.rpy
  git commit -m "feat(gallery): ending gallery screen + menu button + enriched ending registry"
  ```

---

## Execution Handoff

**Plan complete and saved to `docs/superpowers/plans/2026-12-19-kasus2-implementation.md`. Please review the plan. Does it capture what you want?**

**Recommended execution:** **Subagent-driven** — karena 13 task bergantungan interface (data.rpy → script per babak → flow controller → galeri), reviewer independen per task memastikan kontrak API inti (`core/` frozen) tidak dilanggar, dan kanon AGENTS.md terjaga. Setiap task punya deliverable yang bisa diuji lint + compile independen.

---

*Generated via superpowers:writing-plans skill. Ready for implementation.*