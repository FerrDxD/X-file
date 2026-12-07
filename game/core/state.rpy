## State inti M2 (ARCHITECT bagian 6.1). Semua yang berubah wajib `default`
## agar ikut save dan rollback.

default rasionalitas = Meter(RASIO_AWAL, 0, RASIO_MAKS)
default ketakutan = Meter(TAKUT_AWAL, 0, TAKUT_MAKS)
default bukti_ditemukan = set()
default aksi_di_lokasi = 0

## Lokasi yang sedang disurvei; diisi pemanggil sebelum `call investigasi_lokasi`.
default lokasi_survei = ""

## Flag konten kasus 1: dialog pembuka lobi hanya sekali. Kunjungan berikutnya
## lewat papan navigasi langsung masuk survei (M9.4, 2026-12-02).
default c01_lobi_diperkenalkan = False

## Flag konten kasus 1: dialog pembuka lantai atas hanya sekali.
default c01_lantai_atas_diperkenalkan = False

## Flag konten kasus 1: scene lantai atas sudah selesai; membuka Ruang Arsip
## di papan (pembukaan progresif M9.5, 2026-12-07).
default c01_lantai_atas_selesai = False

## Flag konten kasus 1: scene Ruang Arsip (riset) dialog pembuka hanya sekali.
default c01_ruang_arsip_diperkenalkan = False

## Flag konten kasus 1: dialog pembuka basement (gelap) hanya sekali; momen
## ketakutan atmosferik dipanen sekali lewat flag ini (anti panen ulang).
default c01_basement_diperkenalkan = False

## Flag konten kasus 1: scene basement selesai (jangkar terkonfirmasi di lokasi).
## Membuka basement memicu penyelesaian kasus 1 otomatis (`c01_b6_penyelesaian`).
default c01_basement_selesai = False

## Flag konten kasus 1: scene penyelesaian kasus 1 (b6) sudah dijalankan;
## ending dipilih + dicatat. Mencegah penyelesaian diulang.
default c01_kasus_selesai = False

## Hasil dari cek_ambang(); hanya dibaca oleh pemanggil (ARCHITECT 7.10).
default status_rasio = "normal"
default status_takut = "normal"

## Ambang yang sudah pernah tercapai, supaya tiap ambang hanya terdeteksi sekali.
default ambang_tercapai = set()

## Hitungan pemakaian Tanya Lily per lokasi (ARCHITECT 6.1, dipakai M4).
default firasat_dipakai = {}

## Ukuran teks pemain (A10). Dipindah ke sini dari screens.rpy pada M2.
default ukuran_teks = "sedang"
