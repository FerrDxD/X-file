# AGENTS.md — Berkas Mistis

Panduan untuk **agen AI apa pun** (asisten kode, agen otomatis, alat bantu penulisan) dan **kontributor manusia** yang bekerja di repositori ini. Dokumen ini sengaja tidak bergantung pada produk atau vendor tertentu.

> Beberapa alat membaca nama file panduan yang berbeda. Jika perlu, buat file pendek yang hanya menunjuk ke `AGENTS.md` ini, jangan menyalin isinya, supaya tetap ada satu sumber kebenaran.

| | |
|---|---|
| **Proyek** | Berkas Mistis |
| **Status** | Draf 0.5 |
| **Tanggal** | 2026-11-30 |

---

## 1. Ringkasan Proyek

**Berkas Mistis** adalah visual novel horor investigasi berbahasa Indonesia, dibuat dengan **Ren'Py**. Pemain memerankan Zayn Pagani, staf lembaga swasta **Investigasi Hal Mistis (IHM)**, yang menyelidiki gangguan supranatural bersama rekannya, Lily. Target MVP: satu kasus lengkap, dimainkan di **browser (HTML5) lewat itch.io**.

Proyek ini **open source**. Kontribusi dari luar diharapkan, jadi aturan di dokumen ini berlaku sama untuk semua.

## 2. Baca Dulu (Urutan)

| Urutan | Dokumen | Isi |
|---|---|---|
| 1 | `PRD.md` | Apa yang dibuat dan kenapa; keputusan produk; daftar pertanyaan terbuka |
| 2 | `ARCHITECT.md` | Struktur proyek, modul, pola kode, batasan web |
| 3 | `GOVERNANCE.md` | Cara pengambilan keputusan, peran, kontribusi, kebijakan konten dan aset |
| 4 | `MILESTONES.md` | Tahapan dan prioritas saat ini |
| 5 | `DESIGN.md` | Sistem desain dan token tampilan; turunan dari `design-token.json`, bukan sumber keputusan |
| 6 | `design-token.json` | Token desain UI (warna, tipografi, jarak) |

Berkas `design-token.json`, `PRODUCT.md`, dan `LICENSE` berada di **akar repositori**, bukan di `docs/`. Rujukan dengan nama pendek di dokumen `docs/` menunjuk berkas di direktori yang sama.

**Aturan prioritas jika dokumen bertentangan:** `PRD.md` (keputusan produk) → `ARCHITECT.md` (keputusan teknis) → dokumen ini (cara kerja). Jika ada pertentangan nyata, **jangan memilih sendiri**: laporkan ke pemilik proyek (lihat bagian 11).

## 3. Prinsip Kerja

1. **Keputusan produk milik pemilik proyek.** Agen tidak mengubah premis, karakter, lingkup, atau canon tanpa persetujuan eksplisit.
2. **Tandai, jangan mengarang.** Jika sebuah hal belum diputuskan (lihat `PRD.md` bagian 15), jangan menjadikannya fakta. Tulis sebagai **(Usulan)** atau ajukan pertanyaan.
3. **Perubahan kecil dan terfokus.** Satu perubahan, satu tujuan. Hindari refactor besar yang tidak diminta.
4. **Hormati struktur yang ada.** Ikuti pola di `ARCHITECT.md`; jangan menciptakan arsitektur baru tanpa diskusi.
5. **Jujur soal batas.** Jika tidak yakin atau tidak bisa memverifikasi sesuatu (misalnya perilaku build web), katakan apa adanya dan tandai untuk diuji.
6. **Jejak yang bisa diperiksa.** Jelaskan apa yang diubah dan kenapa; catat sumber aset dan referensi.

## 4. Setup dan Perintah

**Prasyarat:** Ren'Py SDK **8.5.3** — versi **dikunci** (keputusan A9, `ARCHITECT.md` bagian 13 butir 1; SDK 8.5.3 milik pemilik proyek, di luar repositori). Python hanya yang dibundel Ren'Py untuk build game, dan Python 3 biasa untuk skrip di `tools/`.

