# GOVERNANCE — Berkas Mistis

| | |
|---|---|
| **Proyek** | Berkas Mistis |
| **Model tata kelola** | Maintainer tunggal (saat ini) |
| **Status** | Draf 0.4 |
| **Tanggal** | 2026-11-30 |

> Catatan baca: bagian bertanda **(Usulan)** adalah saran yang belum diputuskan pemilik proyek. Bagian bertanda **(Belum diputuskan)** adalah keputusan yang sengaja dibiarkan terbuka dan dicatat di bagian 14.
>
> Dokumen ini bukan nasihat hukum. Untuk keputusan lisensi dan hak cipta, pertimbangkan berkonsultasi dengan ahli hukum.

---

## 1. Tujuan

Dokumen ini menjelaskan **siapa yang memutuskan apa**, **bagaimana kontribusi diterima**, dan **aturan yang berlaku untuk konten, aset, dan lisensi** di proyek Berkas Mistis. Tujuannya menjaga proyek tetap konsisten, aman, dan mudah dipahami oleh kontributor baru, termasuk agen AI (lihat `AGENTS.md`).

## 2. Model Tata Kelola

Proyek ini dikelola oleh **satu maintainer** (pemilik proyek). Model ini sederhana: keputusan akhir berada di tangan maintainer.

Alasan memilih model ini untuk tahap sekarang:
- Visi cerita, karakter, dan canon masih sangat terpusat pada satu pencipta.
- MVP masih satu kasus; struktur yang ringan lebih penting daripada proses yang rumit.
- Model ini bisa berkembang saat komunitas tumbuh (lihat bagian 11).

## 3. Peran

| Peran | Siapa | Wewenang |
|---|---|---|
| **Maintainer** | Pemilik proyek | Keputusan akhir atas produk, cerita, canon, arsitektur, rilis, lisensi, dan penerimaan kontribusi |
| **Kontributor** | Siapa pun yang mengajukan perubahan (kode, cerita, aset, terjemahan, dokumentasi) | Mengajukan perubahan; tidak berwenang menggabungkan atau mengubah canon |
| **Penguji (playtester)** | Siapa pun yang mencoba game dan memberi masukan | Memberi laporan bug dan umpan balik |
| **Pemain** | Pengguna akhir | Bermain, memberi umpan balik |

Nama dan kontak maintainer ditulis di berkas terpisah saat repositori dipublikasikan (Belum diputuskan).

## 4. Pengambilan Keputusan

| Jenis keputusan | Siapa memutuskan | Dokumen acuan |
|---|---|---|
| Premis, karakter, canon, lingkup IHM, ending | Maintainer | `PRD.md` |
| Arsitektur, struktur proyek, dependensi | Maintainer | `ARCHITECT.md` |
| Aturan kerja agen dan kontributor | Maintainer | `AGENTS.md` |
| Lisensi, kebijakan aset, kebijakan konten | Maintainer | dokumen ini |
| Rilis dan penentuan versi | Maintainer | `MILESTONES.md` |
| Perbaikan bug dan perbaikan kecil | Maintainer atau peninjau yang ditunjuk | — |

**Cara mengusulkan perubahan besar (Usulan):**
1. Buka *issue* yang menjelaskan masalah dan usulan.
2. Diskusikan di issue; maintainer menanggapi.
3. Jika disetujui, keputusan dicatat di dokumen yang relevan (PRD atau ARCHITECT) beserta revisi versinya.
4. Baru setelah itu perubahan dikerjakan lewat pull request.

Maintainer berhak menolak kontribusi yang tidak sesuai visi atau canon, dengan alasan yang dijelaskan singkat.

## 5. Kontribusi

### 5.1 Jenis kontribusi yang diterima
- Perbaikan bug dan peningkatan kode (mengikuti `ARCHITECT.md`)
- Dokumentasi dan perbaikan typo
- Laporan bug dan hasil playtest
- Aset (ilustrasi, audio, font) yang memenuhi kebijakan bagian 8
- Terjemahan (jika nanti dibuka)
- Kasus baru atau penulisan cerita: **hanya setelah didiskusikan dengan maintainer**, karena menyentuh canon

### 5.2 Alur kontribusi
1. Baca `AGENTS.md`, `PRD.md`, dan `ARCHITECT.md`.
2. Cari atau buka issue untuk perubahan yang direncanakan.
3. Buat cabang, kerjakan perubahan kecil dan terfokus.
4. Ajukan pull request dengan: apa yang berubah, kenapa, cara mengujinya, dan catatan sumber aset bila ada.
5. Maintainer meninjau. Perubahan bisa diminta direvisi atau ditolak.
6. Setelah diterima, perubahan digabung dan dicatat di *changelog*.

