## Tanya Lily / firasat (FR-08, M4.2-M4.3; ARCHITECT 7.5; kontrak 7.10).
## Konten mendaftarkan petunjuk berurutan lewat def_firasat(). Petunjuk hanya
## tampil sekali per urutan; ketakutan naik lewat API meteran (R2), bukan
## dihitung di sini. Saat ketakutan tinggi (M4.3), petunjuk memakai versi
## samar bila konten menyediakannya — mekanisme, bukan isi.

init -40 python:
    FIRASAT = {}

    def def_firasat(lokasi, teks, teks_samar=None):
        FIRASAT.setdefault(lokasi, []).append(dict(teks=teks, teks_samar=teks_samar))

    def firasat_selanjutnya(lokasi):
        ## Murni logika: teks firasat berikutnya untuk lokasi ini, atau None
        ## bila petunjuk sudah habis. Dipisah dari tanya_lily supaya bisa diuji
        ## tanpa interaksi pemain.
        daftar = FIRASAT.get(lokasi, [])
        jumlah = firasat_dipakai.get(lokasi, 0)
        if jumlah >= len(daftar):
            return None
        entri = daftar[jumlah]
        if status_takut in ("tinggi", "penuh") and entri["teks_samar"] is not None:
            return entri["teks_samar"]
        return entri["teks"]

    def firasat_pakai(lokasi):
        ## Catat pemakaian dan naikkan ketakutan lewat API meteran (R2).
        ## Tanpa renpy.say supaya logikanya bisa diuji saat init (uji otomatis).
        daftar = FIRASAT.get(lokasi, [])
        jumlah = firasat_dipakai.get(lokasi, 0)
        if jumlah >= len(daftar):
            return None
        teks = firasat_selanjutnya(lokasi)
        firasat_dipakai[lokasi] = jumlah + 1
        tambah_ketakutan(TAKUT_PER_FIRASAT)
        return teks

    def tanya_lily(lokasi):
        teks = firasat_pakai(lokasi)
        if teks is None:
            renpy.notify("Lily tidak merasakan apa pun lagi di sini.")
            return False
        renpy.say(l, teks)
        return True
