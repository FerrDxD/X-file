# PRD — Berkas Mistis

| | |
|---|---|
| **Judul** | Berkas Mistis |
| **Engine** | Ren'Py |
| **Genre** | Horor supranatural, investigasi, visual novel bercabang |
| **Platform MVP** | Web browser (HTML5) di itch.io, bisa dimainkan di PC dan HP |
| **Bahasa** | Indonesia |
| **Cakupan dokumen** | MVP (1 kasus penuh) + arah pasca-MVP |
| **Status** | Draf 0.9 — §7.6 mencatat jalur menghentikan kasus lewat ponsel (`c01_menyerah`, tanpa laporan/pencairan) sebagai keputusan pemilik; §7.4 tetap seperti rev 0.8 |
| **Tanggal** | 2026-11-30 |

> Catatan baca: bagian bertanda **(Usulan)** adalah saran awal yang belum diputuskan pemilik proyek dan boleh diubah. Semua yang tidak bertanda adalah keputusan yang sudah ditetapkan.

---

## 1. Ringkasan Produk

**Berkas Mistis** adalah visual novel bergaya investigasi ala *Criminal Case*, tetapi yang diselidiki bukan kasus kriminal, melainkan **gangguan supranatural di Indonesia**. Pemain memerankan **Zayn Pagani**, staf **Investigasi Hal Mistis (IHM)**, lembaga swasta yang menerima kasus dari klien. Bersama rekannya **Lily**, Zayn menjelajahi lokasi, mewawancarai saksi, mengumpulkan bukti, lalu menyimpulkan apa yang sebenarnya mengganggu tempat itu dan bagaimana menenangkannya.

### Prinsip utama
1. **Supranatural, bukan kriminal.** IHM hanya menangani hal supranatural. Menangkap pelaku atau melacak identitas korban bukan tugas mereka.
2. **Logika bertemu firasat.** Metode profesional Zayn dan kepekaan Lily harus dipadukan pemain untuk memecahkan kasus.
3. **Manusia sering lebih seram dari hantunya.** Akar horor adalah ketidakadilan dan rahasia, bukan sekadar teror.
4. **Misteri boleh tidak tuntas.** Sebagian pertanyaan sengaja dibiarkan tanpa jawaban.
5. **Show, don't tell.** Latar belakang karakter dan organisasi dibiarkan samar dan terungkap lewat petunjuk kecil, bukan penjelasan langsung.

## 2. Tujuan dan Non-Tujuan

### Tujuan MVP
- Satu kasus lengkap yang bisa dimainkan dari awal sampai salah satu dari 3 ending.
- Membuktikan loop inti: penugasan → briefing → survei → wawancara → riset → analisis bukti → penyelesaian → laporan kasus.
- Membuktikan duo Zayn–Lily sebagai identitas gameplay (metode vs firasat), termasuk dua meteran mereka.
- Menjadi purwarupa yang mudah dibagikan untuk playtesting lewat browser.
- Menetapkan fondasi teknis dan gaya yang bisa dipakai ulang untuk kasus-kasus berikutnya.

### Non-Tujuan MVP
- Kasus kedua dan ketiga.
- Benang merah besar antar-kasus.
- Voice acting.
- Rilis native ke platform selain web.
- Sistem romansa atau rute per karakter.
- Menampilkan sosok pimpinan IHM secara fisik (sengaja tidak pernah, lihat bagian 4).

## 3. Target Pemain dan Rating

- **Target:** pemain visual novel dan penikmat horor Indonesia yang menyukai misteri berbasis petunjuk, termasuk yang bermain lewat HP.
- **Rating:** 17+, karena tema kekerasan seksual dan pembunuhan yang disiratkan (tidak digambarkan).
- Wajib ada **peringatan konten** sebelum permainan dimulai (lihat bagian 10).

## 4. Dunia dan Premis

### 4.1 IHM (Investigasi Hal Mistis)
- Lembaga **swasta**. Kasus datang dari klien: warga, pemilik properti, keluarga, perusahaan.
- **Tidak punya otoritas resmi.** Tidak bisa menyegel lokasi atau memaksa saksi bicara. Semua bergantung pada izin klien, negosiasi, dan kepercayaan warga.
- **Lingkup kerja:** hanya hal supranatural. Menemukan sumber gangguan dan menenangkan entitasnya.
- Bekerja dengan honor dan anggaran operasional, sehingga ada tekanan realistis dari klien.

