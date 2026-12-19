# MILESTONES — Berkas Mistis

| | |
|---|---|
| **Proyek** | Berkas Mistis |
| **Jenis dokumen** | Urutan pengerjaan (tanpa tanggal dan tanpa estimasi waktu) |
| **Merujuk ke** | `PRD.md` v0.7, `ARCHITECT.md` v0.5, `GOVERNANCE.md` v0.4, `AGENTS.md` v0.5 |
| **Status** | Draf 0.4 |
| **Tanggal** | 2026-11-30 |

> Catatan baca: bagian bertanda **(Usulan)** adalah saran yang belum diputuskan pemilik proyek. Urutan di sini ditentukan oleh **dependensi**, bukan oleh perkiraan waktu.

---

## 1. Tujuan Dokumen

Menetapkan **urutan pengerjaan** MVP supaya:

1. Setiap fitur dan fungsi **punya tepat satu pemilik** (satu milestone, satu modul). Tidak ada dua milestone yang membangun hal yang sama.
2. Milestone berikutnya hanya **memakai** hasil milestone sebelumnya, tidak membuat ulang.
3. Konten cerita tidak diam-diam menambah mekanik baru.

## 2. Aturan Anti-Tumpang-Tindih

| # | Aturan |
|---|---|
| R1 | **Satu kemampuan, satu pemilik.** Setiap kemampuan di tabel bagian 4 hanya dibangun di satu milestone dan satu modul. |
| R2 | **Konsumen membaca, tidak menghitung ulang.** Contoh: ambang meteran dihitung sekali di `cek_ambang()`; layar, firasat, efek, dan analisis hanya membaca statusnya. |
| R3 | **Konten hanya memanggil API inti.** Folder `game/cases/` tidak boleh mendefinisikan mekanik, layar, atau fungsi baru. |
| R4 | **Bekukan antarmuka sebelum dipakai.** Nama dan parameter fungsi publik inti (bagian 5) ditetapkan sebelum milestone konsumennya dimulai. |
| R5 | **Kebutuhan baru = permintaan perubahan.** Jika saat menulis konten ditemukan kebutuhan mekanik baru, kembali ke milestone pemiliknya; jangan menambal di tempat. |
| R6 | **Stub, bukan duplikat.** Jika bagian yang dibutuhkan belum selesai, pakai stub dengan antarmuka yang sama, lalu **ganti** stub itu, jangan tambahkan versi kedua. |
| R7 | **Gerbang harus lulus.** Milestone berikutnya baru dimulai setelah kriteria selesai milestone sebelumnya terpenuhi. |
| R8 | **Perubahan pada pemilik, bukan pada pengguna.** Bug di fitur X diperbaiki di modul pemilik X, bukan dengan akal-akalan di modul yang memakainya. |

## 3. Urutan dan Dependensi

```
D0 → M0 → M1 → M2 → M3 → M4 → M5 → M6 → M7 → M8 → M9 → M10 → M11 → M12
```

| Milestone | Nama | Bergantung pada |
|---|---|---|
| **D0** | Sinkronisasi dokumen | Semua berkas dokumen sudah ada |
| **M0** | Fondasi proyek dan pipeline web | D0 |
| **M1** | Token desain dan UI dasar | M0 |
| **M2** | Mesin state (meteran, bukti, gerbang, registry ending) | M0 |
| **M3** | Investigasi dan berkas kasus | M1, M2 |
| **M4** | Meteran UI dan Tanya Lily | M1, M2, M3 |
| **M5** | Efek atmosferik | M1, M2 |
| **M6** | Telepon/pesan koordinator | M1 |
| **M7** | Analisis bukti | M2, M3 |
| **M8** | Penyelesaian, ending, laporan kasus | M2, M6, M7 |
| **M9** | Konten kasus 1 | M3–M8 (semua mekanik sudah ada) |
| **M10** | Aset dan audio final | M9 |
| **M11** | Penyeimbangan dan QA web | M10 |
| **M12** | Rilis MVP | M11 + gerbang publikasi (bagian 7) |

**Catatan paralel (tidak menyentuh kode):** penulisan naskah dan panduan gaya visual bisa berjalan sejak M0 tanpa menunggu milestone lain, karena belum memasuki folder `core/`. Detail di bagian 8.

---

## 4. Peta Kepemilikan Kemampuan

Setiap baris punya **satu** pemilik. Ini rujukan utama untuk menghindari tumpang tindih.

| Kemampuan | FR | Pemilik | Modul |
|---|---|---|---|
| Dialog dan definisi karakter | FR-03 | M0 | `characters.rpy` |
| Peringatan konten | FR-01 | M1 | `ui/screen_peringatan.rpy`, `label splashscreen` |
| Menu utama, simpan/muat, pengaturan | FR-02, FR-13 | M1 | `screens.rpy`, `gui.rpy` |
| Token desain dan generator | — | M1 | `design-token.json`, `tools/gen_tokens.py`, `ui/tokens.rpy` |
| Konstanta penyeimbang | — | M2 | `core/tuning.rpy` |
| State inti (`default`) | — | M2 | `core/state.rpy` |
| **Logika** meteran (nilai, ambang, penalti, kebijakan rollback) | FR-16, FR-18 | M2 | `core/meters.rpy` |
| Registry bukti dan temuan bukti | — | M2 | `core/evidence.rpy` |
| Mekanisme opsi dialog bersyarat bukti | FR-07 | M2 | `core/evidence.rpy` (`punya_bukti`) |
| Gerbang progres | FR-09 | M2 | `core/gates.rpy` |
| Registry ending dan `persistent` | — | M2 | `core/endings.rpy` (bagian data) |
| Layar survei, hotspot, loop investigasi | FR-05 | M3 | `core/investigation.rpy`, `ui/screen_survei.rpy` |
| Berkas kasus (layar) | FR-06 | M3 | `ui/screen_berkas.rpy` |
| **Tampilan** meteran | FR-16 | M4 | `ui/screen_meters.rpy` |
| Tanya Lily (firasat) | FR-08 | M4 | `core/firasat.rpy` |
| Efek atmosferik (lampu, getar, noise, efek ambang visual/audio) | FR-14, FR-18 | M5 | `core/fx.rpy` |
| Telepon dan pesan koordinator | FR-17 | M6 | `core/comms.rpy`, `ui/screen_pesan.rpy` |
| Analisis bukti | FR-10 | M7 | `core/deduction.rpy`, `ui/screen_analisis.rpy` |
| Pilihan penyelesaian, alur ending | FR-11 | M8 | `core/endings.rpy` (bagian alur) |
| Laporan kasus | FR-12 | M8 | `core/endings.rpy` (layar laporan) |
| **Isi** briefing, wawancara, riset, basement, penutup | FR-04, FR-07 | M9 | `cases/case01/` |
| Aset visual dan audio final | — | M10 | `game/images/`, `game/audio/` |
| Galeri ending | FR-15 | Pasca-MVP | — |

