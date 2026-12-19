# Catatan Sumber Aset — Berkas Mistis

Template dan catatan asal-usul **semua** aset yang masuk `game/` (gambar, audio, font).
Kewajibannya ada di `docs/AGENTS.md` bagian 8 dan `docs/GOVERNANCE.md` bagian 8:

- Setiap aset punya catatan sumber: **asal, alat/pembuat, tanggal, dan penyunting**.
- Aset mentah disimpan di `assets-src/`, **bukan** di `game/`.
- Tidak boleh ada aset berhak cipta pihak lain tanpa lisensi yang jelas dan tercatat.
- Font tidak boleh dimasukkan tanpa catatan lisensi; nama font di `design-token.json`
  (Inter, Merriweather, JetBrains Mono) masih **asumsi** sampai keputusan final di M10.

---

## 1. Font (lengkap — cocok hash, lisensi tercatat)

Asal: bundel unduhan **Google Fonts** (variable font), disimpan pemilik proyek di
`C:\Users\Hype GLK\Downloads\Inter,JetBrains_Mono,Merriweather\<keluarga>\`.
Setiap keluarga membawa `README.txt` dan `OFL.txt`; teks lisensi lengkap disalin ke
`assets-src/font-lisensi/`. Berkas dipakai **apa adanya** — tidak ada suntingan.

| # | Berkas di `game/font/` | Ukuran | SHA256 | Asal | Lisensi | Tanggal | Penyunting | Catatan |
|---|---|---|---|---|---|---|---|---|
| 1 | `Inter-VariableFont_opsz,wght.ttf` | 874.708 B | `0BE2399EA925F1F83FF974764761DA9860EC50742ED29A5D4C1FFD0C5C7AC3A8` | Google Fonts, keluarga Inter (`rsms/inter`) | **SIL OFL 1.1** (`OFL-Inter.txt`) | 2026-11-30 | pemilik proyek (tanpa suntingan) | Sumbu `opsz,wght`. Copyright 2020 The Inter Project Authors. |
| 2 | `JetBrainsMono-VariableFont_wght.ttf` | 189.028 B | `192A3158A926768D1FA520164F0FB0F40A6AD085435AA854E43EB14CB40D1AAB` | Google Fonts, keluarga JetBrains Mono (`JetBrains/JetBrainsMono`) | **SIL OFL 1.1** (`OFL-JetBrainsMono.txt`) | 2026-11-30 | pemilik proyek (tanpa suntingan) | Sumbu `wght`. Copyright 2020 The JetBrains Mono Project Authors. |
| 3 | `Merriweather-VariableFont_opsz,wdth,wght.ttf` | 4.598.556 B | `74F80C64C921EFA4557BE52E76608B25A36CB7EE8E9AAF1EC505DEB408EFE6A5` | Google Fonts, keluarga Merriweather (`EbenSorkin/Merriweather4`) | **SIL OFL 1.1** (`OFL-Merriweather.txt`) | 2026-11-30 | pemilik proyek (tanpa suntingan) | Sumbu `opsz,wdth,wght`. Copyright 2020 The Merriweather Project Authors, **dengan Reserved Font Name "Merriweather"**. |

Hash SHA256 di atas identik dengan berkas di folder sumber (diverifikasi 2026-11-30),
jadi yang masuk `game/` adalah berkas asli, bukan turunan.

### Kewajiban OFL 1.1 yang harus dipenuhi kelak

Lisensi ini **bukan** "bebas tanpa syarat". Catatan untuk milestone berikutnya:

1. **Atribusi wajib.** Saat build dirilis, lisensi dan pemberitahuan hak cipta font harus
   ikut (layar kredit dalam game atau halaman itch.io). Belum ada tempatnya —
   jadwalkan di **M1** (layar kredit) atau **M12** (halaman rilis), jangan sampai terlewat.
2. **Reserved Font Name.** Versi turunan tidak boleh memakai nama "Merriweather"
   (dan nama lain yang ditentukan pemegang hak cipta). Projek ini memakai berkas asli
   tanpa diubah, jadi aman.
3. **Tidak boleh menjual font itu sendiri.** Font tidak boleh dijual berdiri sendiri;
   memakainya sebagai bagian build game diperbolehkan.
4. **Bobot build.** Merriweather ~4,5 MB dan Inter ~0,9 MB. Tiru batas "file >50MB tidak
   di-cache" (`ARCHITECT.md` bagian 3) saat menambah aset lain; bila bobot jadi masalah
   (M10.5), opsi mengganti variable font dengan static weight sudah tersedia di folder
   sumber (`static/`) dan cukup dicatat ulang di tabel ini.

Berkas `static/` dan `README.txt` di folder sumber sengaja **tidak** disalin ke repo:
hanya berkas siap-build yang masuk `game/` (`AGENTS.md` bagian 5). Bila font final berganti,
catat berkas baru di tabel ini dan hapus yang lama.

---

## 2. Gambar dan audio (belum ada aset produksi, tabel disiapkan sejak awal)

| Berkas | Jenis | Asal | Alat/pembuat | Licen | Tanggal | Penyunting | Keterangan |
|---|---|---|---|---|---|---|---|
| `menu-utama.webp`, `hotel.webp`, `lobi.webp`, `lantai-atas.webp`, `kamar-207.webp`, `ruang-arsip.webp`, `basement.webp`, `ruang-listrik.webp` → `game/images/bg/` | bg | disediakan pemilik proyek di `assets-src/` | dipakai apa adanya; disalin ke folder siap-build, tanpa konversi/suntingan | belum dicatat | 2026-12-08 (lobi: 2026-12-18) | asisten AI (penyalinan mekanis); menu utama: asisten AI (downscale 1920x1080 via Pillow 11.3.0, LANCZOS, WebP q95) | Hanya untuk latar; bukan foto polaroid/papan investigasi. `menu-utama.webp` menjadi `bg_menu_utama.webp` (netral lintas kasus), sisanya `bg_c01_*`. Lobi dipasang 2026-12-18 untuk babak 2 (`bg_c01_lobi.webp`); hotspot disesuaikan dengan objek pada gambar. `hotel` dipakai untuk briefing dan laporan; koordinator tetap berlatar hitam. |
| `spr_zayn_default.webp`, `spr_lily_default.webp` | sprite | dibuat sendiri oleh pemilik proyek | mengikuti lembar rujukan; konversi WebP via Pillow | CC-BY | 2026-12-06 | pemilik proyek; asisten AI (konversi) | detail + hash di sub-bagian "Sprite karakter siap-pakai" di bawah |
| `spr_suhendra_default.webp` → `game/images/sprite/` | sprite | dibuat sendiri oleh pemilik proyek | belum dicatat | belum dicatat (menunggu keputusan pemilik) | 2026-12-18 | pemilik proyek | WebP 1024 x 1536, 89.854 B, SHA256 `F5CFB56795DBC9FC8153443ADD27BC4CD7C9AE4117902704B528C23416B6A984`. Sprite NPC/klien kasus 1. Berkas mentah (PNG) belum disediakan di `assets-src/`; hanya berkas siap-build yang ada. |
| — | ui | | | | | | |
| `game/audio/ambient/dengung_basement.ogg`, `game/audio/sfx/lampu_kedip.ogg`, `game/audio/sfx/getar_listrik.ogg`, `game/audio/sfx/pintu_banting.ogg` | audio | dibuat sendiri (sintesis nada lewat skrip Python `wave`/`math`, tanpa sumber luar) | asisten AI; konversi ke Ogg Vorbis via soundfile 0.14.0 (libsndfile 1.2.2) | belum dicatat (menunggu keputusan pemilik) | 2026-12-18 | asisten AI | Ogg Vorbis mono 22.050 Hz, 16-bit. Dengung ambient 6 detik (dibuat untuk loop), tiga efek suara pendek. Format Ogg dipilih agar cocok untuk build web (ARCHITECT §8.5); sumber WAV sintesis tidak disimpan di `game/`. Memenuhi PRD §11 "efek kelistrikan dan ambient dibuat sendiri". |
| `game/audio/ambient/amb_malam_kampung.ogg`, `game/audio/sfx/sfx_ketukan_kaca.ogg`, `game/audio/sfx/sfx_gali_tanah.ogg` | audio (kasus 2) | dibuat sendiri (sintesis nada dan noise lewat skrip Python numpy 2.5.5, tanpa sumber luar) | asisten AI; ekspor Ogg Vorbis via soundfile 0.14.0 (libsndfile 1.2.2) | belum dicatat (menunggu keputusan pemilik) | 2026-12-19 | asisten AI | Ogg Vorbis mono 22.050 Hz, 16-bit. Ambient malam kampung (jangkrik, angin, gonggongan jauh) 11 detik dengan sambungan loop; ketukan kaca 3 kali 1,7 detik; gali tanah 2,8 detik (lima cangkulan). Sesuai spec kasus 2 §12. Dipakai di `b2_kandang`/`b3_rumah_warga`/`b5_kebun` (ambient, sejak variasi 2026-12-19 `amb_malam_kampung` khusus kandang) dan `b3_rumah_warga`/`c02_kebun_gali` (SFX). Sumber WAV sintesis tidak disimpan di `game/`. |
| `game/audio/ambient/amb_rumah_malam.ogg`, `game/audio/ambient/amb_kebun_malam.ogg`, `game/audio/sfx/sfx_pintu_ketuk.ogg` | audio (kasus 2, variasi lokasi) | dibuat sendiri (sintesis nada dan noise lewat skrip Python numpy 2.5.5, tanpa sumber luar) | asisten AI; ekspor Ogg Vorbis via soundfile 0.14.0 (libsndfile 1.2.2) | belum dicatat (menunggu keputusan pemilik) | 2026-12-19 | asisten AI | Ogg Vorbis mono 22.050 Hz, 16-bit. `amb_rumah_malam` 9 detik (suara luar teredam dinding, jam dinding, kayu mengerak; loop) untuk `b3_rumah_warga`; `amb_kebun_malam` 11 detik (angin dedaunan, drone rendah, jangkrik jarang, dahan patah, gonggongan jauh; loop) untuk `b5_kebun`; `sfx_pintu_ketuk` 1,4 detik (tiga ketuk pintu kayu) untuk pembuka `b3_rumah_warga` dan `b4_rumah_sesepuh`. Sumber WAV sintesis tidak disimpan di `game/`. |

### Lembar rujukan karakter (catatan sumber SUDAH dicatat pemilik proyek)

Kedua berkas di bawah adalah **lembar rujukan karakter** (turnaround: depan, samping,
belakang, ekspresi, detail seragam), **bukan** sprite siap-pakai. Sesuai keputusan
pemilik proyek, keduanya tinggal di `assets-src/` sebagai acuan gaya untuk M10; sprite
per-ekspresi dibuat kemudian dengan catatan sumbernya sendiri.

| Berkas | Ukuran | Dimensi | SHA256 | Asal | Alat | Licen | Tanggal | Penyunting |
|---|---|---|---|---|---|---|---|---|
| `Zayn P. Character.webp` | 81.672 B | 941 x 1672 | `667691CCEACC494AA72C2751A773B771A49A46008D9EF7DB2CE5C2BCCFEC00D2` | figur generatif; seragam dibuat sendiri | DALL-E via ChatGPT (model gpt-6-sol); seragam via Canva | CC (varian belum ditentukan) | 2026-12-01 | pemilik proyek, tanpa suntingan manual |
| `Lithia S. Character.webp` | 79.848 B | 941 x 1672 | `D46CDF2267A38234920DFCD188FED6621E8B4B855F79DF9770D2A4C0E482AF0F` | figur generatif; seragam dibuat sendiri | DALL-E via ChatGPT (model gpt-6-sol); seragam via Canva | CC (varian belum ditentukan) | 2026-12-01 | pemilik proyek, tanpa suntingan manual |

**Pengungkapan generatif (kewajiban `GOVERNANCE.md` bagian 8.2): TERPENUHI.** Alat,
tanggal, dan status suntingan manual (tidak ada) sudah tercatat di tabel. Pengungkapan
yang sama harus muncul juga di halaman rilis M12, bukan hanya di repo.

**Catatan asal yang lebih terinci menurut pemilik proyek:** keduanya menggabungkan dua
asal, jadi jangan disederhanakan menjadi "generatif" saja: **rancangan seragam dibuat
sendiri lewat Canva**, sedangkan **figur karakternya hasil generatif**.

**Yang MASIH terbuka sebelum aset ini boleh masuk build (M10/M12) — bukan sebelum masuk repo:**

1. **Varian CC belum ditentukan.** "CC" saja tidak cukup: CC0, CC-BY, CC-BY-SA,
   CC-BY-NC punya konsekuensi berbeda, khususnya apakah orang lain boleh memakai ulang
   secara komersial dan apakah karya turunan wajib berlisensi sama. `GOVERNANCE.md`
   bagian 9.2 (lisensi aset) dan bagian 14 butir 1 masih terbuka, dan bagian 9 melarang
   klaim lisensi selama itu belum diputuskan. Karena itu tabel menulis
   "CC (varian belum ditentukan)" bukan menebak variannya.
2. **Ketentuan alat generatif.** Figur berasal dari DALL-E; hak dan batas pemakaian
   ditentukan ketentuan penyedia alat, bukan hanya pilihan pemilik proyek. Saya bukan
   penasihat hukum dan `GOVERNANCE.md` bagian 8.3 sendiri menyarankan berkonsultasi
   bila perlu — ini dicatat untuk diperiksa, bukan saya putuskan.

### Materi merek yang terbaca dari kedua lembar ini dan BELUM ada di dokumen mana pun

(dicatat sebagai temuan, belum dipakai di layar mana pun):

- **Logo IHM** — ikon mata di dalam bentuk berlian/hexagon + tulisan "IHM"
  ("INVESTIGASI HAL MISTIS"), warna biru (`#3B82F6`, sama dengan token meteran
  rasionalitas) dengan garis bawah emas.