### 4.2 Pimpinan / Koordinator Senior IHM
- Ada satu sosok pimpinan sekaligus koordinator senior.
- Hanya berkomunikasi lewat **telepon atau pesan teks**, **sebelum atau sesudah kasus**: memberi penugasan dan mencairkan bayaran.
- **Tidak pernah muncul secara fisik**, sengaja demi menjaga misteri organisasi.
- Tidak ada sprite untuk sosok ini. Kehadirannya hanya lewat layar pesan/telepon dan teks.
- **(Usulan)** Nada pesan dan bayaran yang cair bisa sedikit berbeda menurut ending.

### 4.3 Gaya laporan
Tiap kasus ditutup dengan **laporan kasus** dari sudut pandang Zayn: ringkasan temuan, keputusan yang diambil, dan hasilnya. Temuan yang tidak bisa dijelaskan dicatat apa adanya.

## 5. Karakter

### Karakter utama

| | **Zayn Pagani (Zayn)** | **Lithia Safira (Lily)** |
|---|---|---|
| Jenis kelamin | Laki-laki | Perempuan |
| Usia | 21 | 23 |
| Pekerjaan | Staf IHM | Staf IHM |
| Kepribadian | Profesional | Peka |
| Peran di gameplay | Sisi metodis: mencatat bukti, menyusun kronologi, menjalankan prosedur, memimpin analisis | Sisi indra keenam: merasakan hawa, memberi firasat sebagai sistem petunjuk |
| Meteran | **Rasionalitas** | **Ketakutan** |

