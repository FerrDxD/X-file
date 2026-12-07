## Angka penyeimbang M2 (ARCHITECT bagian 6.3). Semua angka di satu tempat.
## Priority negatif: dipakai sebagai nilai default argumen saat init (mis. n=RASIO_PENALTI_SALAH).

define -100 RASIO_MAKS = 100
define -100 RASIO_AWAL = 100
define -100 RASIO_PENALTI_SALAH = 10
define -100 RASIO_AMBANG_RENDAH = 30
define -100 TAKUT_MAKS = 100
define -100 TAKUT_AWAL = 0
define -100 TAKUT_PER_AKSI = 2
define -100 TAKUT_PER_FIRASAT = 8
define -100 TAKUT_AMBANG_TINGGI = 70
## Keputusan investigasi lantai atas (branch choice): keputusan metodis
## memulihkan rasionalitas, keputusan terburu-buru menurunkannya (M9.4,
## keputusan pemilik proyek 2026-12-06). Modest supaya scene ini tidak bisa
## menjatuhkan rasionalitas ke ambang rendah/habis pada kunjungan pertama.
define -100 RASIO_KEPUTUSAN_BENAR = 5
define -100 RASIO_KEPUTUSAN_SALAH = 8
## Keputusan basement (M9.6; disetujui pemilik proyek 2026-12-07). Momen gelap
## basement menaikkan ketakutan sekali (atmosferik, dipanen sekali lewat flag),
## dan tiap urutan panel listrik yang keliru memicu gangguan yang menaikkan
## ketakutan lebih kecil lalu pemain mengulang (tanpa soft-lock).
define -100 TAKUT_BASEMENT_GELAP = 10
define -100 TAKUT_BASEMENT_LISTRIK_SALAH = 6