- **Tagline** — "Menyelidiki, Memahami, Mengungkap." (bahasa Indonesia).
- **Seragam IHM** — kemeja hitam lengan panjang, papan nama bertuliskan nama
  ("Zayn P." / "Lithia S."), kartu ID bergantung di leher, patch bendera Merah-Putih
  di bahu kanan, celana kargo hitam, sepatu putih.
- **Ukuran tubuh** — dicantumkan di tiap lembar: Zayn TB 183 cm, BB 78 kg, LD 108 cm,
  LP 82 cm, LS 118 cm; Lithia TB 163 cm, BB 48 kg, LD 90 cm, LP 56 cm, LL 82 cm.

Ketiga kategori pertama (logo, tagline, unsur seragam) layak diputuskan pemilik proyek:
apakah masuk `PRODUCT.md` sebagai komitmen merek, dan apakah butuh token sendiri.
Angka ukuran tubuh bersifat fakta karakter, bukan premis — tidak mengubah canon
`PRD.md` bagian 5 (latar belakang tetap samar).

Aset generatif (lihat `GOVERNANCE.md` bagian 8.2) wajib mencatat: alat yang dipakai,
tanggal, suntingan manual yang dilakukan, dan varian terpilih disimpan di `assets-src/`.
Penggunaan aset generatif harus diungkapkan di repositori dan di halaman rilis.

