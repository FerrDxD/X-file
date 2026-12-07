## Telepon/pesan koordinator (FR-17, M6.1-M6.2; ARCHITECT 7.8, kontrak 7.10).
## Kontrak pemanggilan (temuan tinjauan M6): konten kasus HANYA memanggil
## pesan() dan telepon() lewat statement `$` dari label saat runtime —
## mis. `$ telepon("koordinator", "...")` — agar pencatatan riwayat tercatat
## di checkpoint statement dan ikut rollback. JANGAN memanggilnya saat init
## (renpy.say membuka interaksi) dan jangan langsung dari action screen.
## Semua percakapan dicatat ke riwayat_pesan (default, ikut save dan rollback).
## Koordinator TIDAK punya sprite dan tanpa nama — hanya sebutan "Koordinator"
## (PRD bagian 15, AGENTS 7.1); modul ini tidak membuat karakter atau nama baru.
##
## Pemisahan pola M4: catat_pesan() murni logika (bisa diuji tanpa interaksi),
## pesan()/telepon() lapisan tampilan yang memanggil renpy.say.

default riwayat_pesan = []

init python:
    ## Pemetaan pengirim ke karakter yang sudah terdefinisi (characters.rpy).
    ## Tidak ada karakter baru di sini. Kunci di luar pemetaan tampil dengan
    ## karakter narrator (tanpa nama) — jangan mengarang nama baru (AGENTS 7.1).
    COMMS_KARAKTER = {
        "koordinator": koordinator,
        "zayn": z,
        "lily": l,
    }

    def catat_pesan(jenis, pengirim, teks):
        ## Catat satu percakapan ke riwayat. Murni logika, tanpa tampilan.
        ## Guard duplikat: pesan()/telepon() membuka interaksi (renpy.say),
        ## dan save di tengah interaksi lalu load menjalankan ulang statement
        ## `$`-nya — tanpa guard, entri tercatat dua kali (temuan tinjauan M6).
        entri = (jenis, pengirim, teks)
        if riwayat_pesan[-1:] != [entri]:
            riwayat_pesan.append(entri)
        return entri

    def pesan(pengirim, teks):
        ## Pesan teks: dicatat lalu tampil sebagai dialog biasa.
        entri = catat_pesan("pesan", pengirim, teks)
        renpy.say(COMMS_KARAKTER.get(pengirim), teks)
        return entri

    def telepon(pengirim, teks):
        ## Panggilan: dicatat, indikator panggilan tampil selama percakapan,
        ## lalu ditutup. Koordinator tetap tanpa sprite — hanya indikator teks.
        entri = catat_pesan("telepon", pengirim, teks)
        renpy.show_screen("panggilan", pengirim=pengirim)
        renpy.say(COMMS_KARAKTER.get(pengirim), teks)
        renpy.hide_screen("panggilan")
        return entri

    def mulai_panggilan(pengirim="koordinator"):
        ## Panggilan yang berlangsung beberapa kalimat (mis. penutup kasus):
        ## indikator panggilan ditahan sekali di awal percakapan. telepon()
        ## menampilkan lalu menyembunyikan indikator per kalimat, jadi untuk
        ## percakapan panjang indikatornya berkedip; pasangan ini menghindari
        ## itu. Pola pemakaian konten (dipanggil lewat `$` saat runtime):
        ##     $ mulai_panggilan("koordinator")
        ##     $ bicara_telepon("koordinator", "...")
        ##     z "..."                     # kalimat Zayn di dalam panggilan
        ##     $ akhiri_panggilan()
        ## Koordinator tetap tanpa nama dan tanpa sprite: hanya indikator teks.
        renpy.show_screen("panggilan", pengirim=pengirim)

    def akhiri_panggilan():
        ## Tutup indikator panggilan yang dibuka mulai_panggilan().
        renpy.hide_screen("panggilan")

    def bicara_telepon(pengirim, teks):
        ## Satu kalimat di dalam panggilan yang indikatornya sudah tampil.
        ## Mencatat riwayat (jenis "telepon") lalu menampilkan dialog; tidak
        ## menyentuh indikator, jadi indikator tidak berkedip antar kalimat.
        entri = catat_pesan("telepon", pengirim, teks)
        renpy.say(COMMS_KARAKTER.get(pengirim), teks)
        return entri

    def riwayat_terbalik():
        ## Riwayat terbaru di atas, untuk layar pesan.
        return list(reversed(riwayat_pesan))

    def nama_tampil(pengirim):
        ## Nama tampilan untuk layar pesan: dari karakter terpetakan (yang
        ## memakai sebutan canon), atau kunci apa adanya untuk tak dikenal.
        ## Tanpa interpolasi di layar — data konten tampil apa adanya
        ## (temuan tinjauan M6 tentang substitusi aktif).
        karakter = COMMS_KARAKTER.get(pengirim)
        if karakter is not None:
            return karakter.name
        return pengirim

    def label_percakapan(jenis, pengirim):
        ## Baris label di riwayat: "Panggilan — Koordinator" untuk telepon,
        ## hanya nama untuk pesan.
        if jenis == "telepon":
            return "Panggilan — " + nama_tampil(pengirim)
        return nama_tampil(pengirim)