**Pembagian lapisan** (bukan tumpang tindih): untuk meteran, M2 memegang *logika*, M4 memegang *tampilan*, M5 memegang *efek*. Untuk wawancara, M2 memegang *mekanisme*, M9 memegang *isi*.

---

## 5. Kontrak Antarmuka Inti (dibekukan)

Fungsi dan data publik yang boleh dipakai milestone lain. **Dibekukan sebelum konsumennya mulai (R4).** Nama di tabel ini sudah disalin ke `ARCHITECT.md` bagian 7.10 (D0.3 selesai, 2026-11-30); di sana kolom Pemilik memakai nama modul dan aturan beku (R4) beserta larangan menghitung ulang (R2) dicatat. Perubahan nama atau parameter kontrak dilakukan di `ARCHITECT.md`, bukan di dokumen ini.

| API | Pemilik | Dipakai oleh |
|---|---|---|
| `Meter.ubah(delta)` | M2 | internal M2 |
| `on_aksi_investigasi()` (menambah ketakutan per aksi lalu memanggil `cek_ambang()`) | M2 | M3 |
| `terapkan_penalti(n=RASIO_PENALTI_SALAH)` (mengurangi rasionalitas, memblokir rollback, memanggil `cek_ambang()`) | M2 | M7, M9 |
| `cek_ambang()` (menghitung status; satu-satunya tempat ambang dihitung) | M2 | M2 saja |
| `status_rasio`, `status_takut` (hanya dibaca) | M2 | M4, M5, M7, M9 |
| `temukan_bukti(id)` | M2 | M3, M9 |
| `punya_bukti(id)` | M2 | M3, M7, M9 |
| `bukti_cukup(wajib, minimum)` | M2 | M3, M9 |
| `catat_ending(id)` | M2 | M8 |
| `call screen survei(lokasi)` | M3 | M9 |
| `tanya_lily(lokasi)` | M4 | M3 (tombol), M9 |
| `kedip_lampu()`, `getar_layar()`, dan efek lain | M5 | M9, M2 (lewat status) |
| `pesan(pengirim, teks)`, `telepon(pengirim, teks)` | M6 | M9 |
| `call screen analisis("c01")` | M7 | M9 |
| `selesaikan_kasus(pilihan)` | M8 | M9 |

---

## 6. Rincian Milestone

Tiap milestone punya: tujuan, hasil, **kriteria selesai** (gerbang), dan skenario uji. Status awal semuanya belum dimulai.

Setiap milestone dipecah menjadi **task kecil** bernomor `M<n>.<urutan>` (misal `M2.3` = milestone M2, task ketiga). Aturan membaca daftar task:

- Urutan task di dalam milestone mengikuti **dependensi**. Task tanpa ketergantungan antar-task bisa dikerjakan **paralel**.
- Ketergantungan ke task lain ditulis eksplisit setelah nama task, dalam bentuk `→ butuh M2.3`. Tanpa catatan berarti tidak bergantung pada task sesudahnya.
- **Gerbang tetap per milestone (R7), bukan per task.** Milestone berikutnya baru dimulai setelah "Selesai bila" milestone sebelumnya terpenuhi.
- Task yang masih menunggu bagian lain memakai **stub** dengan antarmuka sama, bukan duplikat (R6).

### D0 — Sinkronisasi dokumen

- [x] **D0.1** Perbarui `PRD.md` ke versi berikutnya dengan keputusan dari `ARCHITECT.md`, `AGENTS.md`, `GOVERNANCE.md`, dan dokumen ini. → selesai 2026-11-30: `PRD.md` naik ke Draf 0.7 — §15 poin 7 (lisensi kode GPL-3.0) dan poin 8 (hosting GitHub) diambil dari `GOVERNANCE.md`, ruang lingkup "Masih terbuka" diperjelas.
- [x] **D0.2** Perbaiki rujukan nama berkas keempat di `PRD.md` bagian 16 menjadi `GOVERNANCE.md`. → selesai 2026-11-30: salah tulis `GONERVANCE.md` sudah tidak ada sejak `PRD.md` Draf 0.3, jadi sisanya verifikasi; §16 diverifikasi dan dilengkapi `DESIGN.md`, `PRODUCT.md`, `LICENSE` serta catatan bahwa `design-token.json` dan `LICENSE` berada di akar repositori.
- [x] **D0.3** Salin kontrak antarmuka (bagian 5) ke `ARCHITECT.md`. → butuh D0.1 → selesai 2026-11-30: kontrak disalin ke `ARCHITECT.md` bagian 7.10 dengan kolom Pemilik berupa nama modul; tidak ada nomor bagian lain yang bergeser.
- [x] **D0.4** Pastikan tidak ada pertentangan antar-dokumen (aturan prioritas: PRD → ARCHITECT → AGENTS). → butuh D0.1–D0.3 → selesai 2026-11-30: 69 rujukan "bagian N" diperiksa dan tetap valid (tidak ada nomor yang bergeser); kontradiksi ditutup di PRD, ARCHITECT, GOVERNANCE, AGENTS, PRODUCT.md, dan DESIGN.md (status rating 17+, aturan meteran/rollback/firasat, contoh kode §7.4–7.7, versi rujukan, klaim keberadaan DESIGN.md/font, dan path berkas akar repo); rujukan `design-token.json` dari dalam `docs/` dinyatakan sebagai berkas akar repo di setiap daftar dokumen terkait.
- **Selesai bila:** semua dokumen konsisten dan versinya naik.

### M0 — Fondasi proyek dan pipeline web

