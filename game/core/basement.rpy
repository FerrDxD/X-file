## Mekanik basement/area4 (M9.6; disetujui pemilik proyek 2026-12-07): tiga
## interaksi yang dijadikan satu rangkaian, dan BERBEDA dari lobi (hotspot),
## lantai atas (branch choice), dan ruang arsip (kronologi):
##   1. Senter / gelap  -> ruang basement gelap; pemain "menyinari" pintu untuk
##      melihat nama ruangnya (reveal-by-tap, bukan hotspot yang selalu terlihat).
##   2. Cocokkan denah  -> dari ruang yang tersinari, pemain memilih pintu yang
##      TIDAK ada di denah resmi (ruang listrik diakali) — memakai bukti arsip.
##   3. Matikan listrik -> urutan memutus panel agar ruang listrik aman dimasuki.
##
## Modul ini PEMILIK TUNGGAL evaluasi basement: murni logika, tidak mengubah
## meteran, tidak menampilkan apa pun (R2/R3). Rendering di ui/screen_basement.rpy;
## konten kasus (pintu, panel, kunci, narasi) di cases/case01/b4_basement.rpy.
## Salah urutan listrik = momen gangguan (konten memanggil tambah_ketakutan lewat
## API meteran M2), retry tanpa soft-lock.

init -40 python:
    ## Id cadangan aksi basement (protokol kawat layar basement). Pemilik
    ## tunggal: modul ini, agar id tak tersebar di layar dan konten.
    BASEMENT_KELUAR = "keluar"

    def evaluasi_denah(pilihan, ruang_benar):
        ## True bila pemain memilih pintu yang TIDAK ada di denah resmi
        ## (ruang listrik diakali). Murni: pilihan == ruang_benar.
        return pilihan == ruang_benar

    def evaluasi_urutan_listrik(urutan, kunci):
        ## True bila urutan memutus panel tepat sama dengan kunci (urutan aman
        ## mematikan arus: utama -> cadangan/genset -> sisa dengung). Pemain
        ## harus memutus semua, tidak kurang tidak lebih, sesuai kunci.
        return list(urutan) == list(kunci)
