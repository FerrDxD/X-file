## Angka penyeimbang M2 (ARCHITECT bagian 6.3). Semua angka di satu tempat.
## Priority negatif: dipakai sebagai nilai default argumen saat init (mis. n=RASIO_PENALTI_SALAH).

define -100 RASIO_MAKS = 100
define -100 RASIO_AWAL = 100
## Penalti simpulan analisis yang salah (M7.2; ARCHITECT 7.7). Diperkuat dari
## 10 menjadi 25 (seperempat bar, sama dengan keputusan terburu-buru lantai
## atas) supaya kesalahan membaca bukti terasa: satu salah -> 75, dua -> 50,
## tiga -> 25 (di bawah RASIO_AMBANG_RENDAH 30: memicu blackout),
## empat -> 0 (habis: memicu ending buruk lewat meteran).
define -100 RASIO_PENALTI_SALAH = 25
define -100 RASIO_AMBANG_RENDAH = 30
define -100 TAKUT_MAKS = 100
define -100 TAKUT_AWAL = 0
define -100 TAKUT_PER_AKSI = 2
define -100 TAKUT_PER_FIRASAT = 8
define -100 TAKUT_AMBANG_TINGGI = 70
## Keputusan investigasi lantai atas (branch choice): keputusan metodis
## memulihkan rasionalitas, keputusan terburu-buru menurunkannya (M9.4,
## keputusan pemilik proyek 2026-12-06).
## Nilai 2026-12-07 (debugging pemilik: "-8 tidak terasa"): meteran mulai 100
## dan bar tidak menampilkan angka, jadi 8% dari lebar bar praktis tak terbaca.
## Sekarang tiap keputusan terburu-buru -25 (seperempat bar) dan tiap keputusan
## metodis +10. Scene ini punya TIGA titik keputusan, jadi:
##   3x terburu-buru          -> 100 - 75 = 25  -> di bawah RASIO_AMBANG_RENDAH
##                               (30): memicu blackout
##   2 terburu-buru, 1 metodis -> 100 - 50 + 10 = 60
##   1 terburu-buru, 2 metodis -> 100 - 25 + 20 = 95
## Pemulihan sengaja lebih kecil dari penalti: satu keputusan metodis tidak
## menghapus satu keputusan terburu-buru. Nilai mentok di RASIO_MAKS, jadi
## keputusan metodis saat meteran masih penuh tidak mengubah apa pun (bukan bug;
## tidak ada ruang untuk pulih).
define -100 RASIO_KEPUTUSAN_BENAR = 10
define -100 RASIO_KEPUTUSAN_SALAH = 25
## Keputusan basement (M9.6; disetujui pemilik proyek 2026-12-07). Momen gelap
## basement menaikkan ketakutan sekali (atmosferik, dipanen sekali lewat flag),
## dan tiap urutan panel listrik yang keliru memicu gangguan yang menaikkan
## ketakutan lebih kecil lalu pemain mengulang (tanpa soft-lock).
define -100 TAKUT_BASEMENT_GELAP = 10
define -100 TAKUT_BASEMENT_LISTRIK_SALAH = 6
## Keputusan terburu-buru di branch choice kasus 2 (rumah warga & rumah
## sesepuh, spec kasus 2 §6): setara TAKUT_PER_FIRASAT (8).
define -100 TAKUT_BRANCH = 8