**Latar belakang:** dibiarkan **samar**. Tidak ada penjelasan masa lalu secara langsung; hanya potongan kecil lewat dialog, reaksi, dan detail (show, don't tell).

**Dinamika:** gesekan ringan antara "percaya bukti yang bisa dicatat" dan "tahu tanpa bisa menjelaskan"; sumber humor ringan di tengah ketegangan. Kepekaan Lily membawa harga yang terlihat lewat meteran ketakutannya.

### Karakter kasus 1

| Karakter | Peran | Catatan |
|---|---|---|
| **Suhendra** | Klien, pemilik hotel | Memiliki dan **mengurus hotel sendiri sampai 2008**. Setelah kejadian itu ia berhenti mengurus operasional; hotel ditinggal dengan kru sisa dan dijual sebagai aset mati. **Tidak tahu** apa yang terjadi di basement. |
| **Kru sisa hotel** | Saksi | Penjaga/satpam yang masih menjaga gedung, satu dua mantan staf yang masih datang merawat (mis. housekeeping). Semuanya bukan lagi staf aktif — hotel tidak beroperasi. |
| **Pimpinan/Koordinator IHM** | Pemberi tugas | Hanya suara/teks. **Tanpa nama** — hanya sebutan "Koordinator" (lihat bagian 4.2 dan 15). |
| **Arwah korban** | Entitas | Identitas tidak diketahui. Dendam karena tidak dikuburkan layak. |
| **Pelaku** | — | Tidak diketahui dan tidak dikejar. |
| **NPC pendukung (Usulan)** | Saksi | Mantan calon pembeli, influencer yang pernah meliput, tetangga/warga sekitar, teknisi listrik/gedung. |

## 6. Loop Inti Gameplay

```
Penugasan → Briefing → Survei lokasi → Wawancara → Riset → Analisis bukti → Penyelesaian → Laporan kasus → Pencairan bayaran
```

0. **Penugasan:** pesan teks atau telepon dari koordinator IHM sebelum kasus dimulai.
1. **Briefing:** klien datang atau melapor; pemain mendapat konteks dan tujuan.
2. **Survei lokasi:** layar point-and-click untuk memeriksa area dan menemukan petunjuk.
3. **Wawancara:** dialog dengan pilihan; sebagian opsi terbuka berdasarkan bukti yang dimiliki.
4. **Riset:** membuka arsip, catatan, dan dokumen.
5. **Analisis bukti:** pemain mencocokkan bukti untuk menyimpulkan jenis entitas dan lokasi jangkarnya.
6. **Penyelesaian:** memilih cara menghadapi entitas; menentukan ending.
7. **Laporan kasus:** ringkasan hasil dari sudut pandang Zayn.
8. **Pencairan bayaran:** pesan atau telepon penutup dari koordinator.

### Mekanik kunci
- **Investigasi point-and-click:** area bisa diklik untuk memeriksa objek.
- **Berkas kasus:** daftar bukti dan kesaksian yang terkumpul, dengan deskripsi singkat.
- **Tanya Lily:** tombol firasat yang memberi petunjuk samar tanpa membocorkan jawaban. Menggunakannya menambah meteran ketakutan Lily.
- **Gerbang progres:** area tertentu (basement) baru terbuka setelah seluruh bukti dari area sebelumnya terkumpul **dan** simpulan analisis bernilai `benar` (lihat bagian 7.4).
- **Analisis bukti:** pencocokan bukti ke kesimpulan; kesimpulan keliru tidak langsung game over, tetapi mengarahkan ke ending yang lebih buruk.
- **Dua meteran** (lihat bagian 6.1).

### 6.1 Sistem Meteran

Ada dua meteran yang selalu terlihat di UI selama investigasi.

| | **Meteran Rasionalitas** | **Meteran Ketakutan** |
|---|---|---|
| Milik | Zayn | Lily |
| Nilai awal | **Penuh** | **Kosong** |
| Arah perubahan | **Berkurang** setiap kali pemain mengambil keputusan yang salah | **Bertambah** jika terlalu lama menyelidiki TKP dan setiap kali indra keenam Lily dipakai |

**Tampilan:** tanpa label nama dan tanpa ikon karakter. Kedua meteran **dibedakan hanya lewat warna**. Pilihan warna ditetapkan di `design-token.json`.

**Definisi operasional:**
- *Keputusan yang salah:* pilihan dialog atau kesimpulan analisis yang menjauhkan dari kebenaran kasus.
- *Terlalu lama menyelidiki TKP:* diukur dengan **jumlah aksi investigasi** di lokasi (klik, pemeriksaan, pergantian area), bukan waktu nyata, supaya adil bagi pemain yang membaca pelan.
- *Pemakaian indra keenam:* tiap penggunaan "Tanya Lily" menambah nilai tetap.

**Dampak pada gameplay:**
- Rasionalitas rendah: pilihan analisis Zayn menyempit atau sebagian opsi dialog tenang hilang.
- Ketakutan tinggi: firasat Lily menjadi kurang bisa diandalkan atau tidak tersedia, dan efek gangguan di layar makin kuat.
- Salah satu meteran ekstrem (rasionalitas habis atau ketakutan penuh) bisa memicu ending buruk atau memaksa kasus dihentikan.

## 7. Spesifikasi Kasus 1 (MVP)

### 7.1 Premis
Sebuah hotel di **Jakarta Barat** yang dijual pemiliknya sebagai aset lepas sejak **2008** — sudah ±15 tahun (sampai adegan di tahun **2023**) tanpa ada yang tertarik walau lokasinya strategis. Setelah kejadian 2008, operasional hotel **menurun perlahan lalu berhenti total**: tidak lagi menerima tamu, sebagian lantai ditutup, yang tersisa hanya kru sisa yang menjaga gedung (lihat bagian 7.4). Harga sudah dibanting di berbagai era, iklan dipasang, influencer dibayar, tetapi tidak ada yang berhasil. Suhendra menyewa IHM sebagai upaya terakhir sebelum melepas aset.

### 7.2 Kebenaran di balik kasus (twist)
Pada **tahun 2008**, di basement yang berfungsi sebagai area parkir, terjadi **kekerasan seksual yang berujung pembunuhan**. Jasad korban disembunyikan rapi di **ruang listrik berarus tinggi** hingga membusuk. Arwah korban menjadi gentayangan dan penuh dendam karena tidak dikuburkan layak. Sejak kejadian itu juga (2008) hotel tidak pernah laku, hingga adegan kasus di **2023**.

- Pelaku **tidak diketahui**, dan IHM tidak wajib mengungkapnya.
- Identitas korban **tidak ditelusuri**.
- Bagaimana jasad bisa berada di ruang listrik **sengaja dibiarkan tidak terjelaskan**. Zayn mencatat di laporan bahwa hal itu tidak dapat dijelaskan secara teknis.

### 7.3 Aturan entitas
- **Jenis:** arwah gentayangan yang terikat pada jasadnya.
- **Manifestasi:** gangguan kelistrikan (lampu berkedip, genset mati sendiri, lift berhenti di B1, dengung aneh), hawa berat di basement.
- **Pusat gangguan:** basement, mengarah ke ruang listrik.
- **Syarat ketenangan:** jasad dipindahkan dan dikuburkan dengan layak.

### 7.4 Alur babak

| Babak | Isi |
|---|---|
| 0. Penugasan | Pesan/telepon dari koordinator IHM memberi tahu kasus yang masuk. |
| 1. Briefing | Suhendra menjelaskan masalahnya. Zayn bertanya prosedural; Lily tampak tidak nyaman saat memegang brosur/foto hotel. |
| 2. Lobi dan lantai atas | Gedung sepi, setengah lantai tertutup, listrik seadanya. Wawancara kru sisa (penjaga, mantan housekeeping) tentang penurunan operasional dan gangguan kecil yang makin sering. |
| 3. Riset | Arsip hotel, catatan keluhan, calon pembeli yang mundur setelah survei malam, rekaman influencer yang berisi keanehan. |
| 4. Analisis bukti | Zayn menyusun temuan; pemain menyimpulkan entitas dan lokasi jangkarnya di papan kasus. Simpulan `benar` membuka basement. |
| 5. Basement parkir | Hawa berat terasa bagi Lily. Pusat gangguan mengarah ke ruang listrik; jangkar yang sudah disimpulkan dikonfirmasi di lokasi. |
| 6. Penyelesaian | Akses ke ruang listrik (koordinasi dengan teknisi atau pemadaman terjadwal), penemuan jasad, lalu pilihan cara menghadapi arwah. |
| 7. Penutup | Laporan kasus Zayn, lalu pesan/telepon pencairan bayaran dari koordinator. |

**Urutan analisis sebelum basement (ditetapkan 2026-12-07, mengikuti implementasi):** babak 4 dan 5 di atas adalah urutan final. Basement berfungsi sebagai **konfirmasi simpul lokasi jangkar**, jadi pemain menyimpulkan lebih dulu di papan kasus, baru turun. Konsekuensi mekanik: gerbang basement mensyaratkan **seluruh bukti area riset terkumpul dan simpulan analisis bernilai `benar`** (lihat bagian 6 "Mekanik kunci"), bukan hanya jumlah bukti minimum. Tidak ada deadlock: simpulan `benar` hanya memakai bukti area riset, sehingga pemain yang mengumpulkan seluruh bukti area itu selalu bisa mencapai simpulan tersebut.

### 7.5 Rantai petunjuk (ditetapkan)

Diurutkan per babak; tiap butir menjadi satu bukti di berkas kasus dan bersama-sama menutup dua simpul analisis (jenis entitas + lokasi jangkar):

| Babak | Petunjuk | Bukti yang dihasilkan |
|---|---|---|
| 2. Lobi | Buku keluhan era masih beroperasi (2008–2013): lampu berkedip dan hawa dingin mulai berbarengan dengan munculnya isu "hotel terkutuk" | Kronologi gangguan ≈ kejadian 2008 |
| 2. Lobi | Kru sisa bercerita: gangguan listrik makin sering sejak ±2008; sekitar waktu itu ada orang hilang di sekitar hotel dan kasusnya tidak pernah jelas | Kehilangan 2008 → arah "arwah" |
| 3. Riset | Kotak arsip milik penjaga (buku tamu, berita koran 2008, DVR lama) yang tidak pernah dibuang | Identitas & hilangnya orang = **simpul jenis entitas** |
| 3. Riset | Denah/renovasi basement: ruang listrik diakali di luar denah resmi | **Simpul lokasi jangkar** |
| 5. Basement | Panel listrik rusak terus, karat, genangan, dan hawa apek di sekitar ruang listrik; Lily merasakan basement jauh lebih "berat" di titik itu, Zayn mencocokkannya dengan denah | Konfirmasi jangkar di lokasi |

**Catatan "aus" bukan "busuk" (ditetapkan):** ruang listrik tidak mengeluarkan bau bangkai — jasad sudah 15 tahun di sana. Yang ada adalah **karat, apek, dan anyir logam/karat listrik** yang wajar untuk ruang listrik lama terbengkalai. Bau busuk bangkai sengaja tidak dipakai; penemuan jasad ditangani tertahan dan penuh hormat (bagian 10).

**Pengaruh tahun 2008 pada petunjuk (ditetapkan):** arsip kejadian berbentuk kertas (buku tamu, catatan satpam, pembukuan), rekaman CCTV kualitas rendah dari DVR era itu, dan liputan koran/majalah — semuanya berusia ±15 tahun di mata pemain di 2023, dan disimpan oleh kru sisa dalam kotak arsip yang tidak pernah dibuang.

### 7.6 Ending

| Ending | Pemicu | Hasil |
|---|---|---|
| **Baik** | Pemain mengidentifikasi jangkar dengan benar dan memilih pemakaman layak (jasad diserahkan ke klien untuk diurus) | Arwah tenang, gangguan berhenti |
| **Netral** | Pemain memilih ritual pengusiran paksa tanpa memindahkan jasad | Gangguan reda sementara, akar belum selesai |
| **Buruk** | Pemain salah membaca bukti atau menutup kasus tanpa menemukan sumber | Arwah makin marah, gangguan berlanjut |

Semua ending ditutup dengan laporan kasus Zayn dan pesan dari koordinator. Siapa pelaku dan siapa korban dibiarkan menjadi pertanyaan terbuka.

**Jalur menghentikan kasus (ditambahkan 2026-12-08 atas permintaan pemilik).** Pemain dapat menekan ponsel di papan kapan saja untuk melapor bahwa IHM tidak bisa menangani kasus. Setelah konfirmasi, jalur ini mencatat ending tersendiri `c01_menyerah` dan **tidak** memakai laporan kasus maupun pencairan: koordinator menyatakan kasus dihentikan, bukan diselesaikan, dan tidak ada pembayaran. Tiga ending di atas tetap berlaku untuk kasus yang diselesaikan; jalur ini adalah cara keluar lebih awal, bukan ending keempat dari penyelesaian.

## 8. Persyaratan Fungsional

Prioritas: **M** = Must, **S** = Should, **C** = Could.

| ID | Persyaratan | Prioritas |
|---|---|---|
| FR-01 | Layar peringatan konten sebelum permainan dimulai | M |
| FR-02 | Menu utama: mulai, muat, pengaturan | M |
| FR-03 | Sistem dialog dengan karakter Zayn, Lily, dan NPC | M |
| FR-04 | Adegan briefing kasus | M |
| FR-05 | Layar investigasi point-and-click per lokasi | M |
| FR-06 | Berkas kasus: daftar bukti dan kesaksian yang bisa dibuka kapan saja | M |
| FR-07 | Wawancara dengan pilihan dialog; opsi tertentu terbuka berdasarkan bukti | M |
| FR-08 | Tombol "Tanya Lily" yang memberi firasat samar | M |
| FR-09 | Gerbang progres berbasis jumlah bukti | M |
| FR-10 | Layar analisis bukti (mencocokkan bukti ke kesimpulan) | M |
| FR-11 | Pilihan penyelesaian dan tiga ending | M |
| FR-12 | Laporan kasus di akhir | S |
| FR-13 | Simpan, muat, rollback, skip teks, auto-play | M |
| FR-14 | Efek atmosferik (lampu berkedip, getar layar, SFX) | S |
| FR-15 | Galeri ending (penanda ending yang sudah dicapai) | C |
| FR-16 | Meteran rasionalitas (Zayn) dan ketakutan (Lily), tanpa label nama, dibedakan warna | M |
| FR-17 | Layar telepon/pesan teks untuk penugasan dan pencairan bayaran dari koordinator IHM | M |
| FR-18 | Efek meteran terhadap gameplay (ambang, pembatasan opsi, pemicu ending) | S |

## 9. Persyaratan Non-Fungsional

- **Platform MVP:** web browser (HTML5) di itch.io, bisa dimainkan di PC dan HP tanpa instalasi.
- **Kontrol:** UI harus nyaman untuk mouse dan layar sentuh (target sentuh cukup besar, tanpa ketergantungan pada keyboard).
- **Tata letak:** mendukung layar lanskap di HP dan PC; rasio dasar 16:9 (Usulan).
- **Durasi MVP:** sekitar 30–60 menit untuk satu kali tamat.
- **Ukuran dan pemuatan:** build web harus ringan dan cepat dimuat; aset gambar dikompres.
- **Audio di browser:** audio baru berbunyi setelah interaksi pertama pemain (batasan browser), jadi layar peringatan konten sekaligus berfungsi sebagai interaksi awal.
- **Aksesibilitas:** kecepatan teks bisa diatur, kontrol volume terpisah (musik, SFX), opsi skip teks yang sudah dibaca, ukuran teks bisa diatur. Meteran dibedakan hanya lewat warna, jadi pilih warna dengan kontras tinggi dan tempatkan di posisi layar yang tetap agar tetap terbaca bagi pemain buta warna (Usulan).
- **Stabilitas:** simpan dan muat konsisten di semua titik, termasuk di tengah layar investigasi dan di browser.
- **Struktur kode:** terpisah per kasus agar kasus berikutnya mudah ditambahkan (detail di ARCHITECT.md).

## 10. Konten Sensitif dan Pedoman Penanganan

Kasus 1 menyentuh kekerasan seksual dan pembunuhan. Pedoman:

1. **Tidak eksplisit.** Kejadian hanya disiratkan lewat petunjuk dan kesaksian, tanpa adegan langsung.
2. **Tanpa gore berlebihan.** Penemuan jasad ditangani dengan tertahan dan penuh hormat.
3. **Korban sebagai manusia,** bukan sekadar sumber teror. Ending terkuat adalah saat ia dikuburkan layak.
4. **Peringatan konten** wajib tampil di awal dan memberi pemain pilihan untuk keluar.
5. Tidak ada nada yang meremehkan atau menjadikan kekerasan sebagai hiburan.
6. **(Usulan)** Tandai halaman itch.io sesuai pengaturan konten sensitif yang tersedia di platform.

## 11. Arah Seni dan Audio

### Seni (ditetapkan)
- Ilustrasi dibuat dengan **generatif yang dikurasi ketat** lalu **diedit ulang secara manual**: penyesuaian pencahayaan dan tipografi antarmuka (berkas, peta).
- Tujuan utama: **konsistensi** di seluruh ruangan hotel (lobi, lorong, kamar, ruang staf, basement, ruang listrik).

**Proses kurasi:**
1. Buat panduan gaya singkat (palet, pencahayaan, sudut kamera, tingkat kekotoran/usang).
2. Hasilkan beberapa varian per ruangan, pilih yang konsisten dengan panduan, buang sisanya.
3. Edit manual: samakan pencahayaan, hapus teks acak atau artefak, tambahkan tipografi UI sendiri.
4. Simpan catatan sumber dan versi tiap aset di repositori.

**UI:** bertema **berkas kasus** (kertas, stempel, catatan tempel, peta denah), dengan tipografi dikerjakan manual, bukan hasil generatif.

### Audio
- Sumber audio (ditetapkan, lihat bagian 15): efek kelistrikan dan ambient **dibuat sendiri**; musik latar dari sumber bebas berlisensi dengan catatan sumber di `GOVERNANCE.md`.
- **(Usulan)** Ambient minimalis, dengung listrik sebagai motif kasus 1, keheningan dipakai sebagai alat tegang.

## 12. Ruang Lingkup

### Dalam MVP
Kasus 1 penuh, loop inti lengkap, dua meteran, layar telepon/pesan koordinator, 3 ending, laporan kasus, peringatan konten, save/load, pengaturan dasar, build web di itch.io.

### Pasca-MVP
- Kasus 2 dan 3 dengan entitas dan latar daerah berbeda (Jawa, Sunda, Bali, Kalimantan, dll.)
- Benang merah antar-kasus, termasuk misteri seputar koordinator dan organisasi IHM
- Galeri ending dan pencapaian
- Voice acting
- Build native (PC, Android) jika diperlukan

## 13. Kriteria Keberhasilan MVP

- Pemain bisa menamatkan kasus 1 dari awal hingga masing-masing dari 3 ending tanpa error, di browser PC maupun HP.
- Seluruh petunjuk yang dibutuhkan untuk menyimpulkan kasus bisa ditemukan.
- Mekanik "Tanya Lily" berguna tanpa membocorkan jawaban.
- Kedua meteran terbaca jelas lewat warna dan terasa berpengaruh pada pengalaman bermain.
- Peringatan konten tampil dan penanganan tema sensitif sesuai bagian 10.
- Struktur proyek siap menerima kasus kedua tanpa perombakan besar.
- Mudah dibagikan untuk playtesting lewat tautan.

## 14. Risiko dan Asumsi

| Risiko / Asumsi | Mitigasi |
|---|---|
| Scope membengkak dan proyek berhenti di tengah | Kunci MVP pada 1 kasus; fitur "Could" ditunda |
| Konsistensi visual aset generatif antar-ruangan | Panduan gaya, kurasi ketat, edit manual (bagian 11) |
| Kebijakan platform terkait konten generatif | Periksa ketentuan dan kewajiban pengungkapan di itch.io sebelum rilis |
| Build web Ren'Py berat atau lambat di HP | Kompres aset, uji di beberapa browser dan perangkat sejak dini |
| Audio tidak otomatis berbunyi di browser | Pakai layar peringatan konten sebagai interaksi awal |
| Meteran hanya dibedakan warna, sulit dibaca sebagian pemain | Kontras tinggi dan posisi tetap di layar (bagian 9) |
| Efek meteran terasa tidak adil atau membingungkan | Definisi jelas "keputusan salah" dan "aksi investigasi"; uji main |
| Tema sensitif ditangani buruk | Ikuti pedoman bagian 10; tinjau ulang sebelum rilis |
| Layar investigasi sulit dibuat di Ren'Py | Prototipe satu layar lebih awal |
| Petunjuk terlalu samar atau terlalu jelas | Uji main internal dan sesuaikan |

**Asumsi:** pemilik proyek menulis cerita dan merancang; Ren'Py dipakai tanpa engine tambahan; semua teks dalam bahasa Indonesia.

## 15. Pertanyaan Terbuka

### Sudah diputuskan (draf 0.4–0.7)

1. **Sumber audio** — Kombinasi: efek kelistrikan dan ambient **dibuat sendiri**; musik latar dari sumber **bebas berlisensi jelas** (CC0/CC-BY) dengan catatan sumber di `GOVERNANCE.md`. Komisi hanya jika standar bebas tidak memenuhi.
2. **Efek meteran terhadap gameplay** — Mengikuti angka awal `ARCHITECT.md` §6.3: rasionalitas ≤ 30 menyempitkan opsi analisis; ketakutan ≥ 70 melemahkan firasat dan memperkuat efek layar; salah satu meteran di titik ekstrem memicu ending buruk. Semua angka tetap di `tuning.rpy` untuk di-tuning lewat playtest.
3. **Warna meteran** — Rasionalitas **biru** (`#3B82F6`), ketakutan **merah** (`#DC2626`), latar bar gelap, kontras tinggi, posisi bar tetap di sisi masing-masing. Tertulis di `design-token.json`; perubahan cukup lewat generator token.
4. **Nama koordinator IHM** — **Tanpa nama.** Hanya sebutan netral "Koordinator" di layar pesan. Nama baru bisa diperkenalkan pasca-MVP sebagai benang merah.
5. **Latar waktu** — Adegan "sekarang" dalam game: **2023**. **2008** adalah tahun kejadian sekaligus tahun Suhendra mulai mencoba menjual hotelnya — artinya hotel sudah gagal dijual ±15 tahun, yang memperkuat premis "tidak pernah laku". Influencer dan pemasaran digital (bagian 5, 7.1) masuk akal untuk 2023. Season 1 sepenuhnya berlatar 2023.
6. **Model rilis di itch.io** — **Gratis** agar playtest mudah dibagikan; opsi *bayar sesukanya* bisa dinyalakan kapan saja tanpa mengubah build. Keputusan berbayar ditunda sampai ada umpan balik playtest.
7. **Lisensi kode** — Skrip Ren'Py di `game/` dan alat di `tools/` berlisensi **GNU GPL v3** (teks lengkap di `LICENSE` pada akar repositori; keputusan dicatat di `GOVERNANCE.md` bagian 9.1). Kontribusi kode baru memakai lisensi yang sama. **Lisensi cerita, karakter, dan aset (gambar, audio, font) masih terpisah dan belum ditetapkan** — jangan menambahkan klaim atau header lisensi pada berkas tersebut.
8. **Hosting repositori** — Repositori proyek di **GitHub**: `github.com/FerrDxD/X-file` (diputuskan di `GOVERNANCE.md` bagian 14). Repositori publik menjadi rumah kode dan dokumen; build pemain tetap dirilis di itch.io seperti poin 6.

### Masih terbuka

**Batas lingkup:** daftar "Sudah diputuskan" di atas menutup **pertanyaan produk**. Tidak ada pertanyaan produk yang masih terbuka. Item di bawah ini tetap terbuka, tetapi keputusannya sengaja dimiliki dokumen lain — **jangan diperlakukan sebagai fakta**:

1. **Pilihan font final** — Inter, Merriweather, dan JetBrains Mono masih **asumsi** di `design-token.json` (akar repositori); lisensi dan ketersediaannya diperiksa sebelum M10 (`MILESTONES.md` bagian 8). Bukan pertanyaan produk.
2. **Pertanyaan teknis terbuka** (`ARCHITECT.md` bagian 13): versi Ren'Py yang dikunci, data kasus di `.rpy` atau JSON, format audio final, perlu-tidaknya build desktop paralel, dan apakah layar sentuh memakai varian khusus atau satu layout adaptif.
3. **Lisensi cerita dan aset** (`GOVERNANCE.md` bagian 9.2): termasuk apakah karya turunan/fanwork dan penggunaan komersial oleh pihak lain diizinkan.
4. **Bukan daftar terbuka — canon:** identitas pelaku, identitas korban, dan cara jasad sampai di ruang listrik **sengaja dibiarkan tanpa jawaban** (bagian 7.2). Mengisinya adalah pelanggaran canon, bukan "menuntaskan daftar terbuka".

> **Riwayat keputusan:** draf 0.4 (2026-11-29) — poin 1–6 diputuskan pemilik proyek; poin 5 direvisi dari "adegan 2008–2010" menjadi **adegan 2023, kejadian dan mulai dijual 2008** setelah ketegangan premis (jangka jual dan influencer) teridentifikasi. draf 0.7 (2026-11-30) — poin 7 dan 8 diambil dari `GOVERNANCE.md` (bagian 9.1 dan 14); bagian "Masih terbuka" dibatasi lingkupnya agar font yang masih asumsi, pertanyaan teknis, dan lisensi cerita/aset tidak terbaca sebagai hal yang sudah diputuskan.

## 16. Dokumen Terkait

Dokumen di `docs/` dirujuk dengan nama pendek. `PRODUCT.md`, `design-token.json`, dan `LICENSE` berada di **akar repositori**, bukan di `docs/`.

- `ARCHITECT.md` — arsitektur teknis proyek
- `AGENTS.md` — panduan untuk agen/asisten AI dan kontributor
- `GOVERNANCE.md` — tata kelola proyek
- `MILESTONES.md` — tahapan dan target
- `DESIGN.md` — sistem desain dan token tampilan; turunan dari `design-token.json` dan komitmen merek di dokumen ini, tidak memegang keputusan produk
- `PRODUCT.md` — ringkasan produk untuk pembaca luar
- `design-token.json` — token desain UI (akar repositori)
- `LICENSE` — lisensi kode, GNU GPL v3 (akar repositori)

## 17. Riwayat Revisi

| Versi | Tanggal | Catatan |
|---|---|---|
| 0.1 | 2026-11-29 | Draf awal dari hasil elaborasi konsep |
| 0.2 | 2026-11-29 | Memasukkan judul, koordinator IHM, tahun 2008, arah seni, sistem meteran, platform web itch.io, dan latar belakang karakter samar |
| 0.3 | 2026-11-29 | §15 diberi usulan jawaban untuk 6 pertanyaan terbuka (belum diputuskan); perbaiki salah tulis `GONERVANCE.md` |
| 0.4 | 2026-11-29 | 5 dari 6 pertanyaan §15 diputuskan: audio (buat sendiri + bebas lisensi), efek meteran (ikut ARCHITECT §6.3), warna meteran (biru/merah di token), koordinator tanpa nama, rilis gratis di itch.io. Latar waktu: kejadian & mulai dijual 2008, adegan kasus 2023 — §15.5a (tahun adegan) ikut tertutup |
| 0.5 | 2026-11-29 | Operasional hotel: Suhendra mengurus sampai 2008, operasional menurun lalu berhenti; penghuni gedung kini "kru sisa" (penjaga + mantan staf). §5 dan §7.4 menyesuaikan; nama resepsionis di contoh ARCHITECT diganti |
| 0.6 | 2026-11-29 | §7.5 rantai petunjuk ditetapkan (bukan Usulan): 5 butir per babak, menutup 2 simpul analisis; bukti bau busuk diganti karat/apek/anyir listrik; arsip dijelaskan sebagai kotak milik kru sisa |
| 0.7 | 2026-11-30 | D0.1: keputusan dari `GOVERNANCE.md` masuk ke §15 (poin 7 lisensi kode GPL-3.0, poin 8 hosting GitHub); bagian "Masih terbuka" diperjelas batas lingkupnya — font masih asumsi (`MILESTONES.md` bagian 8), pertanyaan teknis ada di `ARCHITECT.md` bagian 13, lisensi cerita/aset terbuka (`GOVERNANCE.md` bagian 9.2), dan misteri canon ditegaskan bukan daftar terbuka. D0.2: rujukan §16 diverifikasi (salah tulis `GONERVANCE.md` sudah tidak ada sejak draf 0.3) dan dilengkapi `DESIGN.md`, `PRODUCT.md`, `LICENSE`, serta catatan bahwa `design-token.json` dan `LICENSE` berada di akar repositori |
| 0.8 | 2026-12-07 | §7.4 alur babak disesuaikan dengan implementasi yang sudah rampung (keputusan pemilik): **babak 4 = Analisis bukti, babak 5 = Basement parkir** (sebelumnya terbalik). Alasan: basement berfungsi sebagai konfirmasi simpul lokasi jangkar, jadi pemain menyimpulkan di papan kasus lebih dulu; gate basement mensyaratkan seluruh bukti area riset **dan** simpulan `benar` (tanpa deadlock). §6 "Mekanik kunci" butir gerbang progres ikut disesuaikan (dari "jumlah bukti minimum" menjadi "seluruh bukti area sebelumnya + simpulan `benar`"), dan label babak pada tabel §7.5 diperbaiki (`5. Basement`). Tidak ada perubahan canon §7.1/§7.6 |
| 0.9 | 2026-12-08 | §7.6 mendapat **jalur menghentikan kasus** (keputusan pemilik): ponsel di papan dapat ditekan kapan saja untuk melapor bahwa IHM tidak bisa menangani kasus. Jalur ini dicatat sebagai ending `c01_menyerah`, **tanpa** laporan penyelesaian dan **tanpa** pencairan bayaran; tiga ending penyelesaian tetap berlaku dan urutan babak §7.4 tidak berubah |
