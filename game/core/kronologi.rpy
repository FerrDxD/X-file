## Urutan kronologi (M9.5 b3_riset; mekanik baru disetujui pemilik proyek
## 2026-12-07, catatan R5 MILESTONES). Lantai atas = branch choice, lobi =
## hotspot; ruang arsip = susun kartu kejadian dalam urutan waktu.
##
## kronologi.rpy adalah PEMILIK TUNGGAL protokol mekanik ini: evaluasi murni
## `evaluasi_kronologi`, rendering di `ui/screen_kronologi.rpy`, konten kasus
## (kartu, kunci urutan, bukti, narasi) memilikinya di `game/cases/`.
## Tidak mengubah meteran, tidak menghitung ambang (R2); pemberian bukti lewat
## `temukan_bukti()` di `core/evidence.rpy`.

init -40 python:
    def evaluasi_kronologi(urutan, kunci):
        ## Murni logika: urutan id kartu sama persis dengan kunci yang ditetapkan
        ## konten kasus, sama urutannya. Tidak ada efek samping.
        return list(urutan) == list(kunci)


## Urutan kartu yang sedang disusun pemain (id kartu, dalam urutan klik).
## `default` supaya ikut save/rollback; kosongkan sebelum `call screen kronologi`.
default kronologi_urutan = []