- [x] **M0.1** Inisialisasi proyek Ren'Py dengan versi yang dikunci. → selesai 2026-11-30: versi dikunci di **8.5.3** (keputusan A9, `ARCHITECT.md`); proyek diverifikasi dengan `renpy.exe lint` pada SDK 8.5.3 — keluar 0, satu-satunya keluhan `bg blck` berasal dari scaffold starter dan menjadi pekerjaan M0.4.
- [x] **M0.2** Buat struktur folder sesuai `ARCHITECT.md` bagian 4 dan `.gitignore`. → selesai 2026-11-30: `game/core/`, `game/cases/case01/`, `game/images/{bg,sprite,ui}/`, `game/audio/{music,sfx,ambient}/` dibuat sebagai direktori ber-`.gitkeep` (tanpa berkas `.rpy` kosong, sesuai R6); `.gitignore` mendapat `__pycache__/`, `*.pyc`, dan artefak build web. `game/font/` sudah di-commit bersama catatan lisensi SIL OFL 1.1 di `assets-src/ASET-SUMBER.md` (catatan lama pada baris ini — "belum di-commit" — tidak berlaku lagi sejak catatan lisensi font dibuat).
- [x] **M0.3** `characters.rpy` (Zayn, Lily, sebutan "Koordinator" tanpa nama, dan NPC). → butuh M0.1 → selesai 2026-11-30: `z`, `l`, `koordinator`, dan `suhendra` didefinisikan. "Koordinator" hanya sebutan netral — tanpa sprite, tanpa nama (PRD bagian 4.2 dan 15.4). Tanpa warna per karakter; warna mengikuti token UI milik M1.
- [x] **M0.4** `script.rpy` sebagai titik masuk: `label start` → `splashscreen` (sementara sebagai stub, R6). → butuh M0.3 → selesai 2026-11-30: scaffold starter Ren'Py (`define e`, `image bg blck`, dialog "Kamu telah membuat game Ren'Py baru") dibuang; `label start` memanggil `splashscreen`; `splashscreen` masih stub kosong untuk diganti layar peringatan konten di M1.3.
- [ ] **M0.5** Build web kosong berhasil dan terunggah ke halaman itch.io privat. → butuh M0.1–M0.4 → **sebagian (2026-11-30):** lint bersih (proses keluar normal) dan `renpy.exe --compile` **mengompilasi berhasil** — `*.rpyc` diperbarui, tidak ada `errors.txt`/`traceback.txt`; proses CLI-nya lalu menggantung karena mesin headless tak punya OpenGL, jadi bukti kompilasi dibaca dari artefak, bukan status keluar (`AGENTS.md` bagian 4). **Belum:** build web hanya lewat Launcher (CLI 8.5.3 tidak punya perintah ini), lalu unggah ke itch.io privat dan uji satu browser HP — tiga langkah terakhir milik pemilik proyek.
- **Selesai bila:** lint bersih, game kosong berjalan, dan build web berhasil dimainkan di browser desktop **dan** satu browser HP.
- **Alasan di awal:** risiko terbesar proyek ini adalah build web (Beta); jebakan di sini harus ketahuan sebelum ada konten.

### M1 — Token desain dan UI dasar

- [x] **M1.1** `design-token.json` dan `tools/gen_tokens.py` menghasilkan `ui/tokens.rpy`. → butuh M0.2 → selesai 2026-11-30: `tools/gen_tokens.py` menghasilkan `game/ui/tokens.rpy` 267 baris / 127 token; hasil generator **identik** dengan berkas yang ada di repo (0 selisih, mode `--check` = OK).
- [x] **M1.2** Menu utama, simpan/muat, pengaturan (kecepatan teks, volume terpisah, skip, ukuran teks). → selesai 2026-11-30: menu utama mengikuti rancangan `main-menu.html` (judul Merriweather kiri bawah, menu lurus kanan, 3 tombol FR-02); tema token diterapkan ke tombol, bilah, geser, kotak dialog, dan kartu slot simpan/muat (kertas berkas kasus); ukuran teks pemain dibuat sebagai keputusan A10 di `ARCHITECT.md` karena Ren'Py 8.5.3 tidak punya preferensi bawaan.
- [x] **M1.3** Layar peringatan konten dan `splashscreen`. → butuh M1.1 → selesai (disinkronkan 2026-12-18): `ui/screen_peringatan.rpy` (`screen peringatan_konten`) terpasang lewat `label splashscreen` di `script.rpy`; tombol Keluar (ke menu utama) dan Saya Mengerti & Lanjutkan tersedia. Verifikasi visual di Launcher tetap manual.
- [x] **M1.4** Ukuran target sentuh sesuai token. → selesai (disinkronkan 2026-12-18): `gui.rpy` memakai `TOKEN_PRIMITIVE_TOUCHTARGET_MIN` (48px) untuk tinggi tombol, jarak pilihan, bar, scrollbar, dan slider; hotspot minimum `TOKEN_COMPONENT_HOTSPOT_MIN_SIZE` (64px); tombol layar memakai `yminimum`/`ysize` 48px (kronologi masih menulis 48 langsung — dicatat di M1.5). Uji sentuh di HP tetap bagian M11.3.
- [ ] **M1.5** Periksa tidak ada warna atau ukuran yang ditulis langsung di luar token. → butuh M1.2–M1.4
- **Selesai bila:** UI dasar bisa dipakai dengan mouse dan sentuhan; peringatan konten tampil sebelum menu utama; tidak ada warna atau ukuran yang ditulis langsung di luar token.

### M2 — Mesin state

- [x] **M2.1** `tuning.rpy`, `state.rpy`, kelas `Meter`. → selesai 2026-12-01: `core/tuning.rpy` (angka dari ARCHITECT 6.3), `core/state.rpy` (`default` termasuk `ukuran_teks` yang dipindah dari `screens.rpy`), `Meter` di `core/meters.rpy`. Kelas `Meter` tanpa basis `(object)` agar ikut rollback (lihat `renpy/python.py`, `visit_ClassDef`, di SDK 8.5.3).
- [x] **M2.2** Logika meteran: `on_aksi_investigasi()`, `terapkan_penalti()`, `cek_ambang()`, `status_rasio`, `status_takut`, serta kebijakan blokir rollback untuk penalti. → butuh M2.1 → selesai 2026-12-01: `terapkan_penalti()` memanggil `renpy.block_rollback()`. Blokir rollback hanya bisa diuji di Launcher (lihat gerbang M2).
- [x] **M2.3** Registry bukti, `temukan_bukti()`, `punya_bukti()`. → butuh M2.1 → selesai 2026-12-01: `core/evidence.rpy`.
- [x] **M2.4** `bukti_cukup()` dan gerbang progres. → butuh M2.3 → selesai 2026-12-01: `core/gates.rpy`.
- [x] **M2.5** Registry ending dan `catat_ending()` dengan `persistent`. → butuh M2.1 → selesai 2026-12-01: `core/endings.rpy`; `catat_ending()` memanggil `renpy.save_persistent()`.
- [ ] **M2.6** (Usulan) Menu debug (hanya developer): loncat ke babak, beri semua bukti, set nilai meteran, picu ending tertentu.
- **Selesai bila:** semua fungsi lulus skenario uji lewat menu debug: nilai meteran berubah benar, ambang terdeteksi sekali, penalti tidak bisa dibatalkan lewat rollback, bukti tersimpan dan ikut save/load.
- **Tanpa UI.** Semua diuji lewat label debug.

### M3 — Investigasi dan berkas kasus

