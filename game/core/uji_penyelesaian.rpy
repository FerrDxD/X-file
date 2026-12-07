## Uji penyelesaian kasus 1 (M9.8; `b6_penyelesaian`, `def_ending("c01_*")`,
## `selesaikan_kasus`). Mekanik `tentukan_ending` sudah diuji uji_m8; uji ini
## menjaga KONTEN kasus 1 terdaftar + pemilihan `cara` memetakan hasil
## `hasil_analisis["c01"]` + meteran ke `c01_baik` / `c01_netral` / `c01_buruk`
## dengan `alasan`, `teks`, `label_cara`, `persistent`, `laporan_terakhir`.
## State di-snapshot lewat Uji.simpan()/pulihkan() (memulihkan persistent.endings).

init python:
    def jalankan_uji_penyelesaian():
        u = Uji("M9Penyelesaian")
        u.simpan()
        try:
            global status_rasio, status_takut

            ## --- Registrasi ending kasus 1 (PRD §7.6; id stabil) ---
            u.cek("c01_baik terdaftar", "c01_baik" in ENDINGS)
            u.cek("c01_netral terdaftar", "c01_netral" in ENDINGS)
            u.cek("c01_buruk terdaftar", "c01_buruk" in ENDINGS)

            if "c01_baik" in ENDINGS:
                u.cek("c01_baik punya judul+teks+teks_koordinator",
                      bool(ENDINGS["c01_baik"]["judul"])
                      and bool(ENDINGS["c01_baik"]["teks_laporan"])
                      and bool(ENDINGS["c01_baik"].get("teks_koordinator")))
                u.cek("c01_baik alasan pemakaman",
                      "pemakaman" in (ENDINGS["c01_baik"].get("teks_alasan") or {}))

            ## Cara penyelesaian yang bisa dipilih pemain (kontrak endings.rpy).
            u.cek("CARA_PENYELESAIAN pemakaman", "pemakaman" in CARA_PENYELESAIAN)
            u.cek("CARA_PENYELESAIAN pengusiran", "pengusiran" in CARA_PENYELESAIAN)
            u.cek("CARA_PENYELESAIAN tutup", "tutup" in CARA_PENYELESAIAN)

            ## Label penyelesaian ada.
            u.cek("label c01_b6_penyelesaian ada",
                  renpy.has_label("c01_b6_penyelesaian"))

            status_rasio = "normal"
            status_takut = "normal"

            ## --- Kesimpulan `benar` + pilihan ---------------------------------
            hasil_analisis["c01"] = "benar"

            ## pemakaman + benar -> c01_baik / pemakaman
            laporan = selesaikan_kasus({"kasus": "c01", "cara": "pemakaman"})
            u.cek("benar+pemakaman -> c01_baik", laporan["ending"] == "c01_baik")
            u.cek("alasan pemakaman", laporan["alasan"] == "pemakaman")
            u.cek("hasil_analisis benar dicatat",
                  laporan["hasil_analisis"] == "benar")
            u.cek("label_cara pemakaman",
                  laporan["label_cara"] == CARA_PENYELESAIAN["pemakaman"])
            u.cek("kasus c01", laporan["kasus"] == "c01")
            u.cek("cara pemakaman", laporan["cara"] == "pemakaman")
            u.cek("teks_alasan pemakaman terisi", bool(laporan["teks_alasan"]))
            u.cek("teks_koordinator terisi", bool(laporan["teks_koordinator"]))
            u.cek("temuan terisi dari daftar_berkas", isinstance(laporan["temuan"], list))
            u.cek("persistent mencatat c01_baik", "c01_baik" in persistent.endings)
            u.cek("laporan_terakhir diset", laporan_terakhir == laporan)

            ## pengusiran + benar -> c01_netral / pengusiran
            laporan = selesaikan_kasus({"kasus": "c01", "cara": "pengusiran"})
            u.cek("benar+pengusiran -> c01_netral", laporan["ending"] == "c01_netral")
            u.cek("alasan pengusiran", laporan["alasan"] == "pengusiran")
            u.cek("persistent mencatat c01_netral", "c01_netral" in persistent.endings)

            ## tutup + benar -> c01_buruk / tanpa_sumber
            laporan = selesaikan_kasus({"kasus": "c01", "cara": "tutup"})
            u.cek("benar+tutup -> c01_buruk", laporan["ending"] == "c01_buruk")
            u.cek("alasan tanpa_sumber", laporan["alasan"] == "tanpa_sumber")
            u.cek("persistent mencatat c01_buruk", "c01_buruk" in persistent.endings)

            ## Kesimpulan tak benar + cara apa pun tak bisa baik.
            hasil_analisis["c01"] = "salah"
            laporan = selesaikan_kasus({"kasus": "c01", "cara": "pemakaman"})
            u.cek("salah+pemakaman -> c01_buruk", laporan["ending"] == "c01_buruk")
            u.cek("alasan salah_baca", laporan["alasan"] == "salah_baca")

            hasil_analisis["c01"] = "sebagian"
            laporan = selesaikan_kasus({"kasus": "c01", "cara": "pemakaman"})
            u.cek("sebagian -> c01_netral", laporan["ending"] == "c01_netral")
            u.cek("alasan sebagian", laporan["alasan"] == "sebagian")

            hasil_analisis["c01"] = "benar"
            laporan = selesaikan_kasus({"kasus": "c01", "cara": "pemakaman"})
            u.cek("kasus normal tetap c01_baik", laporan["ending"] == "c01_baik")
        finally:
            u.pulihkan()
        return u.laporan()


label uji_penyelesaian:
    if config.developer:
        $ hasil = jalankan_uji_penyelesaian()
        "[hasil!q]"
    return
