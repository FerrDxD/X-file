## Data kasus 1 (M9.1/M9.4). Diisi saat init (prioritas 0) supaya registry dan
## fungsi def_* dari core (init -40) sudah siap. Tidak diubah saat runtime.
##
## Irisan Task 1: bukti dan hotspot buku keluhan. Bukti kedua, firasat, dan
## analisis menyusul di task berikutnya.

init python:
    def_bukti(
        "c01_keluhan_tamu",
        "Buku keluhan lama",
        "Catatan tamu 2008-2013: lampu berkedip dan hawa dingin muncul bersamaan, "
        "lalu isu \"hotel terkutuk\" mulai ditulis di margin.",
        "c01_lobi")

    def_bukti(
        "c01_kehilangan_2008",
        "Kehilangan 2008",
        "Cerita kru sisa: gangguan listrik makin sering sejak 2008, dan sekitar "
        "waktu itu ada orang hilang di sekitar hotel yang kasusnya tidak pernah jelas.",
        "c01_lobi")

    def_hotspot("c01_lobi", "buku_keluhan", (420, 610, 260, 140), "c01_lobi_buku_keluhan")
    def_hotspot("c01_lobi", "penjaga", (900, 560, 380, 200), "c01_lobi_penjaga")
    def_hotspot("c01_lobi", "housekeeping", (1240, 520, 320, 220), "c01_lobi_housekeeping")

    ## Firasat lobi: makin sering dipakai, makin spesifik. Versi samar dipakai
    ## saat ketakutan tinggi (mekanisme firasat.rpy), jadi teksnya sengaja tidak
    ## menambah jawaban baru.
    def_firasat(
        "c01_lobi",
        "Ada sesuatu yang tertinggal di lantai ini. Bukan benda.",
        "Aku tidak yakin. Mungkin hanya gedung tua.")
    def_firasat(
        "c01_lobi",
        "Dinginnya bukan dari AC. Rasanya seperti ada yang menunggu.",
        "Ada sesuatu. Aku tidak bisa menjelaskannya.")
    def_firasat(
        "c01_lobi",
        "Ada yang pernah terjadi di bawah sini. Lantainya... mengingatnya.",
        "Jangan turun dulu. Aku belum siap.")