- [x] **M3.1** `core/investigation.rpy` dan `screen survei` (hotspot, area sentuh, kondisi tampil). → butuh M1.1, M2.1–M2.3 → selesai 2026-12-01: `def_hotspot()` dan `daftar_hotspot()` di `core/investigation.rpy`; `screen survei` di `ui/screen_survei.rpy` memakai `area` 1920×1080. Area sentuh dan tampilan di HP belum diuji.
- [x] **M3.2** Loop survei lokasi memanggil `on_aksi_investigasi()` (bukan menghitung ketakutan sendiri). → butuh M2.2, M3.1 → selesai 2026-12-01: `label investigasi_lokasi` di `core/investigation.rpy` memanggil `on_aksi_investigasi()` dan tidak menghitung ketakutan sendiri.
- [x] **M3.3** `screen berkas` (daftar bukti dan kesaksian). → butuh M2.3, M3.1 → selesai 2026-12-01: `ui/screen_berkas.rpy` menampilkan bukti yang sudah ditemukan lewat `daftar_berkas()`. Kesaksian belum ada sebagai jenis terpisah; saat ini hanya bukti.
- [x] **M3.4** Uji satu lokasi (dengan aset sementara): jelajahi, temukan bukti, baca di berkas, gerbang membuka area baru. → butuh M3.1–M3.3 → selesai (disinkronkan 2026-12-18): alur terpenuhi di kasus 1 — survei hotspot di lobi, bukti masuk `screen berkas`, gerbang progresif membuka lantai atas, ruang arsip, dan basement. Diuji headless saat M9 (riwayat uji di git log; berkas `uji_*.rpy` dihapus 2026-12-07). Uji sentuh HP tetap bagian M11.3.
- **Selesai bila:** satu lokasi uji (dengan aset sementara) bisa dijelajahi, bukti bisa ditemukan dan dibaca di berkas, gerbang membuka area baru, semua jalan di HP bisa disentuh.

### M4 — Meteran UI dan Tanya Lily

- [x] **M4.1** `screen meters` dua bar, **tanpa label nama dan ikon**, dibedakan warna dari token, posisi tetap. → butuh M1.1, M2.1 → selesai 2026-12-01: `ui/screen_meters.rpy`, dua bar `MeterBar` (BarValue hanya-baca; awalnya `FieldValue`, diganti karena bisa diseret pemain) — rasionalitas kiri, ketakutan kanan, isi berlawanan arah — warna isi dan jalur dari token meter, tanpa label nama dan ikon. Tampilan visual belum diuji di Launcher.
- [x] **M4.2** `core/firasat.rpy` dan `tanya_lily(lokasi)`: petunjuk samar berurutan; menambah ketakutan lewat API M2. → butuh M2.2, M3.1 → selesai 2026-12-01: `def_firasat()`, `firasat_selanjutnya()`, `firasat_pakai()`, `tanya_lily()`; ketakutan naik lewat `tambah_ketakutan()` di mesin meteran (R2).
- [x] **M4.3** Perilaku firasat saat `status_takut` tinggi (hanya membaca status). → butuh M4.2 → selesai 2026-12-01: `firasat_selanjutnya()` memakai `teks_samar` bila konten menyediakannya; hanya membaca `status_takut`.
- **Selesai bila:** bar bergerak sesuai nilai M2; kedua bar bisa dibedakan tanpa label; Tanya Lily tidak membocorkan jawaban dan perilakunya berubah saat ketakutan tinggi.

### M5 — Efek atmosferik

- [x] **M5.1** `core/fx.rpy`: lampu berkedip, getar layar, noise, dengung (channel `ambient`). → butuh M2.2 → selesai 2026-12-01: transform `fx_kedip_lampu`, `fx_getar_layar`, `fx_habis` (komposit kedip+getar), `fx_blackout` (Solid token, alpha puncak 0.85 — sebelumnya bernama "noise", diberi nama sesuai perilaku setelah tinjauan); fungsi `kedip_lampu()`, `getar_layar()`, `efek_habis()`, `mulai_dengung()`, `hentikan_dengung()`, `tampil_blackout()`, `sembunyikan_blackout()`; channel `ambient` terdaftar dengan mixer `sfx`. Transform visual belum diuji di Launcher.
- [x] **M5.2** Efek reaktif terhadap `status_rasio` dan `status_takut` (hanya membaca status). → butuh M2.2, M5.1 → selesai 2026-12-01: `cek_fx_ambang(status)` dipanggil dari `cek_ambang()` di mesin meteran (satu titik pemicu); layar overlay `fx_reaktif` hanya membaca `status_takut`/`status_rasio` (R2).
- [x] **M5.3** Pastikan efek berjalan mulus di build web dan HP. → butuh M5.1, M5.2 → terbuka: butuh build web (Launcher, manual) dan uji browser HP oleh pemilik.
- **Selesai bila:** efek berjalan mulus di build web dan HP, dan tidak ada efek yang menghitung ambang sendiri.

### M6 — Telepon/pesan koordinator

- [x] **M6.1** `core/comms.rpy`, `screen pesan`, `pesan()` dan `telepon()`. → butuh M1.1, M2.1 → selesai 2026-12-01: `catat_pesan()` (logika murni), `pesan()`, `telepon()` (indikator layar `panggilan`, tanpa sprite), `riwayat_terbalik()`; layar `pesan` = gelembung chat dari `riwayat_pesan` dengan viewport yang bisa digulir mouse/sentuh/keyboard. Visual belum diuji di Launcher.
- [x] **M6.2** Koordinator tanpa sprite, hanya teks dengan sebutan "Koordinator" (tanpa nama). → butuh M6.1 → selesai 2026-12-01: memakai karakter `koordinator` yang sudah ada (characters.rpy), tanpa karakter/nama baru; uji M6 memverifikasi `koordinator.name == "Koordinator"`.
- [ ] **M6.3** Uji: pesan dan panggilan tampil, tersimpan di `riwayat_pesan`, ikut save/load, nyaman di layar kecil. → butuh M6.2 → sebagian: pencatatan dan urutan riwayat lulus uji otomatis ("Semua uji M6 lulus."); `riwayat_pesan` adalah `default` jadi struktur save/rollback otomatis, tapi tampil di layar, save/load nyata, dan kenyamanan layar kecil masih perlu uji Launcher. Perbaikan tinjauan 2026-12-01: guard duplikat berurutan di `catat_pesan()` (save di tengah panggilan → load tidak lagi menduplikasi entri), kontrak pemanggilan `$` dari label didokumentasikan di header comms.rpy, label pengirim tanpa substitusi aktif lewat `nama_tampil()`/`label_percakapan()`. Uji tambahan untuk M6.3 (pemilik): simpan di tengah dialog panggilan → muat → riwayat tidak duplikat.
- **Selesai bila:** pesan dan panggilan bisa ditampilkan, tersimpan di `riwayat_pesan`, ikut save/load, dan nyaman di layar kecil.

### M7 — Analisis bukti

