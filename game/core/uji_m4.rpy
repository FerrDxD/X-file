## Uji M4 (developer). Logika firasat (urutan, samar saat ketakutan tinggi,
## habis, ketakutan naik lewat API meteran). Layar meteran dan tombol Tanya Lily
## hanya bisa dicoba di Launcher (M4.1/M4.2).

init python:
    def jalankan_uji_m4():
        global status_rasio, status_takut
        simpan_firasat = {k: list(v) for k, v in FIRASAT.items()}
        simpan_firasat_dipakai = dict(firasat_dipakai)
        simpan_ditemukan = set(bukti_ditemukan)
        rasionalitas_awal = rasionalitas.nilai
        ketakutan_awal = ketakutan.nilai
        ambang_awal = set(ambang_tercapai)
        status_rasio_awal = status_rasio
        status_takut_awal = status_takut
        gagal = []

        def cek(nama, kondisi):
            if not kondisi:
                gagal.append(nama)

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
            cek("firasat pertama jelas", firasat_pakai("uji_kamar") == "Petunjuk jelas.")
            cek("ketakutan naik TAKUT_PER_FIRASAT", ketakutan.nilai == TAKUT_PER_FIRASAT)
            cek("hitungan pemakaian bertambah", firasat_dipakai.get("uji_kamar") == 1)

            ## Ketakutan tinggi: teks samar dipakai bila tersedia. Cabang
            ## "penuh" juga diuji (tinjauan M4, MINOR 4).
            ketakutan.nilai = TAKUT_AMBANG_TINGGI
            status_takut = "tinggi"
            cek("firasat berikutnya samar saat takut",
                firasat_selanjutnya("uji_kamar") == "Petunjuk kedua samar.")
            cek("firasat tanpa versi samar tetap jelas",
                firasat_selanjutnya("uji_dapur") == "Tanpa samar.")
            status_takut = "penuh"
            cek("firasat samar juga saat takut penuh",
                firasat_selanjutnya("uji_kamar") == "Petunjuk kedua samar.")

            ## Habis: None, pemakaian tidak bertambah.
            firasat_dipakai["uji_kamar"] = len(FIRASAT["uji_kamar"])
            cek("firasat habis mengembalikan None", firasat_selanjutnya("uji_kamar") is None)
            jumlah_akhir = firasat_dipakai.get("uji_kamar")
            cek("firasat habis tidak bertambah",
                firasat_pakai("uji_kamar") is None and firasat_dipakai.get("uji_kamar") == jumlah_akhir)

            ## Lokasi tanpa firasat.
            cek("lokasi tanpa firasat mengembalikan None", firasat_selanjutnya("tidak_ada") is None)
        finally:
            FIRASAT.clear()
            FIRASAT.update({k: list(v) for k, v in simpan_firasat.items()})
            firasat_dipakai.clear()
            firasat_dipakai.update(simpan_firasat_dipakai)
            bukti_ditemukan.clear()
            bukti_ditemukan.update(simpan_ditemukan)
            rasionalitas.nilai = rasionalitas_awal
            ketakutan.nilai = ketakutan_awal
            ambang_tercapai.clear()
            ambang_tercapai.update(ambang_awal)
            status_rasio = status_rasio_awal
            status_takut = status_takut_awal

        if gagal:
            return "Uji M4 gagal: " + ", ".join(gagal)
        return "Semua uji M4 lulus."

label uji_m4:
    if config.developer:
        $ hasil = jalankan_uji_m4()
        "[hasil!q]"
    return