| Tujuan | Perintah / Cara |
|---|---|
| Jalankan game (dev) | Buka proyek di Ren'Py Launcher, atau `renpy.sh <folder-proyek>` (sesuaikan nama skrip peluncur dengan OS) |
| Lint | `renpy.sh <folder-proyek> lint` (di Windows: `renpy.exe <folder-proyek> lint` — terverifikasi pada SDK 8.5.3, keluaran lint ditulis ke `log.txt`) |
| Hasilkan token UI | `python tools/gen_tokens.py` (membaca `design-token.json`, menulis `game/ui/tokens.rpy`) |
| Build web | Di Launcher: **Web (Beta) → Build Web Application**, lalu unggah `web.zip` |
| Kompilasi cepat | `renpy.exe <folder-proyek> --compile` (terverifikasi pada SDK 8.5.3) |

> Verifikasi perintah di versi Ren'Py yang dipakai; opsi baris perintah bisa berubah antarversi.
>
> Terverifikasi pada SDK 8.5.3 (2026-11-30): baris perintah `renpy.exe` hanya mengenal `lint` dan `--compile`. **Build web tidak tersedia lewat baris perintah** — hanya lewat Launcher. Jadi agen atau otomasi bisa menjalankan lint dan `--compile`, tetapi build web tetap langkah manual pemilik proyek.
>
> Catatan `--compile` di mesin **tanpa layar** (headless): kompilasi **berhasil** — bytecode `*.rpyc` diperbarui dan tidak ada `errors.txt` atau `traceback.txt`. Tetapi prosesnya lalu mencoba menyalakan renderer dan **menggantung**, karena SDL tak punya OpenGL di lingkungan ini (`log.txt` mencatat kegagalan gl2/angle2/gles2). Karena itu bukti "kompilasi lolos" dibaca dari artefak (`*.rpyc` baru + ketiadaan `errors.txt`), **bukan** dari status keluar proses. `lint` tidak punya masalah ini: prosesnya keluar normal.

## 5. Struktur dan "Taruh di Mana"

Ringkasan; detail ada di `ARCHITECT.md` bagian 4.

| Jenis perubahan | Lokasi |
|---|---|
| Mesin inti (meteran, bukti, hotspot, analisis, pesan) | `game/core/` |
| Cerita dan data kasus | `game/cases/caseNN/` |
| Layar dan UI | `game/ui/`, `game/screens.rpy` |
| Karakter | `game/characters.rpy` |
| Angka penyeimbang | `game/core/tuning.rpy` (satu tempat saja) |
| Aset siap-build (WebP, ukuran akhir) | `game/images/`, `game/audio/` |
| Aset mentah dan hasil generatif | `assets-src/` (di luar `game/`, tidak ikut build) |
| Dokumentasi | `docs/` dan berkas dokumen di akar |
| Skrip bantu | `tools/` |

**Kasus baru** = folder baru di `game/cases/` + data kasus. Mesin inti seharusnya tidak perlu diubah.

## 6. Konvensi Kode (Ren'Py)

- Indentasi **4 spasi**. Tanpa tab.
- **State yang berubah wajib `default`** agar ikut save dan rollback.
- **Konstanta definisi** (`BUKTI`, `HOTSPOT`, `FIRASAT`, `ANALISIS`, `ENDINGS`) **tidak boleh diubah saat runtime**.
- **ID yang sudah dirilis tidak boleh diganti nama** (ID bukti, hotspot, ending, flag). Menambah boleh; mengganti merusak save lama.
- Penamaan: label `c01_b2_lobi`, bukti `c01_keluhan_tamu`, flag `c01_...`. Selengkapnya di `ARCHITECT.md` bagian 4.
- Semua angka penyeimbang di `tuning.rpy`, bukan di tengah skrip cerita.
- **Dilarang** memakai `threading` atau `renpy.invoke_in_thread()` (build web tidak mendukung).
- Teks yang tampil ke pemain: **bahasa Indonesia**. Identifier kode mengikuti penamaan di `ARCHITECT.md`.
- Komentar singkat dan jelas, menjelaskan *kenapa*, bukan sekadar *apa*.
- Jalankan lint sebelum menyerahkan perubahan.

## 7. Aturan Konten dan Canon

Ini bagian paling penting untuk agen yang menulis atau mengedit cerita. Semua yang tercantum di sini sudah diputuskan di `PRD.md`.

