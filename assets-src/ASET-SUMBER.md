# Catatan Sumber Aset — Berkas Mistis

Template dan catatan asal-usul **semua** aset yang masuk `game/` (gambar, audio, font).
Kewajibannya ada di `docs/AGENTS.md` bagian 8 dan `docs/GOVERNANCE.md` bagian 8:

- Setiap aset punya catatan sumber: **asal, alat/pembuat, tanggal, dan penyunting**.
- Aset mentah disimpan di `assets-src/`, **bukan** di `game/`.
- Tidak boleh ada aset berhak cipta pihak lain tanpa lisensi yang jelas dan tercatat.
- Font tidak boleh dimasukkan tanpa catatan lisensi; nama font di `design-token.json`
  (Inter, Merriweather, JetBrains Mono) masih **asumsi** sampai baris lisensinya di bawah diisi.

> **Status: belum lengkap.** Baris berkolom `—` belum diisi dan **belum boleh** dipakai
> sebagai pembenaran. Ketiga berkas font di `game/font/` masih *untracked* dan tidak boleh
> di-commit sebelum kolom lisensinya terisi (lihat `MILESTONES.md` bagian 8 dan M10.2).

## Font (sudah ada di `game/font/`, lisensi belum dicatat)

| Berkas | Ukuran | SHA256 | Asal | Lisensi | Tanggal perolehan | Penyunting | Catatan |
|---|---|---|---|---|---|---|---|
| `Inter-VariableFont_opsz,wght.ttf` | 874.708 B | `0BE2399EA925F1F83FF974764761DA9860EC50742ED29A5D4C1FFD0C5C7AC3A8` | — | — | — | — | Variable font, sumbu `opsz,wght`. Cocokkan hash dengan berkas sumber resmi sebelum mengisi lisensi. |
| `JetBrainsMono-VariableFont_wght.ttf` | 189.028 B | `192A3158A926768D1FA520164F0FB0F40A6AD085435AA854E43EB14CB40D1AAB` | — | — | — | — | Variable font, sumbu `wght`. |
| `Merriweather-VariableFont_opsz,wdth,wght.ttf` | 4.598.556 B | `74F80C64C921EFA4557BE52E76608B25A36CB7EE8E9AAF1EC505DEB408EFE6A5` | — | — | — | — | Variable font, sumbu `opsz,wdth,wght`. Berkas terbesar (~4,5 MB) — tinjau bobot build web (M10.5). |

**Yang harus diputuskan pemilik proyek untuk tiap baris:**

1. **Asal unduhan** (misalnya `fonts.google.com`, rilis GitHub `rsms/inter@…`), lengkap dengan versi rilis.
2. **Lisensi** dan apakah izin penyematan/penyajian ulang dalam build web diperoleh.
3. **Tanggal perolehan** dan siapa yang mengunduh/menyunting.
4. Bila ingin mengganti variable font dengan static weight, catat alasannya di sini.

## Gambar dan audio (belum ada aset, tabel disiapkan sejak awal)

| Berkas | Jenis | Asal | Alat/pembuat | Lisensi | Tanggal | Penyunting | Keterangan |
|---|---|---|---|---|---|---|---|
| — | bg | | | | | | |
| — | sprite | | | | | | |
| — | ui | | | | | | |
| — | audio | | | | | | |

Aset generatif (lihat `GOVERNANCE.md` bagian 8.2) wajib mencatat: alat yang dipakai,
tanggal, suntingan manual yang dilakukan, dan varian terpilih disimpan di `assets-src/`.
Penggunaan aset generatif harus diungkapkan di repositori dan di halaman rilis.