Tidak ada janji batas waktu tinjauan; proyek dikelola satu orang.

### 5.3 Kriteria penerimaan
- Sesuai `PRD.md`, `ARCHITECT.md`, dan canon di `AGENTS.md`
- Lolos lint dan bisa dijalankan; diuji di build web bila menyentuh aset atau layar
- Tidak merusak save lama (ID yang sudah dirilis tidak diganti nama)
- Sumber aset tercatat dan lisensinya jelas
- Mengikuti pedoman konten (bagian 7)

### 5.4 Asal-usul dan hak atas kontribusi (Usulan)
Gunakan **sertifikasi asal-usul sederhana** (*Developer Certificate of Origin*, DCO): kontributor menyatakan bahwa mereka berhak menyumbangkan kontribusinya dan setuju kontribusi itu dirilis di bawah lisensi proyek. Ini lebih ringan daripada perjanjian lisensi kontributor (CLA). Detail kontribusi mengikuti lisensi proyek di bagian 9 (kode: GPL-3.0).

## 6. Kode Etik (Usulan)

- Hormati sesama kontributor; kritik ke karya, bukan ke orangnya.
- Tidak ada pelecehan, diskriminasi, atau serangan pribadi.
- Karena proyek ini bertema horor dan menyentuh isu sensitif, diskusi tentang tema tersebut harus dilakukan dengan hormat dan tanpa mengeksploitasi kekerasan.
- Maintainer dapat menutup diskusi, menolak kontribusi, atau memblokir akun yang melanggar.

Disarankan mengadopsi dokumen kode etik komunitas yang sudah mapan (misalnya Contributor Covenant) alih-alih membuat dari nol. Kontak pelaporan: (Belum diputuskan).

## 7. Kebijakan Konten

### 7.1 Prinsip
Kasus 1 menyentuh kekerasan seksual dan pembunuhan. Proyek ini menanganinya dengan hati-hati. Aturan lengkap ada di `PRD.md` bagian 10 dan `AGENTS.md` bagian 7.2.

### 7.2 Yang tidak diterima
- Konten seksual eksplisit atau kekerasan grafis
- Konten yang mengeksploitasi atau meremehkan korban kekerasan
- Menghapus atau melemahkan peringatan konten
- Konten yang merendahkan agama, suku, atau kelompok tertentu
- Gambar atau data pribadi orang nyata tanpa izin

### 7.3 Canon
Canon (premis, karakter, lingkup IHM, hal yang sengaja dibiarkan misteri) dimiliki maintainer. Kontributor tidak mengubah canon lewat pull request biasa; perubahan canon harus lewat proses di bagian 4.

### 7.4 Rilis dan pelabelan
Rilis di itch.io memakai peringatan konten dan pelabelan konten sensitif sesuai opsi yang tersedia di platform (rating 17+, sesuai `PRD.md` bagian 3 — sudah ditetapkan, bukan Usulan).

## 8. Kebijakan Aset

### 8.1 Aturan umum
- Setiap aset punya **catatan sumber**: asal, alat atau pembuat, tanggal, dan penyunting.
- Aset mentah disimpan di `assets-src/`; hanya hasil akhir yang masuk `game/`.
- Tidak boleh memasukkan aset berhak cipta pihak lain tanpa lisensi yang jelas dan tercatat.
- Tidak boleh memakai font, musik, atau gambar dari proyek lain tanpa memeriksa lisensinya.

### 8.2 Aset generatif
Proyek ini menggunakan ilustrasi generatif yang **dikurasi ketat dan diedit ulang secara manual** (pencahayaan, tipografi antarmuka berkas dan peta) demi konsistensi di seluruh ruangan hotel. Karena itu:

- **Pengungkapan:** penggunaan aset generatif dinyatakan terbuka di repositori dan di halaman rilis. Periksa dan ikuti kebijakan platform (misalnya itch.io) tentang pengungkapan konten generatif sebelum rilis, karena aturan platform bisa berubah.
- **Pencatatan:** untuk tiap aset generatif, catat alat yang dipakai, tanggal, dan suntingan manual yang dilakukan. Simpan varian terpilih di `assets-src/`.
- **Kurasi:** buang hasil yang tidak konsisten, mengandung artefak, teks acak, atau menyerupai karya seniman tertentu secara mencolok.
- **Tidak meniru:** jangan memakai perintah atau teknik yang sengaja meniru gaya atau karya seniman tertentu yang masih hidup, dan jangan menghasilkan wajah atau kemiripan orang nyata.
- **Tipografi UI dikerjakan manual**, bukan hasil generatif.
- **Kontributor luar** yang menyumbang aset generatif wajib mengungkapkannya dan melengkapi catatan di atas.

