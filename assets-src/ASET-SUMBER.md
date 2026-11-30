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

## 2. Gambar dan audio (belum ada aset, tabel disiapkan sejak awal)

| Berkas | Jenis | Asal | Alat/pembuat | Lisensi | Tanggal | Penyunting | Keterangan |
|---|---|---|---|---|---|---|---|
| — | bg | | | | | | |
| — | sprite | | | | | | |
| — | ui | | | | | | |
| — | audio | | | | | | |

### Lembar rujukan karakter (ADA, catatan sumber belum lengkap)

Kedua berkas di bawah adalah **lembar rujukan karakter** (turnaround: depan, samping,
belakang, ekspresi, detail seragam) — **bukan** sprite siap-pakai. Sesuai keputusan
pemilik proyek, keduanya tinggal di `assets-src/` sebagai acuan gaya untuk M10; sprite
per-ekspresi dibuat kemudian dengan catatan sumbernya sendiri.

| Berkas | Ukuran | Dimensi | SHA256 | Asal | Alat | Lisensi | Tanggal | Penyunting |
|---|---|---|---|---|---|---|---|---|
| `Zayn P. Character.webp` | 81.672 B | 941 × 1672 | `667691CCEACC494AA72C2751A773B771A49A46008D9EF7DB2CE5C2BCCFEC00D2` | — | — | — | 2026-12-01 | pemilik proyek |
| `Lithia S. Character.webp` | 79.848 B | 941 × 1672 | `D46CDF2267A38234920DFCD188FED6621E8B4B855F79DF9770D2A4C0E482AF0F` | — | — | — | 2026-12-01 | pemilik proyek |

**Kolom yang WAJIB diisi pemilik proyek sebelum berkas ini di-commit:**

1. **Asal** — dibuat langsung, hasil generatif, atau adaptasi dari karya lain.
2. **Alat** — bila generatif, nama alat dan versinya; ini kewajiban pengungkapan
   `GOVERNANCE.md` bagian 8.2, bukan formalitas.
3. **Lisensi** — hak cipta penuh, CC, atau lainnya; menentukan apakah boleh masuk
   build dan bagaimana dikreditkan.
4. **Suntingan manual** — apa yang diubah setelah hasil awal (kalau ada).

Sampai keempat kolom itu terisi, berkas keduanya **tidak di-commit**. Aturannya sama
seperti font: `AGENTS.md` bagian 8 melarang aset tanpa catatan sumber.

**Materi merek yang terbaca dari kedua lembar ini dan BELUM ada di dokumen mana pun**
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