### Sprite karakter siap-pakai (default, M10.1)

Dua sprite di bawah adalah **sprite berdiri netral** untuk ditampilkan saat Zayn dan
Lily berbicara di adegan. Dibuat sendiri oleh pemilik proyek **mengikuti lembar
rujukan karakter** di atas (bukan hasil generatif langsung dengan alat baru):
figur dan seragam diturunkan dari lembar rujukan `Zayn P. Character.webp` /
`Lithia S. Character.webp`, lalu dirapikan secara manual oleh pemilik proyek.

Karena itu pengungkapan generatif pada lembar rujukan **tetap berlaku** untuk sprite
ini (akar gambarnya generatif DALL-E + seragam Canva): alat asal, tanggal, dan status
suntingan manual sudah tercatat di tabel lembar rujukan di atas dan tetap harus
diungkapkan di halaman rilis M12.

| Berkas | Ukuran | Dimensi | SHA256 | Asal | Alat | Licen | Tanggal | Penyunting |
|---|---|---|---|---|---|---|---|---|
| `assets-src/zayn-default.png` (mentah) | 1.211.906 B | 1024 x 1536 | `73A54AA8FD9F815DB0DCDFFD83C08585ABA80B69466EC24CBE1A0D53CAA0126D` | dibuat sendiri oleh pemilik proyek | mengikuti lembar rujukan `Zayn P. Character.webp`; tanpa alat pembuat baru | **CC-BY** | 2026-12-06 | pemilik proyek, tanpa suntingan manual tambahan |
| `assets-src/lily-default.png` (mentah) | 1.577.569 B | 1601 x 2400 | `94704D3AD4436CC137489DFC6DA4642F51D856B7F943A40F6B5E432A583C64F5` | dibuat sendiri oleh pemilik proyek | mengikuti lembar rujukan `Lithia S. Character.webp`; tanpa alat pembuat baru | **CC-BY** | 2026-12-06 | pemilik proyek, tanpa suntingan manual tambahan |
| `game/images/sprite/spr_zayn_default.webp` (final) | 351.808 B | 1024 x 1536 | `9E13E31227A8078201F9B0FDADAC93E53ED66C0769E7B171B3F4BC284AB83B37` | turunan dari `assets-src/zayn-default.png` | konversi WebP lossless via Pillow 11.3.0 | **CC-BY** | 2026-12-06 | asisten AI, konversi mekanis tanpa suntingan manual |
| `game/images/sprite/spr_lily_default.webp` (final) | 790.258 B | 1601 x 2400 | `6F027C8E4E834610B0932AF12A565A9DA03EF3C99B655A61167F6E6DAC8FE28D` | turunan dari `assets-src/lily-default.png` | konversi WebP lossless via Pillow 11.3.0 | **CC-BY** | 2026-12-06 | asisten AI, konversi mekanis tanpa suntingan manual |

**Keputusan pemilik proyek (2026-12-06):** varian lisensi kedua sprite (dan turunan
WebP-nya) ditetapkan **CC-BY**; ini menyelesaikan butir 1 dari daftar "MASIH terbuka"
untuk sprite. Butir 2 (ketentuan alat generatif DALL-E) tetap dicatat terbuka dan
bukan keputusan asisten AI — periksa ketentuan penyedia alat sebelum rilis.

**Catatan dimensi:** sprite karakter memang lebih tinggi dari 1080 px karena itu
bukan latar; batas "latar maksimum 1920x1080" (`ARCHITECT.md` bagian 3) hanya
berlaku untuk latar. Saat ditampilkan, Ren'Py menyesuaikan skala sprite ke layar.
