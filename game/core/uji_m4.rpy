## Uji M4 (developer). Logika firasat (urutan, samar saat ketakutan tinggi,
## habis, ketakutan naik lewat API meteran). Layar meteran dan tombol Tanya Lily
## hanya bisa dicoba di Launcher (M4.1/M4.2).

init python:
    def jalankan_uji_m4():
        global status_takut
        u = Uji("M4")
        u.simpan()
        simpan_firasat = salin_registry(FIRASAT)

        try:
            ## Mengubah registry definisi (FIRASAT) hanya di uji developer dan
            ## selalu dipulihkan di finally — pengecualian sadar terhadap aturan
            ## "konstanta tidak berubah saat runtime" (AGENTS bagian 6).
            FIRASAT.clear()
            def_firasat("uji_kamar", "Petunjuk jelas.", "Petunjuk samar.")
            def_firasat("uji_kamar", "Petunjuk kedua.", "Petunjuk kedua samar.")
            def_firasat("uji_dapur", "Tanpa samar.")

            ## Ketakutan normal: teks jelas, ketakutan naik lewat API meteran.
            firasat_dipakai.clear()
            ketakutan.nilai = 0
            ambang_tercapai.clear()
            u.cek("firasat pertama jelas", firasat_pakai("uji_kamar") == "Petunjuk jelas.")
            u.cek("ketakutan naik TAKUT_PER_FIRASAT", ketakutan.nilai == TAKUT_PER_FIRASAT)
            u.cek("hitungan pemakaian bertambah", firasat_dipakai.get("uji_kamar") == 1)

            ## Ketakutan tinggi: teks samar dipakai bila tersedia. Cabang
            ## "penuh" juga diuji (tinjauan M4, MINOR 4).
            ketakutan.nilai = TAKUT_AMBANG_TINGGI
            status_takut = "tinggi"
            u.cek("firasat berikutnya samar saat takut",
                firasat_selanjutnya("uji_kamar") == "Petunjuk kedua samar.")
            u.cek("firasat tanpa versi samar tetap jelas",
                firasat_selanjutnya("uji_dapur") == "Tanpa samar.")
            status_takut = "penuh"
            u.cek("firasat samar juga saat takut penuh",
                firasat_selanjutnya("uji_kamar") == "Petunjuk kedua samar.")

            ## Habis: None, pemakaian tidak bertambah.
            firasat_dipakai["uji_kamar"] = len(FIRASAT["uji_kamar"])
            u.cek("firasat habis mengembalikan None", firasat_selanjutnya("uji_kamar") is None)
            jumlah_akhir = firasat_dipakai.get("uji_kamar")
            u.cek("firasat habis tidak bertambah",
                firasat_pakai("uji_kamar") is None and firasat_dipakai.get("uji_kamar") == jumlah_akhir)

            ## Lokasi tanpa firasat.
            u.cek("lokasi tanpa firasat mengembalikan None", firasat_selanjutnya("tidak_ada") is None)
        finally:
            pulihkan_registry(FIRASAT, simpan_firasat)
            u.pulihkan()

        return u.laporan()

label uji_m4:
    if config.developer:
        $ hasil = jalankan_uji_m4()
        "[hasil!q]"
    return
