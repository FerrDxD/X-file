## Uji penutup kasus 1 (M9.9; `b7_penutup`, `c01_b7_percakapan` + `c01_b7_penutup`).
## Murni logika: tidak menampilkan dialog dan tidak memanggil `renpy.full_restart()`
## (uji tak boleh mengakhiri sesi). Yang dijaga: kedua label ada, API panggilan
## berdurasi percakapan ada di core/comms.rpy (bukan layar baru di konten), dan
## label indikator memakai sebutan canon "Koordinator" tanpa nama.

init python:
    def jalankan_uji_penutup():
        u = Uji("M9Penutup")
        u.simpan()
        try:
            ## --- Label penutup ---
            u.cek("label c01_b7_percakapan ada",
                  renpy.has_label("c01_b7_percakapan"))
            u.cek("label c01_b7_penutup ada",
                  renpy.has_label("c01_b7_penutup"))

            ## --- API panggilan berdurasi percakapan (core/comms.rpy) ---
            ## Konten tidak boleh mengurus layar sendiri (R3); indikator
            ## panggilan ditahan lewat API inti, bukan `show screen` di konten.
            u.cek("mulai_panggilan ada", callable(globals().get("mulai_panggilan")))
            u.cek("akhiri_panggilan ada", callable(globals().get("akhiri_panggilan")))
            u.cek("bicara_telepon ada", callable(globals().get("bicara_telepon")))
            u.cek("telepon lama tetap ada", callable(globals().get("telepon")))

            ## --- Canon: koordinator tanpa nama, tanpa sprite ---
            u.cek("koordinator terpetakan di COMMS_KARAKTER",
                  COMMS_KARAKTER.get("koordinator") is koordinator)
            u.cek("nama tampil koordinator sebutan canon",
                  nama_tampil("koordinator") == "Koordinator")
            u.cek("label indikator panggilan",
                  label_percakapan("telepon", "koordinator")
                  == "Panggilan — Koordinator")

            ## --- ID ending yang dipakai cabang penutup terdaftar ---
            ## b7 mencabang pada `laporan_terakhir["ending"]`; ketiga id itu harus
            ## tetap terdaftar (kontrak endings.rpy M8; id stabil).
            u.cek("c01_baik terdaftar untuk cabang penutup",
                  "c01_baik" in ENDINGS)
            u.cek("c01_netral terdaftar untuk cabang penutup",
                  "c01_netral" in ENDINGS)
            u.cek("c01_buruk terdaftar untuk cabang penutup",
                  "c01_buruk" in ENDINGS)
        finally:
            u.pulihkan()
        return u.laporan()


label uji_penutup:
    if config.developer:
        $ hasil = jalankan_uji_penutup()
        "[hasil!q]"
    return
