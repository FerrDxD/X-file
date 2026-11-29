# MILESTONES — Berkas Mistis

| | |
|---|---|
| **Proyek** | Berkas Mistis |
| **Jenis dokumen** | Urutan pengerjaan (tanpa tanggal dan tanpa estimasi waktu) |
| **Merujuk ke** | `PRD.md` v0.6, `ARCHITECT.md` v0.1, `GOVERNANCE.md` v0.1, `AGENTS.md` v0.1 |
| **Status** | Draf 0.2 |
| **Tanggal** | 2026-11-29 |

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

## 5. Kontrak Antarmuka Inti (Usulan)

Fungsi dan data publik yang boleh dipakai milestone lain. **Dibekukan sebelum konsumennya mulai (R4).** Nama di tabel ini perlu disalin ke `ARCHITECT.md` saat sinkronisasi dokumen (D0).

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

### D0 — Sinkronisasi dokumen
- [ ] Perbarui `PRD.md` ke versi berikutnya dengan keputusan dari `ARCHITECT.md`, `AGENTS.md`, `GOVERNANCE.md`, dan dokumen ini.
- [ ] Perbaiki rujukan nama berkas keempat di `PRD.md` bagian 16 menjadi `GOVERNANCE.md`.
- [ ] Salin kontrak antarmuka (bagian 5) ke `ARCHITECT.md`.
- [ ] Pastikan tidak ada pertentangan antar-dokumen (aturan prioritas: PRD → ARCHITECT → AGENTS).
- **Selesai bila:** semua dokumen konsisten dan versinya naik.

### M0 — Fondasi proyek dan pipeline web
- [ ] Inisialisasi proyek Ren'Py dengan versi yang dikunci.
- [ ] Buat struktur folder sesuai `ARCHITECT.md` bagian 4 dan `.gitignore`.
- [ ] `characters.rpy` (Zayn, Lily, sebutan "Koordinator" tanpa nama, dan NPC).
- [ ] Build web kosong berhasil dan terunggah ke halaman itch.io privat.
- **Selesai bila:** lint bersih, game kosong berjalan, dan build web berhasil dimainkan di browser desktop **dan** satu browser HP.
- **Alasan di awal:** risiko terbesar proyek ini adalah build web (Beta); jebakan di sini harus ketahuan sebelum ada konten.

### M1 — Token desain dan UI dasar
- [ ] `design-token.json` dan `tools/gen_tokens.py` menghasilkan `ui/tokens.rpy`.
- [ ] Menu utama, simpan/muat, pengaturan (kecepatan teks, volume terpisah, skip, ukuran teks).
- [ ] Layar peringatan konten dan `splashscreen`.
- [ ] Ukuran target sentuh sesuai token.
- **Selesai bila:** UI dasar bisa dipakai dengan mouse dan sentuhan; peringatan konten tampil sebelum menu utama; tidak ada warna atau ukuran yang ditulis langsung di luar token.

### M2 — Mesin state
- [ ] `tuning.rpy`, `state.rpy`, kelas `Meter`.
- [ ] Logika meteran: `on_aksi_investigasi()`, `terapkan_penalti()`, `cek_ambang()`, `status_rasio`, `status_takut`, serta kebijakan blokir rollback untuk penalti.
- [ ] Registry bukti, `temukan_bukti()`, `punya_bukti()`.
- [ ] `bukti_cukup()` dan gerbang progres.
- [ ] Registry ending dan `catat_ending()` dengan `persistent`.
- **Selesai bila:** semua fungsi lulus skenario uji lewat menu debug: nilai meteran berubah benar, ambang terdeteksi sekali, penalti tidak bisa dibatalkan lewat rollback, bukti tersimpan dan ikut save/load.
- **Tanpa UI.** Semua diuji lewat label debug.

### M3 — Investigasi dan berkas kasus
- [ ] `core/investigation.rpy` dan `screen survei` (hotspot, area sentuh, kondisi tampil).
- [ ] Loop survei lokasi memanggil `on_aksi_investigasi()` (bukan menghitung ketakutan sendiri).
- [ ] `screen berkas` (daftar bukti dan kesaksian).
- **Selesai bila:** satu lokasi uji (dengan aset sementara) bisa dijelajahi, bukti bisa ditemukan dan dibaca di berkas, gerbang membuka area baru, semua jalan di HP bisa disentuh.

### M4 — Meteran UI dan Tanya Lily
- [ ] `screen meters` dua bar, **tanpa label nama dan ikon**, dibedakan warna dari token, posisi tetap.
- [ ] `core/firasat.rpy` dan `tanya_lily(lokasi)`: petunjuk samar berurutan; menambah ketakutan lewat API M2.
- [ ] Perilaku firasat saat `status_takut` tinggi (hanya membaca status).
- **Selesai bila:** bar bergerak sesuai nilai M2; kedua bar bisa dibedakan tanpa label; Tanya Lily tidak membocorkan jawaban dan perilakunya berubah saat ketakutan tinggi.