- [x] **M7.1** `core/deduction.rpy`, `screen analisis`, dan evaluasi terhadap `ANALISIS`. → butuh M2.1, M2.3, M3.3 → selesai 2026-12-01: `def_analisis()`, `mulai_analisis()`, `bukti_slot()`, `pilihan_lengkap()`, `evaluasi_analisis()` (murni logika), `proses_analisis()`; layar analisis: klik slot untuk aktifkan, klik bukti dari `daftar_berkas()` untuk isi slot aktif, `Simpulkan` aktif hanya bila lengkap. Struktur `ANALISIS` = slots/benar/sebagian (didokumentasikan di header deduction.rpy). Visual belum diuji di Launcher.
- [x] **M7.2** Hasil benar, sebagian benar, dan salah; salah memanggil `terapkan_penalti()`. → butuh M2.2, M7.1 → selesai 2026-12-01: salah → `terapkan_penalti()` (A8, block rollback lewat API mesin meteran); benar/sebagian tanpa penalti. Diuji otomatis: "Semua uji M7 lulus." (penalti terverifikasi: 100 → 100-RASIO_PENALTI_SALAH).
- [x] **M7.3** Opsi analisis menyempit saat `status_rasio` rendah (hanya membaca status). → butuh M7.1, M2.2 → selesai 2026-12-01: `opsi_analisis(opsi)` — opsi bertanda "~" disembunyikan saat `status_rasio` bukan "normal" (rendah maupun habis); hanya membaca status (R2). Catatan (2026-12-18): belum dipakai di konten kasus 1 — layar analisis tidak punya daftar opsi dan data kasus tidak memakai tanda "~".
- [x] **M7.4** Uji: ketiga hasil terpicu dengan benar dan penalti tercatat tepat sekali per kesalahan. → butuh M7.1–M7.3 → selesai (disinkronkan 2026-12-18): ketiga hasil dan penalti diuji `uji_m7`/`uji_analisis` saat M7 (riwayat di git log; berkas uji dihapus 2026-12-07). Uji manual jalur salah masih perlu di Launcher.
- **Selesai bila:** ketiga hasil terpicu dengan benar dan penalti tercatat tepat sekali per kesalahan.

### M8 — Penyelesaian, ending, laporan kasus

- [x] **M8.1** `selesaikan_kasus(pilihan)` dan alur tiga ending. → butuh M2.5, M6.1, M7.1 → selesai 2026-12-01: payload `{"kasus","cara"}`; `tentukan_ending()` murni dan `selesaikan_kasus()` mencatat `persistent.endings`, mengisi `laporan_terakhir`, lalu mengembalikan data laporan. `proses_analisis()` kini menyimpan simpulan ke `hasil_analisis` (celah M7→M8) dan tombol Simpulkan mengembalikan hasilnya ke konten.
- [x] **M8.2** Layar laporan kasus. → butuh M8.1 → selesai 2026-12-01: `ui/screen_laporan.rpy` menampilkan judul ending, temuan dari `daftar_berkas()`, keputusan, hasil, dan teks alasan; viewport bisa digulir. Tampilan visual belum diuji di Launcher.
- [x] **M8.3** Pemicu ending buruk dari meteran ekstrem (membaca status). → butuh M2.2, M8.1 → selesai 2026-12-01: `tentukan_ending()` memprioritaskan `status_rasio == "habis"` atau `status_takut == "penuh"` menjadi ending buruk dengan alasan `meter`; hanya membaca status (R2).
- [x] **M8.4** Uji: ketiga ending bisa dicapai lewat data uji, tercatat ke `persistent`, ditutup dengan laporan serta pesan koordinator. → butuh M8.1–M8.3 → selesai 2026-12-01: `core/uji_m8.rpy` menguji matriks analisis × pilihan, meteran ekstrem, pencatatan persistent, payload rusak, kemurnian `tentukan_ending()`, dan pesan koordinator lewat `catat_pesan()`. Uji logika lulus; tampilan layar, save/load, dan build web tetap uji Launcher.
- **Selesai bila:** ketiga ending bisa dicapai lewat data uji, tercatat ke `persistent`, dan ditutup dengan laporan serta pesan koordinator.

### M9 — Konten kasus 1

Urutan sub-langkah (satu per satu, tiap sub-langkah memakai hanya API inti):