### 8.3 Status hak cipta
Status hak cipta atas karya yang dihasilkan atau dibantu AI berbeda antar negara dan masih berkembang. Maintainer sebaiknya memahami implikasinya terhadap pilihan lisensi (bagian 9) dan, jika perlu, meminta nasihat hukum.

## 9. Lisensi

### 9.1 Kode — ditetapkan: **GNU GPL v3**

Lisensi **kode** proyek (skrip Ren'Py di `game/`, alat di `tools/`) adalah **GNU General Public License v3**. Teks lengkapnya ada di file `LICENSE` pada akar repositori. Kontribusi kode baru otomatis memakai lisensi yang sama.

### 9.2 Cerita dan aset — belum ditetapkan

Karena proyek ini berisi hal yang berbeda sifat, kemungkinan memakai lisensi berbeda per jenis konten masih terbuka:

| Jenis konten | Status | Pertimbangan |
|---|---|---|
| **Kode** (skrip Ren'Py, alat di `tools/`) | **Diputuskan: GPL-3.0** (lihat `LICENSE`) | *Copyleft*: karya turunan harus rilis dengan lisensi yang sama |
| **Cerita, karakter, dan teks** | Belum diputuskan | Bisa dirilis terbuka dengan syarat tertentu (misalnya atribusi, berbagi-serupa, non-komersial) atau tetap hak cipta penuh; menentukan apakah orang lain boleh membuat karya turunan |
| **Aset visual dan audio** | Belum diputuskan | Bergantung pada sumber dan status aset (termasuk hasil generatif); GPL kurang cocok untuk aset seni, pertimbangkan lisensi aset khusus (misalnya CC) yang terpisah dari kode |
| **Nama dan identitas proyek** | Belum diputuskan | Bisa dilindungi terpisah agar fork tidak membingungkan |

Hal yang masih perlu diputuskan:
1. ~~Lisensi untuk kode~~ — **sudah: GPL-3.0**.
2. Lisensi untuk cerita dan karakter (dan apakah karya turunan/fanwork dibolehkan).
3. Lisensi untuk aset visual dan audio.
4. Apakah penggunaan komersial oleh pihak lain diizinkan.
5. Apakah Ren'Py dan pustaka pihak ketiga yang ikut dalam build memenuhi pemberitahuan lisensinya masing-masing (periksa saat membangun rilis).

**Aturan untuk kontributor:** jangan menambahkan, mengganti, atau menghapus file `LICENSE` dan jangan menambahkan header lisensi pada berkas mana pun tanpa keputusan maintainer (lihat `AGENTS.md` bagian 13). Klaim lisensi untuk cerita dan aset **belum boleh dibuat** selama butir 2 dan 3 terbuka.

## 10. Keamanan, Privasi, dan Data

- Game tidak mengumpulkan data pribadi pemain sebagai bawaan (Usulan: jangan menambahkan analitik atau pelacakan tanpa keputusan maintainer).
- Save dan persistent disimpan di penyimpanan browser pemain; beri tahu di halaman rilis bahwa data bisa hilang jika data situs dihapus.
- **Jangan meng-commit** rahasia, kunci API, kredensial, atau data pribadi.
- Laporan masalah keamanan atau privasi: kanal pelaporan (Belum diputuskan).

## 11. Pertumbuhan Tata Kelola

Saat ini maintainer tunggal. Peran bisa diperluas jika:
- ada kontributor yang secara konsisten mengirim perubahan berkualitas dan menghormati canon,
- beban tinjauan melebihi kapasitas satu orang,
- ada kebutuhan peran khusus (misalnya peninjau aset, penerjemah).

**Peran tambahan (Usulan):** *Peninjau* (boleh menyetujui perubahan di area tertentu), dan *Maintainer bersama* (boleh menggabungkan dan merilis). Maintainer utama tetap memegang wewenang atas canon dan lisensi kecuali diubah lewat pembaruan dokumen ini.

**Kelangsungan proyek:** karena dikelola satu orang, ada risiko proyek terhenti. Ketentuan terkait fork dan kelanjutan proyek mengikuti lisensi proyek (kode: GPL-3.0, bagian 9). Rencana pengalihan pengelolaan dicatat di sini jika kelak diperlukan (Belum diputuskan).

## 12. Rilis dan Versi

- Dokumen tahapan dan target ada di `MILESTONES.md`.
- **(Usulan)** Versi pra-rilis memakai `0.x` sampai MVP stabil; catat perubahan di *changelog*.
- Kompatibilitas save: ID bukti, hotspot, ending, dan flag yang sudah dirilis tidak diganti nama (lihat `ARCHITECT.md`).
- Rilis web dibangun lewat **Build Web Application** dan diunggah ke itch.io.

## 13. Penggunaan AI oleh Kontributor

- Kontributor boleh memakai asisten AI untuk membantu pekerjaannya.
- **Kontributor bertanggung jawab penuh** atas isi yang diajukan, termasuk kebenaran, kepatuhan lisensi, dan kesesuaian dengan canon.
- Konten yang dihasilkan atau sangat dibantu AI, terutama **aset dan teks cerita**, wajib diungkapkan di pull request.
- Agen AI mengikuti `AGENTS.md`, termasuk larangan mengubah canon dan menambahkan klaim lisensi.
- Maintainer boleh menolak kontribusi yang jelas dihasilkan tanpa tinjauan manusia.

## 14. Keputusan yang Masih Menunggu

| # | Keputusan | Status |
|---|---|---|
| 1 | Lisensi cerita dan aset (kode sudah: GPL-3.0, `LICENSE`) | Kode selesai; cerita & aset: belum diputuskan (bagian 9) |
| 2 | Nama dan kontak maintainer yang dipublikasikan | Belum diputuskan |
| 3 | Kanal pelaporan (kode etik dan keamanan) | Belum diputuskan |
| 4 | Dokumen kode etik yang diadopsi | Belum diputuskan (Usulan: yang sudah mapan) |
| 5 | DCO atau mekanisme asal-usul kontribusi lain | Belum diputuskan (Usulan: DCO) |
| 6 | Platform hosting repositori | **Diputuskan: GitHub** — `github.com/FerrDxD/X-file` |
| 7 | Kebijakan final aset generatif setelah memeriksa aturan platform rilis | Belum diputuskan |
| 8 | Apakah kasus dan cerita baru dari kontributor luar diterima | Belum diputuskan (Usulan: hanya setelah diskusi) |
| 9 | Bahasa dokumentasi untuk kontributor internasional | Belum diputuskan |

## 15. Dokumen Terkait

Dokumen di `docs/` dirujuk dengan nama pendek; `PRODUCT.md`, `design-token.json`, `LICENSE`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, dan `README.md` berada di **akar repositori**.

- `PRD.md` — kebutuhan produk
- `ARCHITECT.md` — arsitektur teknis
- `AGENTS.md` — panduan agen AI dan kontributor
- `MILESTONES.md` — tahapan dan target
- `DESIGN.md` — sistem desain dan token tampilan; turunan dari `design-token.json`, bukan sumber keputusan
- `PRODUCT.md` — ringkasan produk untuk pembaca luar (akar repositori)
- `design-token.json` — token desain UI (akar repositori)
- `LICENSE` — lisensi kode, GNU GPL v3 (akar repositori)
- `CODE_OF_CONDUCT.md` — kode etik (akar; Usulan, lihat bagian 6 & 14)
- `CONTRIBUTING.md` — cara berkontribusi (akar)
- `SECURITY.md` — kebijakan keamanan & pelaporan (akar; kanal pelaporan belum ditetapkan, bagian 14 butir 3)

## 16. Riwayat Revisi

| Versi | Tanggal | Catatan |
|---|---|---|
| 0.1 | 2026-11-29 | Draf awal; maintainer tunggal, lisensi belum ditetapkan |
| 0.2 | 2026-11-29 | Lisensi kode ditetapkan: **GNU GPL v3** (`LICENSE` di akar repositori); lisensi cerita dan aset tetap terbuka (bagian 9) |
| 0.3 | 2026-11-29 | Platform hosting repositori ditetapkan: **GitHub** (`FerrDxD/X-file`), bagian 14 |
| 0.4 | 2026-11-30 | D0.4: §7.4 penanda (Usulan) pada rating 17+ dihapus (sudah ditetapkan di `PRD.md` bagian 3); §15 dilengkapi `DESIGN.md`, `PRODUCT.md`, `LICENSE`, dan catatan bahwa `design-token.json`/`PRODUCT.md`/`LICENSE` berada di akar repositori |