### M5 — Efek atmosferik
- [ ] `core/fx.rpy`: lampu berkedip, getar layar, noise, dengung (channel `ambient`).
- [ ] Efek reaktif terhadap `status_rasio` dan `status_takut` (hanya membaca status).
- **Selesai bila:** efek berjalan mulus di build web dan HP, dan tidak ada efek yang menghitung ambang sendiri.

### M6 — Telepon/pesan koordinator
- [ ] `core/comms.rpy`, `screen pesan`, `pesan()` dan `telepon()`.
- [ ] Koordinator tanpa sprite, hanya teks dengan sebutan "Koordinator" (tanpa nama).
- **Selesai bila:** pesan dan panggilan bisa ditampilkan, tersimpan di `riwayat_pesan`, ikut save/load, dan nyaman di layar kecil.

### M7 — Analisis bukti
- [ ] `core/deduction.rpy`, `screen analisis`, dan evaluasi terhadap `ANALISIS`.
- [ ] Hasil benar, sebagian benar, dan salah; salah memanggil `terapkan_penalti()`.
- [ ] Opsi analisis menyempit saat `status_rasio` rendah (hanya membaca status).
- **Selesai bila:** ketiga hasil terpicu dengan benar dan penalti tercatat tepat sekali per kesalahan.

### M8 — Penyelesaian, ending, laporan kasus
- [ ] `selesaikan_kasus(pilihan)` dan alur tiga ending.
- [ ] Layar laporan kasus.
- [ ] Pemicu ending buruk dari meteran ekstrem (membaca status).
- **Selesai bila:** ketiga ending bisa dicapai lewat data uji, tercatat ke `persistent`, dan ditutup dengan laporan serta pesan koordinator.

### M9 — Konten kasus 1
Urutan sub-langkah (satu per satu, tiap sub-langkah memakai hanya API inti):

- [ ] `data.rpy` (bukti, hotspot, firasat, analisis kasus 1)
- [ ] `b0_penugasan` (pesan/telepon koordinator)
- [ ] `b1_briefing` (Suhendra)
- [ ] `b2_lobi` (lobi dan lantai atas; wawancara)
- [ ] `b3_riset`
- [ ] `b4_basement`
- [ ] `b5_analisis`
- [ ] `b6_penyelesaian`
- [ ] `b7_penutup` (laporan kasus dan pencairan bayaran)
- **Selesai bila:** kasus bisa dimainkan dari penugasan sampai penutup menuju masing-masing dari 3 ending, tanpa satu pun fungsi atau layar baru di `cases/`, dengan aset sementara.
- **Jika muncul kebutuhan mekanik baru:** hentikan, ajukan permintaan perubahan ke milestone pemilik (R5).

### M10 — Aset dan audio final
- [ ] Ganti aset sementara dengan aset final (WebP, ukuran akhir) dari proses kurasi dan suntingan manual.
- [ ] Catat sumber semua aset (lihat `GOVERNANCE.md` bagian 8).
- [ ] Audio final dan penataan channel.
- [ ] Atur `progressive_download.txt` (Usulan: matikan progressive download untuk gambar).
- **Selesai bila:** tidak ada aset sementara tersisa; semua aset tercatat sumbernya; bobot build tetap ringan dan di bawah batas file platform.

### M11 — Penyeimbangan dan QA web
- [ ] Tuning angka di `tuning.rpy` lewat playtest, **tanpa mengubah logika**.
- [ ] Uji jalur lengkap ke 3 ending, simpan/muat di tengah layar investigasi, rollback terhadap penalti.
- [ ] Uji di Chrome desktop, Firefox, dan setidaknya satu browser HP.
- [ ] Playtest tertutup lewat halaman itch.io privat atau terbatas.
- **Selesai bila:** tidak ada kegagalan jalur utama, meteran terasa adil menurut penguji, dan masalah blocker sudah ditutup.

### M12 — Rilis MVP
- [ ] Gerbang publikasi (bagian 7) lulus.
- [ ] Build web final, unggah ke itch.io dengan pelabelan konten dan pengungkapan aset generatif.
- [ ] Changelog dan versi.
- [ ] Perbarui dokumen untuk mencerminkan keadaan rilis.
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
| Keputusan produk (audio, warna meteran, koordinator, latar waktu) | Selesai | Semua sudah diputuskan di `PRD.md` v0.6 bagian 15 |
| Pilihan font final (lisensi dan ketersediaan) | Sebelum M10 | Font di `design-token.json` (Inter, Merriweather, JetBrains Mono) masih asumsi |
| Dokumentasi dan tata kelola | Sepanjang jalan | Perbarui dokumen saat perilaku berubah |

## 9. Pasca-MVP

Tidak masuk urutan di atas. Dikerjakan setelah M12, dan kembali memakai aturan bagian 2.

- Galeri ending (FR-15)
- Kasus 2 dan 3 (folder kasus baru; mesin inti tetap)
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
