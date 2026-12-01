## Uji M5 (developer). Logika efek atmosferik: routing cek_fx_ambang dari
## status, pendaftaran channel ambient, dan keberadaan layar fx_reaktif.
## Transform visual (kedip, getar, blackout) hanya bisa dicoba di Launcher (M5.1).
## Nama dan routing efektif setelah perbaikan tinjauan M5: noise -> blackout
## (Solid, alpha puncak 0.85), "habis" -> transform komposit fx_habis, dan
## blackout punya pasangan hide (sembunyikan_blackout).

init python:
    def jalankan_uji_m5():
        global kedip_lampu, getar_layar, efek_habis, tampil_blackout, sembunyikan_blackout
        global status_takut, status_rasio
        gagal = []

        def cek(nama, kondisi):
            if not kondisi:
                gagal.append(nama)

        simpan_status_takut = status_takut
        simpan_status_rasio = status_rasio
        simpan_ambang = set(ambang_tercapai)
        ketakutan_awal = ketakutan.nilai
        asli = dict(
            kedip=kedip_lampu, getar=getar_layar, habis=efek_habis,
            tampil=tampil_blackout, sembunyi=sembunyikan_blackout,
        )

        terpanggil = dict(kedip=0, getar=0, habis=0, tampil=0, sembunyi=0)

        def tiruan_kedip():
            terpanggil["kedip"] += 1

        def tiruan_getar():
            terpanggil["getar"] += 1

        def tiruan_habis():
            terpanggil["habis"] += 1

        def tiruan_tampil():
            terpanggil["tampil"] += 1

        def tiruan_sembunyi():
            terpanggil["sembunyi"] += 1

        try:
            kedip_lampu = tiruan_kedip
            getar_layar = tiruan_getar
            efek_habis = tiruan_habis
            tampil_blackout = tiruan_tampil
            sembunyikan_blackout = tiruan_sembunyi

            ## Routing: tinggi -> kedip, bersihkan sisa blackout.
            terpanggil.update(kedip=0, getar=0, habis=0, tampil=0, sembunyi=0)
            cek_fx_ambang("tinggi")
            cek("tinggi memicu kedip", terpanggil["kedip"] == 1)
            cek("tinggi membersihkan blackout", terpanggil["sembunyi"] == 1)
            cek("tinggi tidak memicu blackout", terpanggil["tampil"] == 0)

            ## Routing: penuh -> kedip juga.
            cek_fx_ambang("penuh")
            cek("penuh memicu kedip", terpanggil["kedip"] == 2)

            ## Routing: rendah -> blackout.
            cek_fx_ambang("rendah")
            cek("rendah memicu blackout", terpanggil["tampil"] == 1)
            cek("rendah tidak memicu kedip", terpanggil["kedip"] == 2)

            ## Routing: habis -> komposit habis + blackout.
            cek_fx_ambang("habis")
            cek("habis memicu komposit", terpanggil["habis"] == 1)
            cek("habis memicu blackout", terpanggil["tampil"] == 2)

            ## getar_layar tetap tersedia sebagai API mandiri (kontrak 7.10),
            ## tapi tidak dipicu otomatis dari routing.
            getar_layar()
            cek("getar_layar terpanggil langsung", terpanggil["getar"] == 1)

            ## cek_ambang memicu efek lewat satu titik: naikkan ketakutan ke
            ## ambang tinggi lewat API meteran, kedip tiruan terpanggil.
            terpanggil.update(kedip=0, getar=0, habis=0, tampil=0, sembunyi=0)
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
            kedip_lampu = asli["kedip"]
            getar_layar = asli["getar"]
            efek_habis = asli["habis"]
            tampil_blackout = asli["tampil"]
            sembunyikan_blackout = asli["sembunyi"]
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
