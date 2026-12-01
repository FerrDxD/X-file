## Uji M5 (developer). Logika efek atmosferik: routing cek_fx_ambang dari
## status, pendaftaran channel ambient, dan keberadaan layar fx_reaktif.
## Transform visual (kedip, getar, noise) hanya bisa dicoba di Launcher (M5.1).

init python:
    def jalankan_uji_m5():
        global kedip_lampu, getar_layar, tampil_noise, status_takut, status_rasio
        gagal = []

        def cek(nama, kondisi):
            if not kondisi:
                gagal.append(nama)

        simpan_status_takut = status_takut
        simpan_status_rasio = status_rasio
        simpan_ambang = set(ambang_tercapai)
        ketakutan_awal = ketakutan.nilai
        asli_kedip = kedip_lampu
        asli_getar = getar_layar
        asli_noise = tampil_noise

        terpanggil = dict(kedip=0, getar=0, noise=0)

        def tiruan_kedip():
            terpanggil["kedip"] += 1

        def tiruan_getar():
            terpanggil["getar"] += 1

        def tiruan_noise():
            terpanggil["noise"] += 1

        try:
            kedip_lampu = tiruan_kedip
            getar_layar = tiruan_getar
            tampil_noise = tiruan_noise

            ## Routing: tinggi -> kedip saja.
            terpanggil["kedip"] = terpanggil["getar"] = terpanggil["noise"] = 0
            cek_fx_ambang("tinggi")
            cek("tinggi memicu kedip", terpanggil["kedip"] == 1)
            cek("tinggi tidak memicu getar", terpanggil["getar"] == 0)
            cek("tinggi tidak memicu noise", terpanggil["noise"] == 0)

            ## Routing: penuh -> kedip saja.
            cek_fx_ambang("penuh")
            cek("penuh memicu kedip", terpanggil["kedip"] == 2)

            ## Routing: rendah -> noise saja.
            cek_fx_ambang("rendah")
            cek("rendah memicu noise", terpanggil["noise"] == 1)
            cek("rendah tidak memicu kedip", terpanggil["kedip"] == 2)

            ## Routing: habis -> kedip dan getar.
            cek_fx_ambang("habis")
            cek("habis memicu kedip", terpanggil["kedip"] == 3)
            cek("habis memicu getar", terpanggil["getar"] == 1)

            ## Status normal tidak memicu apa pun.
            cek_fx_ambang("normal")
            cek("normal tidak memicu apa pun",
                terpanggil["kedip"] == 3 and terpanggil["getar"] == 1 and terpanggil["noise"] == 1)

            ## cek_ambang memicu efek lewat satu titik: naikkan ketakutan ke
            ## ambang tinggi lewat API meteran, efek kedip tiruan terpanggil.
            terpanggil["kedip"] = terpanggil["getar"] = terpanggil["noise"] = 0
            ambang_tercapai.clear()
            ketakutan.nilai = TAKUT_AWAL
            ketakutan.nilai = TAKUT_AMBANG_TINGGI
            cek_ambang()
            cek("cek_ambang memicu efek saat ambang baru", terpanggil["kedip"] >= 1)

            ## Ambang lama tidak memicu ulang.
            terpanggil["kedip"] = 0
            ketakutan.nilai = ketakutan_awal
            cek_ambang()
            ketakutan.nilai = TAKUT_AMBANG_TINGGI
            cek_ambang()
            cek("ambang lama tidak memicu ulang", terpanggil["kedip"] == 0)

            ## Channel ambient terdaftar.
            cek("channel ambient terdaftar", "ambient" in renpy.audio.audio.channels)

            ## Layar reaktif ada.
            cek("layar fx_reaktif ada", renpy.has_screen("fx_reaktif"))
        finally:
            kedip_lampu = asli_kedip
            getar_layar = asli_getar
            tampil_noise = asli_noise
            status_takut = simpan_status_takut
            status_rasio = simpan_status_rasio
            ambang_tercapai.clear()
            ambang_tercapai.update(simpan_ambang)
            ketakutan.nilai = ketakutan_awal

        if gagal:
            return "Uji M5 gagal: " + ", ".join(gagal)
        return "Semua uji M5 lulus."

label uji_m5:
    if config.developer:
        $ hasil = jalankan_uji_m5()
        "[hasil!q]"
    return