### 7.1 Canon yang tidak boleh dilanggar
- IHM adalah lembaga **swasta**. Tidak punya otoritas resmi.
- IHM **hanya menangani hal supranatural**. Menangkap pelaku, melacak identitas korban, atau mengurus perkara pidana **bukan** tugas mereka.
- **Pimpinan/koordinator senior IHM tidak pernah muncul secara fisik.** Hanya lewat telepon atau pesan teks, sebelum atau sesudah kasus. Jangan memberinya sprite atau adegan tatap muka.
- Latar belakang Zayn dan Lily **dibiarkan samar**. Terapkan *show, don't tell*; jangan menulis penjelasan masa lalu secara langsung.
- Zayn: **profesional**, metodis. Lily: **peka**, intuitif. Pertahankan suara masing-masing.
- Meteran: **rasionalitas** (Zayn) dan **ketakutan** (Lily), tanpa label nama, dibedakan lewat warna.
- Kasus 1: pelaku **tidak diketahui**; identitas korban **tidak ditelusuri**; cara jasad berada di ruang listrik **sengaja tidak dijelaskan**. Jangan menambahkan jawaban untuk ini.

### 7.2 Penanganan tema sensitif
Kasus 1 menyentuh kekerasan seksual dan pembunuhan. Aturan:
- **Tidak eksplisit.** Hanya disiratkan lewat petunjuk dan kesaksian; tanpa adegan langsung.
- **Tanpa gore berlebihan.** Penemuan jasad ditangani tertahan dan penuh hormat.
- **Korban diperlakukan sebagai manusia**, bukan sekadar sumber teror.
- **Jangan menghapus atau melemahkan peringatan konten.**
- Jangan menulis konten seksual eksplisit atau kekerasan grafis, apa pun alasannya.

### 7.3 Budaya dan kepercayaan lokal
- Horor memakai kepercayaan dan legenda Indonesia. Tulis dengan hormat; jangan merendahkan agama, suku, atau kelompok tertentu.
- Jangan mengarang klaim faktual tentang praktik atau ritual nyata seolah itu fakta. Dalam cerita boleh, tetapi tetap sebagai fiksi.

## 8. Aset

- Format akhir gambar: **WebP**. Latar maksimum 1920×1080.
- Tanpa video di MVP. Hindari shader dan efek berat yang belum teruji di web.
- Aset mentah dan hasil generatif disimpan di `assets-src/`, **bukan** di `game/`.
- **Setiap aset harus punya catatan sumber** (asal, alat/sumber, tanggal, dan siapa yang menyuntingnya). Kebijakan rinci, termasuk soal aset generatif, ada di `GOVERNANCE.md`.
- **Jangan menambahkan aset berhak cipta milik pihak lain** tanpa lisensi yang jelas dan tercatat.
- Jangan membawa musik, gambar, atau font dari proyek lain tanpa memeriksa lisensinya.

## 9. Batasan Web (Ringkas)

Platform MVP adalah build web Ren'Py (**Web (Beta)**). Ingat:

- Tidak ada multi-threading.
- Gambar tidak bisa di-preload di latar; hindari aset besar.
- File lebih dari 50MB tidak di-cache browser.
- itch.io membatasi jumlah file dalam zip; gunakan `web.zip` hasil *Build Web Application*.
- Audio baru berbunyi setelah ada interaksi pemain.
- UI harus nyaman untuk layar sentuh.

Detail dan sumber ada di `ARCHITECT.md` bagian 3.

## 10. Sebelum Menyerahkan Perubahan

Checklist singkat:

- [ ] Perubahan sesuai `PRD.md` dan `ARCHITECT.md`, atau sudah disetujui sebagai pengecualian
- [ ] Lint bersih
- [ ] Game bisa dijalankan dan jalur yang diubah bisa dimainkan
- [ ] Tidak ada ID rilis yang diganti nama
- [ ] Angka penyeimbang tetap di `tuning.rpy`
- [ ] Jika menyentuh aset, layar, atau audio: diuji di build web, termasuk satu browser HP bila memungkinkan
- [ ] Jika menyentuh cerita: canon (bagian 7.1) dan pedoman sensitif (bagian 7.2) tidak dilanggar
- [ ] Sumber aset baru tercatat
- [ ] Tidak ada rahasia, kunci API, atau data pribadi dalam commit
- [ ] Dokumen terkait diperbarui bila perilaku atau struktur berubah

## 11. Kapan Bertanya, Kapan Lanjut

