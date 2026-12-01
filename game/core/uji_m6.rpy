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
            cek("nama tampil tak dikenal = kunci", nama_tampil("tak_dikenal") == "tak_dikenal")

            ## Guard duplikat: entri identik BERURUTAN tidak tercatat dua kali
            ## (re-execusi statement setelah save/load di tengah panggilan
            ## selalu menyisipkan tepat setelah entri aslinya). Duplikat yang
            ## tidak berdekatan tetap sah — konten boleh mengirim pesan yang
            ## sama persis dua kali di momen berbeda.
            c = catat_pesan("telepon", "koordinator", "Cek basement.")
            jumlah_sebelum = len(riwayat_pesan)
            c2 = catat_pesan("telepon", "koordinator", "Cek basement.")
            cek("guard duplikat berurutan tidak menambah", len(riwayat_pesan) == jumlah_sebelum)
            cek("guard duplikat kembalikan entri", c2 == c)
            d = catat_pesan("telepon", "koordinator", "Isi berbeda.")
            cek("entri berbeda tetap tercatat", riwayat_pesan[-1] == d and len(riwayat_pesan) == jumlah_sebelum + 1)
            e7 = catat_pesan("pesan", "zayn", "Cek basement.")
            cek("pesan sama dari momen lain tetap tercatat",
                riwayat_pesan[-1] == e7 and e7 != c)

            ## label_percakapan: telepon beri awalan, pesan tidak.
            cek("label telepon", label_percakapan("telepon", "koordinator") == "Panggilan — Koordinator")
            cek("label pesan", label_percakapan("pesan", "koordinator") == "Koordinator")
            cek("label pesan tak dikenal", label_percakapan("pesan", "tak_dikenal") == "tak_dikenal")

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
