## Uji M6 (developer). Logika comms: pencatatan riwayat_pesan, urutan tampil
## terbalik, dan format entri. pesan()/telepon() penuh (renpy.say, layar
## panggilan) hanya bisa dicoba di Launcher (M6.1-M6.3).

init python:
    def jalankan_uji_m6():
        gagal = []

        def cek(nama, kondisi):
            if not kondisi:
                gagal.append(nama)

        simpan_riwayat = list(riwayat_pesan)

        try:
            riwayat_pesan.clear()

            ## catat_pesan: entri terbentuk benar dan tercatat berurutan.
            e1 = catat_pesan("pesan", "koordinator", "Laporan saya.")
            e2 = catat_pesan("telepon", "koordinator", "Baik, saya cek.")
            e3 = catat_pesan("pesan", "zayn", "Siap.")
            cek("entri pesan", e1 == ("pesan", "koordinator", "Laporan saya."))
            cek("entri telepon", e2[0] == "telepon" and e2[1] == "koordinator")
            cek("riwayat berurutan", riwayat_pesan == [e1, e2, e3])
            cek("riwayat len 3", len(riwayat_pesan) == 3)

            ## riwayat_terbalik: terbaru di atas.
            terbalik = riwayat_terbalik()
            cek("terbalik terbaru di atas", terbalik[0] == e3 and terbalik[-1] == e1)
            cek("terbalik salinan, bukan asli", terbalik is not riwayat_pesan)

            ## Pengirim tak dikenal tidak crash dan tetap tercatat.
            e4 = catat_pesan("pesan", "tak_dikenal", "Halo?")
            cek("pengirim tak dikenal tercatat", riwayat_pesan[-1] == e4)
            cek("pengirim tak dikenal tidak ada karakter", COMMS_KARAKTER.get("tak_dikenal") is None)

            ## Pemetaan karakter: koordinator ke karakter tanpa nama.
            cek("koordinator terpetakan", COMMS_KARAKTER.get("koordinator") is koordinator)
            cek("zayn terpetakan", COMMS_KARAKTER.get("zayn") is z)

            ## Canon: koordinator tampil dengan sebutan, tanpa nama lain.
            cek("koordinator tanpa nama lain",
                koordinator.name == "Koordinator")
        finally:
            riwayat_pesan.clear()
            riwayat_pesan.extend(simpan_riwayat)

        if gagal:
            return "Uji M6 gagal: " + ", ".join(gagal)
        return "Semua uji M6 lulus."

label uji_m6:
    if config.developer:
        $ hasil = jalankan_uji_m6()
        "[hasil!q]"
    return