- [x] **M9.1** `data.rpy` (bukti, hotspot, firasat, analisis kasus 1) → butuh M2.3, M2.4, M2.5, M4.2, M7.1 → selesai 2026-12-07: `cases/case01/data.rpy` kini memuat seluruh data kasus 1 — **4 lokasi** (lobi, lantai atas, ruang arsip, basement dengan gate progresif), **5 bukti** (`c01_keluhan_tamu`, `c01_kehilangan_2008`, `c01_arsip_hilang_2008`, `c01_denah_ruang_listrik`, `c01_konfirmasi_ruang_listrik`), **3 hotspot**, **3 firasat**, dan **1 analisis** dua simpulan (`def_analisis("c01", ...)`, PRD §7.5). Registry tetap tidak diubah saat runtime (AGENTS §6).
- [x] **M9.2** `b0_penugasan` (pesan/telepon koordinator) → butuh M6.1 → selesai 2026-12-01: `cases/case01/b0_penugasan.rpy` memanggil `pesan()` dari koordinator lalu reaksi singkat Zayn/Lily. `label start` sudah memanggil label ini.
- [x] **M9.3** `b1_briefing` (Suhendra) → butuh M9.1 → selesai 2026-12-01: `cases/case01/b1_briefing.rpy` memuat briefing Suhendra, pertanyaan prosedural Zayn, dan ketidaknyamanan Lily pada brosur/foto. Dialog belum memakai data kasus M9.1; latar sementara memakai `Solid` dari token. Setelah briefing alur kembali ke menu sampai M9.4 diisi.
- [x] **M9.4** `b2_lobi` (lobi dan lantai atas; wawancara) → butuh M3.1, M3.3, M9.1 → selesai 2026-12-06: `cases/case01/b2_lobi.rpy` memuat `c01_b2_lobi` (hotspot `buku_keluhan`, `penjaga`, `housekeeping`; dua bukti `c01_keluhan_tamu`, `c01_kehilangan_2008`; tiga firasat) dan `cases/case01/b2_lantai_atas.rpy` memuat `c01_b2_lantai_atas` dengan mekanik **branch choice** (`menu:`) — keputusan menggerakkan rasionalitas via `tambah_rasionalitas()` (metodis naik, terburu-buru turun), satu momen ketakutan atmosferik, tanpa bukti baru (rantai babak 2 lengkap di lobi). Pembukaan progresif 2026-12-06: lantai atas hanya muncul di papan setelah semua bukti lobi terkumpul (`semua_bukti_lokasi`). Tambahan 2026-12-02 (permintaan pemilik): papan navigasi utama `core/navigation.rpy` + `ui/screen_papan.rpy` menjadi layar setelah prolog; lobby dibuka dari papan dan tidak mengulang intro saat kembali. V2 2026-12-02: tampilan papan menjadi meja investigasi (polaroid lokasi, buku dua halaman, perkamen berkas, ponsel pesan, stempel progres, catatan tugas, denah); `PAPAN_PESAN` membuka layar pesan yang sudah ada, tanpa mekanik baru.
- [x] **M9.5** `b3_riset` → butuh M3.1, M3.3, M9.1 → selesai 2026-12-07: lokasi ketiga **Ruang Arsip** (`def_lokasi("c01_ruang_arsip", "Ruang Arsip", "c01_b3_riset", (960, 120), syarat=lambda: c01_lantai_atas_selesai)`); scene `cases/case01/b3_riset.rpy`. **Mekanik baru disetujui pemilik proyek 2026-12-07 (R5):** susun urutan kronologi — `core/kronologi.rpy` `evaluasi_kronologi(urutan, kunci)` (murni, teruji) + `ui/screen_kronologi.rpy`; kartu + kunci urutan + evaluasi di konten kasus; retry bila salah tanpa soft-lock; Keluar return tanpa bukti. Beda dari lobi (hotspot) & lantai atas (branch choice). **Meteran tidak dipakai.** 2 bukti (PRD §7.5, `c01_ruang_arsip`): `c01_arsip_hilang_2008`, `c01_denah_ruang_listrik`. Catatan keluhan / calon pembeli / rekaman influencer atmoserik, **tidak menjadi bukti**. Flag `c01_lantai_atas_selesai`, `c01_ruang_arsip_diperkenalkan`. Pembukaan progresif; **Gate Basement menyusul M9.6:** `semua_bukti_lokasi("c01_ruang_arsip")`. Uji `uji_kronologi` (`jalankan_uji_kronologi`, terdaftar `UJI_MILESTONE`); lint bersih. Belum verifikasi visual di Launcher.
- [x] **M9.6** `b4_basement` → butuh M3.1, M3.2, M9.1 → selesai 2026-12-07: lokasi keempat **Basement B1** (`def_lokasi("c01_basement", "Basement B1", "c01_b4_basement", (560, 120), syarat=lambda: semua_bukti_lokasi("c01_ruang_arsip") and hasil_analisis.get("c01") == "benar")`); scene `cases/case01/b4_basement.rpy`. **Mekanik gabungan disetujui pemilik proyek 2026-12-07** (berbeda dari lobi/lantai atas/arsip): (1) **senter/gelap** — senter menyinari satu pintu per saat; (2) **cocokkan denah** — pilih pintu yang TIDAK tercatat di denah resmi (`evaluasi_denah`, core/basement.rpy); (3) **matikan aliran listrik** — susun urutan memutus panel (`evaluasi_urutan_listrik`). Rendering `ui/screen_basement.rpy` (`ruang_bawah_denah`, `ruang_bawah_listrik`); evaluasi murni pemilik tunggal di `core/basement.rpy`. Urutan listrik salah → gangguan (`tambah_ketakutan(TAKUT_BASEMENT_LISTRIK_SALAH)` + `kedip_lampu`/`getar_layar`) lalu retry tanpa soft-lock; momen gelap `TAKUT_BASEMENT_GELAP` dipanen sekali (flag `c01_basement_diperkenalkan`). 1 bukti konfirmasi jangkar `c01_konfirmasi_ruang_listrik` (PRD §7.5); flag `c01_basement_selesai` (cadangan gerbang M9.8). Uji `uji_basement` (`jalankan_uji_basement`, terdaftar `UJI_MILESTONE`); lint bersih; `uji_semua` Total gagal 0. Belum verifikasi visual di Launcher. **Gate 2026-12-07 (pemilik):** basement/area4 hanya terbuka ketika kesimpulan `benar`, syaratnya bukan hanya menyelesaikan area 3; tanpa deadlock; konflik canon PRD §7.4 (basement 4 sebelum analisis 5) perlu keputusan pemilik. Regressi `uji_basement` gate. (**Diselesaikan 2026-12-07:** pemilik memutuskan PRD yang disesuaikan — analisis bukti menjadi babak 4 dan basement babak 5, `PRD.md` rev 0.8.)
- [x] **M9.7** `b5_analisis` → butuh M7.1, M9.1 → **ditutup 2026-12-07 dengan keputusan pemilik proyek: "tercakup oleh papan", tanpa file scene baru.** Babak analisis kasus 1 sudah hidup dan teruji sebagai **layar papan**: `core/navigation.rpy` (`PAPAN_ANALISIS`) → `ui/screen_analisis.rpy` (M7) → registry `def_analisis("c01", ...)` di `cases/case01/data.rpy` (dua simpulan, dinilai `proses_analisis()`, tersimpan di `hasil_analisis["c01"]`). Tidak dibuat `cases/case01/b5_analisis.rpy` karena scene naratif terpisah akan menuntut kaitan kasus-spesifik dari `core/navigation` ke konten kasus (melanggar batas inti↔konten, ARCHITECT §4). **Konsekuensi urutan main:** karena gate basement (M9.6) menuntut kesimpulan `benar`, alur nyata menjadi arsip → analisis di papan → basement, bukan arsip → basement → analisis seperti PRD §7.4; konflik canon ini **diselesaikan 2026-12-07 dengan menyesuaikan `PRD.md` §7.4** (rev PRD 0.8: analisis bukti = babak 4, basement = babak 5), karena game sudah rampung dan urutan implementasi yang dipakai.
- [x] **M9.8** `b6_penyelesaian` → butuh M8.1, M9.1 → selesai 2026-12-07: `cases/case01/b6_penyelesaian.rpy` (`label c01_b6_penyelesaian`). **Pemicu otomatis (permintaan pemilik 2026-12-07):** setelah area 4 selesai, cerita **langsung melanjutkan** — tidak kembali ke papan. `c01_b4_basement` mendapat guard `if c01_basement_selesai: jump .selesai`, dan `.selesai` memanggil `c01_b6_penyelesaian` bila `c01_basement_selesai and not c01_kasus_selesai` (sekali saja; flag `c01_kasus_selesai` di `state.rpy`). **Isi scene:** percakapan dengan **Suhendra** lagi (NPC tanpa sprite; pola `pembicara` + `with dissolve`, non-pembicara `*_pudar`), **Zayn menyampaikan laporan + kesimpulan** hasil penelusuran (gangguan sejak 2008, orang hilang ±2008 tak pernah jelas, ruang listrik diakali di luar denah, kronologi arsip 2008→2013, konfirmasi basement), lalu simpulan dirender dari `hasil_analisis.get("c01")` apa adanya (`benar`/`sebagian`/`salah`/kosong). **Pilihan yang mempengaruhi ending** (`menu:` + caption sebagai menuitem pertama — bentuk terverifikasi): `"pemakaman"` / `"pengusiran"` / `"tutup"`; `$ laporan = selesaikan_kasus({"kasus": "c01", "cara": cara})` lalu `call screen laporan`. **Ending** `def_ending("c01_baik"/"c01_netral"/"c01_buruk")` terdaftar di konten (PRD §7.6; id stabil): `benar+pemakaman → c01_baik`; `benar+pengusiran` atau `sebagian → c01_netral`; `salah` / `tutup` / meteran ekstrem / simpulan kosong `→ c01_buruk`. Canon dijaga: pelaku tak diketahui, identitas korban tak ditelusuri, cara jasad sampai di ruang listrik tak dijelaskan; jasad ditangani tertahan dan hormat. Uji `uji_penyelesaian` (`jalankan_uji_penyelesaian`, terdaftar `UJI_MILESTONE`) memeriksa registrasi ending, pemetaan `hasil_analisis × cara → ending + alasan`, `persistent.endings`, `laporan_terakhir`, `teks_koordinator`, `label_cara`. `lint` bersih; `uji_semua` Total gagal 0. Penutup kasus + pesan pencairan koordinator menyusul M9.9. Belum verifikasi visual di Launcher.
- [x] **M9.9** `b7_penutup` (laporan kasus dan pencairan bayaran) → butuh M6.1, M8.1, M8.2 → selesai 2026-12-07: `cases/case01/b7_penutup.rpy` (`c01_b7_percakapan` isi + `c01_b7_penutup` pembungkus). Dipanggil dari `c01_b6_penyelesaian` setelah `call screen laporan`. **Permintaan pemilik 2026-12-07:** layar hitam yang sama seperti prolog (`Solid(TOKEN_PRIMITIVE_COLOR_INK__950)`), **tanpa sprite, hanya dialog** — percakapan telepon antara **koordinator** dengan Zayn dan Lily. Cabang penutup mengikuti `laporan_terakhir["ending"]` (`c01_baik`/`c01_netral`/`c01_buruk` + fallback bila laporan kosong): status pencairan berbeda, tanpa angka nominal; tetap tidak menjawab pelaku/identitas korban/cara jasad berada di ruang listrik. Koordinator tetap tanpa nama dan tanpa sprite. Setelah percakapan → `renpy.full_restart()` → **kembali ke menu utama**. **API baru `core/comms.rpy`:** `mulai_panggilan`/`akhiri_panggilan`/`bicara_telepon` (indikator `screen panggilan` ditahan sekali per percakapan, tidak berkedip seperti `telepon()` per kalimat). Uji `uji_penutup` (`jalankan_uji_penutup`, terdaftar `UJI_MILESTONE`); `lint` bersih; `uji_semua` Total gagal 0; uji runtime percakapan tanpa `errors.txt`. Belum verifikasi visual di Launcher.
- **Selesai bila:** kasus bisa dimainkan dari penugasan sampai penutup menuju masing-masing dari 3 ending, tanpa satu pun fungsi atau layar baru di `cases/`, dengan aset sementara.
  - **Status 2026-12-07: terpenuhi.** Semua butir M9.1–M9.9 tertutup (M9.7 ditutup sebagai "tercakup oleh papan" atas keputusan pemilik). Uji runtime headless menjalankan alur `b6_penyelesaian` → `screen laporan` → `b7_percakapan` untuk **ketiga** pilihan (pemakaman → `c01_baik`, pengusiran → `c01_netral`, tutup kasus → `c01_buruk`) dan semuanya lolos tanpa `errors.txt`; `lint` bersih; `uji_semua` Total gagal 0. Tidak ada fungsi/layar baru di `cases/` (yang ditambahkan hanya konten label + pemanggilan API inti). Verifikasi visual di Launcher/HP (fade, jendela dialog tanpa jeda, layar hitam penutup, pendaratan di menu utama) masih manual dan tetap menjadi langkah pemilik.
  - **Berkas uji internal dihapus 2026-12-07 (permintaan pemilik).** Seluruh `game/core/uji_*.rpy` (kerangka `uji_kerangka.rpy`, `uji_m2`…`uji_m8`, `uji_kronologi`, `uji_analisis`, `uji_basement`, `uji_penyelesaian`, `uji_penutup`) beserta `.rpyc`-nya dihapus, sehingga registry `UJI_MILESTONE` dan label `uji_semua` tidak ada lagi. Penyebutan `uji_*`/`uji_semua` di butir-butir milestone di atas adalah **catatan riwayat** (pengujian itu benar-benar dijalankan saat itu dan masih ada di git log), bukan perintah yang bisa dijalankan sekarang. Pengujian setelah ini manual: `lint` + jalur yang diubah di Launcher/HP.
