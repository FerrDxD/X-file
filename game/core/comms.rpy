## Telepon/pesan koordinator (FR-17, M6.1-M6.2; ARCHITECT 7.8, kontrak 7.10).
## Konten kasus memanggil pesan() dan telepon(). Semua percakapan dicatat ke
## riwayat_pesan (default, ikut save dan rollback). Koordinator TIDAK punya
## sprite dan tanpa nama — hanya sebutan "Koordinator" (PRD bagian 15, AGENTS
## 7.1); modul ini tidak membuat karakter atau nama baru.
##
## Pemisahan pola M4: catat_pesan() murni logika (bisa diuji tanpa interaksi),
## pesan()/telepon() lapisan tampilan yang memanggil renpy.say.

default riwayat_pesan = []

init python:
    ## Pemetaan pengirim ke karakter yang sudah terdefinisi (characters.rpy).
    ## Tidak ada karakter baru di sini; pengirim tak dikenal tampil tanpa nama.
    COMMS_KARAKTER = {
        "koordinator": koordinator,
        "zayn": z,
        "lily": l,
    }

    def catat_pesan(jenis, pengirim, teks):
        ## Catat satu percakapan ke riwayat. Murni logika, tanpa tampilan.
        entri = (jenis, pengirim, teks)
        riwayat_pesan.append(entri)
        return entri

    def pesan(pengirim, teks):
        ## Pesan teks: dicatat lalu tampil sebagai dialog biasa.
        catat_pesan("pesan", pengirim, teks)
        renpy.say(COMMS_KARAKTER.get(pengirim), teks)
        return True

    def telepon(pengirim, teks):
        ## Panggilan: dicatat, indikator panggilan tampil selama percakapan,
        ## lalu ditutup. Koordinator tetap tanpa sprite — hanya indikator teks.
        catat_pesan("telepon", pengirim, teks)
        renpy.show_screen("panggilan", pengirim=pengirim)
        renpy.say(COMMS_KARAKTER.get(pengirim), teks)
        renpy.hide_screen("panggilan")
        return True

    def riwayat_terbalik():
        ## Riwayat terbaru di atas, untuk layar pesan.
        return list(reversed(riwayat_pesan))