| Situasi | Tindakan |
|---|---|
| Memperbaiki bug, merapikan kode kecil, memperbaiki typo | **Lanjut** |
| Menambah bukti, hotspot, atau dialog yang sesuai canon | **Lanjut**, lalu jelaskan |
| Menyentuh item yang masih terbuka di `PRD.md` bagian 15 | **Tanya** dan tandai sebagai Usulan |
| Mengubah canon, premis, karakter, atau lingkup IHM | **Tanya** |
| Mengubah struktur arsitektur atau menambah dependensi | **Tanya** |
| Menambah, mengganti, atau menghapus aset | **Catat sumbernya**; **tanya** jika ada keraguan lisensi |
| Dua dokumen saling bertentangan | **Tanya**, jangan memilih sendiri |
| Permintaan yang melanggar bagian 7.2 | **Tolak** dan jelaskan alasannya |

## 12. Git dan Kontribusi

- Cabang kecil per tugas, nama deskriptif (misalnya `fitur/layar-berkas`, `perbaikan/hotspot-basement`).
- **(Usulan)** Pesan commit singkat dan jelas, imperatif, dalam bahasa Indonesia atau Inggris, konsisten dalam satu proyek.
- Satu pull request = satu tujuan. Sertakan: apa yang berubah, kenapa, cara mengujinya, dan catatan sumber aset bila ada.
- Jangan meng-commit: `*.rpyc`, `*.rpymc`, `cache/`, `saves/`, hasil build web, atau file besar yang tidak perlu.
- Alur peninjauan, peran, dan keputusan dijelaskan di `GOVERNANCE.md`.

## 13. Lisensi

Lisensi **kode** proyek sudah ditetapkan: **GNU General Public License v3** — teks lengkapnya di file `LICENSE` pada akar repositori (keputusan dicatat di `GOVERNANCE.md` bagian 9). Kontribusi kode baru otomatis memakai lisensi yang sama.

**Cerita dan aset (gambar, audio, font) lisensinya masih terpisah dan belum ditetapkan.** Agen dan kontributor **tidak boleh** menambahkan, mengganti, atau menghapus file `LICENSE`, menambahkan header lisensi, atau membuat klaim lisensi pada berkas mana pun. Jangan berasumsi bahwa cerita atau aset ikut GPL.

## 14. Yang Tidak Boleh Dilakukan

- Mengubah premis, karakter, atau canon tanpa persetujuan.
- Menjawab hal yang sengaja dibiarkan misteri (pelaku, identitas korban, cara jasad ditempatkan).
- Menampilkan sosok koordinator IHM secara fisik.
- Menulis konten seksual eksplisit atau kekerasan grafis.
- Menghapus atau melemahkan peringatan konten.
- Mengganti nama ID yang sudah dirilis atau mengubah konstanta definisi saat runtime.
- Memakai threading di kode game.
- Menambahkan aset tanpa catatan sumber, atau aset yang lisensinya tidak jelas.
- Menaruh angka penyeimbang di tengah skrip cerita.
- Memasukkan rahasia atau data pribadi ke repositori.
- Mengedit `game/ui/tokens.rpy` manual (file ini dihasilkan dari `design-token.json`).

## 15. Riwayat Revisi

| Versi | Tanggal | Catatan |
|---|---|---|
| 0.1 | 2026-11-29 | Draf awal, universal untuk agen AI dan kontributor manusia |
| 0.2 | 2026-11-29 | Bagian 13 lisensi diselaraskan dengan `LICENSE` (GPL-3.0 untuk kode; cerita dan aset masih terbuka) |
| 0.3 | 2026-11-30 | D0.4: urutan baca bagian 2 dilengkapi `DESIGN.md` dan dinyatakan bahwa `design-token.json`, `PRODUCT.md`, dan `LICENSE` berada di akar repositori (rujukan dari `docs/` tanpa `../` sebelumnya tidak resolvable); prasyarat bagian 4 diperbaiki — versi Ren'Py **belum** dikunci, 8.5.3 hanya versi yang tercatat pernah dipakai |
| 0.4 | 2026-11-30 | M0.1: prasyarat bagian 4 kini menyebut Ren'Py **8.5.3 yang sudah dikunci** (keputusan A9 di `ARCHITECT.md`); tabel perintah bagian 4 mencatat bentuk Windows `renpy.exe <folder-proyek> lint` yang sudah terverifikasi di SDK 8.5.3 |
| 0.5 | 2026-11-30 | M0.5: tabel perintah bagian 4 mendapat baris `--compile`; dicatat bahwa baris perintah 8.5.3 **tidak** menyediakan build web, sehingga build web tetap langkah Launcher manual |