- **Jika muncul kebutuhan mekanik baru:** hentikan, ajukan permintaan perubahan ke milestone pemilik (R5).

### M10 — Aset dan audio final

- [ ] **M10.1** Ganti aset sementara dengan aset final (WebP, ukuran akhir) dari proses kurasi dan suntingan manual. → Catatan 2026-12-19: kasus 2 sudah ada, tetapi latar (`bg_c02_*`) dan sprite NPC (Basuki, Ibu Sari, Kang Rudi) belum dibuat; adegan kasus 2 masih memakai `Solid` token dan NPC tanpa sprite. Butir ini belum selesai.
- [ ] **M10.2** Catat sumber semua aset (lihat `GOVERNANCE.md` bagian 8). → butuh M10.1 → Catatan 2026-12-19: audio kasus 2 sudah tercatat di `assets-src/ASET-SUMBER.md`; latar/sprite menyusul saat dibuat.
- [ ] **M10.3** Audio final dan penataan channel. → Catatan 2026-12-19: audio kasus 2 dibuat sendiri (Ogg Vorbis mono 22.050 Hz): ambient `amb_malam_kampung.ogg`, `amb_rumah_malam.ogg`, `amb_kebun_malam.ogg` (satu per lokasi) dan SFX `sfx_ketukan_kaca.ogg`, `sfx_gali_tanah.ogg`, `sfx_pintu_ketuk.ogg`. Memakai channel `sound`/`ambient` yang sudah ada di `core/fx.rpy` lewat `putar_suara()`/`mulai_dengung()`. Belum didengarkan di Launcher; audio kasus 1 dan 2 masih berstatus "belum dicatat lisensinya" (menunggu keputusan pemilik).
- [ ] **M10.4** Atur `progressive_download.txt` (Usulan: matikan progressive download untuk gambar).
- [ ] **M10.5** Periksa: tidak ada aset sementara tersisa; semua aset tercatat sumbernya; bobot build tetap ringan dan di bawah batas file platform. → butuh M10.1–M10.4
- **Selesai bila:** tidak ada aset sementara tersisa; semua aset tercatat sumbernya; bobot build tetap ringan dan di bawah batas file platform.

### M11 — Penyeimbangan dan QA web

- [ ] **M11.1** Tuning angka di `tuning.rpy` lewat playtest, **tanpa mengubah logika**.
- [ ] **M11.2** Uji jalur lengkap ke 3 ending, simpan/muat di tengah layar investigasi, rollback terhadap penalti.
- [ ] **M11.3** Uji di Chrome desktop, Firefox, dan setidaknya satu browser HP.
- [ ] **M11.4** Playtest tertutup lewat halaman itch.io privat atau terbatas.
- [ ] **M11.5** Tutup masalah blocker yang ditemukan. → butuh M11.1–M11.4
- **Selesai bila:** tidak ada kegagalan jalur utama, meteran terasa adil menurut penguji, dan masalah blocker sudah ditutup.

### M12 — Rilis MVP

- [ ] **M12.1** Gerbang publikasi (bagian 7) lulus.
- [ ] **M12.2** Build web final, unggah ke itch.io dengan pelabelan konten dan pengungkapan aset generatif. → butuh M12.1
- [ ] **M12.3** Changelog dan versi. → butuh M12.2
- [ ] **M12.4** Perbarui dokumen untuk mencerminkan keadaan rilis. → butuh M12.3
- **Selesai bila:** MVP bisa dimainkan publik di browser PC dan HP.

---

## 7. Gerbang Publikasi Repositori

Bukan bagian dari urutan kode, tetapi **harus lulus sebelum repositori dipublikasikan sebagai open source** dan sebelum M12.

- [ ] Lisensi ditetapkan untuk kode, cerita, dan aset (`GOVERNANCE.md` bagian 9)
- [ ] Nama dan kontak maintainer
- [ ] Kanal pelaporan (kode etik dan keamanan)
- [ ] Dokumen kode etik diadopsi
- [ ] Mekanisme asal-usul kontribusi (Usulan: DCO)
- [ ] Platform hosting repositori dipilih
- [ ] Kebijakan aset generatif final, setelah memeriksa aturan platform rilis
- [ ] Semua aset punya catatan sumber dan lisensi yang jelas

## 8. Jalur Paralel (Tanpa Menyentuh `core/`)

| Jalur | Mulai | Catatan |
|---|---|---|
| Penulisan naskah kasus 1 | Sejak M0 | Ditulis sebagai teks; dimasukkan ke skrip hanya di M9 |
| Panduan gaya visual | Sejak M0 | Palet, pencahayaan, sudut kamera; dipakai di M10 |
| Produksi dan kurasi aset | Setelah panduan gaya selesai | Simpan di `assets-src/`; aset sementara dipakai sampai M10 |
| Keputusan produk (audio, warna meteran, koordinator, latar waktu) | Selesai | Semua sudah diputuskan di `PRD.md` v0.7 bagian 15 |
| Pilihan font final (lisensi dan ketersediaan) | Sebelum M10 | Font di `design-token.json` (Inter, Merriweather, JetBrains Mono) masih asumsi sebagai **pilihan final**; ketiga berkas sudah ada di `game/font/` dengan licen **SIL OFL 1.1** dan catatan sumber di `assets-src/ASET-SUMBER.md` (hash cocok, tidak disunting). Sisa: keputusan final + atribusi OFL yang wajib ikut saat rilis (lihat `MILESTONES.md` bagian 8 dan catatan OFL di berkas itu) |
| Dokumentasi dan tata kelola | Sepanjang jalan | Perbarui dokumen saat perilaku berubah |
| Lembar rujukan karakter (Zayn & Lithia) | Selesai sebagai acuan | Dua lembar turnaround ada di `assets-src/` (941×1672, hash tercatat di `assets-src/ASET-SUMBER.md`). **Bukan** sprite siap-pakai: sprite per-ekspresi dibuat di M10. Kolom asal/alat/lisensi/sunting di berkas catatan masih kosong — berkasnya belum di-commit sampai itu terisi. |
| Materi merek baru yang terbaca dari lembar rujukan | Perlu keputusan pemilik | **Logo IHM** (ikon mata + tulisan), **tagline** "Menyelidiki, Memahami, Mengungkap.", dan **rancangan seragam** (papan nama, kartu ID, patch bendera di bahu) belum ada di `PRD.md`/`PRODUCT.md`/`design-token.json`. Belum dipakai di layar mana pun; menambahkannya ke dokumen merek adalah keputusan pemilik proyek, dan kalau masuk UI mungkin butuh token sendiri. |

## 9. Pasca-MVP

Tidak masuk urutan di atas. Dikerjakan setelah M12, dan kembali memakai aturan bagian 2.

- Galeri ending (FR-15)
- Kasus 2 sudah diimplementasikan 2026-12-19 (lihat `ARCHITECT.md` §7.13; latar dan sprite menunggu M10); Kasus 3 dst (folder kasus baru; mesin inti tetap)
- Benang merah antar-kasus
- Voice acting
- Build native (PC, Android) bila diperlukan

## 10. Pemeriksaan Tumpang-Tindih (Saat Menambah Pekerjaan)

Sebelum memulai pekerjaan baru, tanyakan:

1. Apakah kemampuan ini sudah ada di tabel bagian 4? Jika ya, ubah di pemiliknya, jangan dibuat ulang.
2. Apakah ada fungsi di bagian 5 yang sudah melakukan ini? Jika ya, pakai itu.
3. Apakah pekerjaan ini menghitung sesuatu yang sudah dihitung di tempat lain (ambang, penalti, kondisi gerbang)? Jika ya, baca hasilnya, jangan hitung ulang.
4. Apakah pekerjaan ini menaruh mekanik di `cases/`? Jika ya, pindahkan ke modul inti lewat milestone pemiliknya.

## 11. Riwayat Revisi

| Versi | Tanggal | Catatan |
|---|---|---|
| 0.1 | 2026-11-29 | Draf awal: urutan pengerjaan berbasis dependensi, tanpa tanggal |
| 0.2 | 2026-11-29 | Selaraskan dengan keputusan `PRD.md` v0.6: rujukan versi, koordinator tanpa nama, daftar keputusan terbuka diganti (sisa: pilihan font) |
| 0.3 | 2026-11-29 | Bagian 6: setiap milestone dipecah menjadi task kecil bernomor `M<n>.<urutan>` (total 4+5+5+6+4+3+3+3+4+9+5+5+4 task), dengan ketergantungan antar-task eksplisit; gerbang tetap per milestone (R7) |
| 0.4 | 2026-11-30 | D0: keempat task sinkronisasi dokumen dikerjakan dan dicentang — judul bagian 5 diubah dari (Usulan) menjadi (dibekukan) setelah kontrak disalin ke `ARCHITECT.md` §7.10; header "Merujuk ke" dan baris bagian 8 diselaraskan dengan versi nyata (PRD v0.7, ARCHITECT v0.4, GOVERNANCE v0.4, AGENTS v0.3); baris font di bagian 8 mencatat tiga berkas font sudah ada di `game/font/` tanpa catatan lisensi/sumber |