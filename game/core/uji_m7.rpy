## Uji M7 (developer). Logika analisis: mulai_analisis, evaluasi_analisis
## (benar/sebagian/salah), proses_analisis (penalti hanya saat salah, lewat
## API mesin meteran), dan M7.3 opsi_analisis (hanya membaca status_rasio).
## Layar analisis (pilih slot, pilih bukti) hanya bisa dicoba di Launcher (M7.1).

init python:
    def jalankan_uji_m7():
        global status_rasio
        u = Uji("M7")
        u.simpan()
        ## ANALISIS bukan default, jadi isinya tidak bisa dipulihkan rollback/save
        ## — harus eksplisit lewat helper kerangka (temuan tinjauan M7 minor 2).
        simpan_analisis = salin_registry(ANALISIS)

        try:
            ANALISIS.clear()
            def_analisis(
                "uji_kasus",
                [("entitas", ["b1", "b2"]), ("jangkar", ["b3"])],
                {"entitas": "b1", "jangkar": "b3"},
                [{"entitas": "b2", "jangkar": "b3"}],
            )

            ## Mulai: semua slot kosong.
            mulai_analisis("uji_kasus")
            u.cek("mulai kosong", analisis_pilihan == {"entitas": None, "jangkar": None})
            u.cek("mulai belum lengkap", pilihan_lengkap() is False)

            ## Idempotensi (temuan tinjauan M7): layar mengevaluasi ulang `$ mulai_analisis`
            ## setiap restart_interaction; pilihan pemain tidak boleh terhapus.
            analisis_pilihan["entitas"] = "b1"
            mulai_analisis("uji_kasus")
            u.cek("mulai ulang tidak mengosongkan pilihan",
                analisis_pilihan["entitas"] == "b1")

            ## Kasus tidak terdaftar menimbulkan KeyError.
            try:
                mulai_analisis("tak_ada")
                u.cek("kasus tak terdaftar menimbulkan KeyError", False)
            except KeyError:
                u.cek("kasus tak terdaftar menimbulkan KeyError", True)

            ## Belum lengkap tidak boleh dievaluasi.
            try:
                evaluasi_analisis()
                u.cek("evaluasi belum lengkap menimbulkan ValueError", False)
            except ValueError:
                u.cek("evaluasi belum lengkap menimbulkan ValueError", True)

            ## Pilih benar.
            analisis_pilihan["entitas"] = "b1"
            analisis_pilihan["jangkar"] = "b3"
            u.cek("pilihan lengkap", pilihan_lengkap() is True)
            u.cek("evaluasi benar", evaluasi_analisis() == "benar")

            ## Pilih sebagian (kombinasi yang didaftarkan).
            analisis_pilihan["entitas"] = "b2"
            u.cek("evaluasi sebagian", evaluasi_analisis() == "sebagian")

            ## Pilih salah (bukan benar, bukan sebagian).
            analisis_pilihan["jangkar"] = "b2"
            u.cek("evaluasi salah", evaluasi_analisis() == "salah")

            ## proses_analisis salah: penalti lewat API meteran (A8).
            rasionalitas.nilai = 100
            ambang_tercapai.clear()
            status_rasio = "normal"
            hasil = proses_analisis()
            u.cek("proses salah mengembalikan salah", hasil == "salah")
            u.cek("penalti diterapkan", rasionalitas.nilai == 100 - RASIO_PENALTI_SALAH)
            u.cek("sesi ditutup setelah salah", pilihan_lengkap() is False)

            ## Alur nyata: konten memanggil screen analisis lagi untuk "coba
            ## lagi" → mulai_analisis menyiapkan slot kosong dengan keputusan baru.
            mulai_analisis("uji_kasus")
            u.cek("coba lagi mulai kosong", analisis_pilihan == {"entitas": None, "jangkar": None})
            analisis_pilihan["entitas"] = "b1"
            analisis_pilihan["jangkar"] = "b3"

            ## proses_analisis benar/sebagian: tanpa penalti, sesi tetap ditutup.
            rasionalitas.nilai = 100
            analisis_pilihan["entitas"] = "b1"
            analisis_pilihan["jangkar"] = "b3"
            u.cek("proses benar tanpa penalti", proses_analisis() == "benar" and rasionalitas.nilai == 100)
            u.cek("sesi ditutup setelah benar", pilihan_lengkap() is False)

            ## Kontras: benar/sebagian juga menutup sesi (masuk lagi = keputusan baru).
            mulai_analisis("uji_kasus")
            rasionalitas.nilai = 100
            analisis_pilihan["entitas"] = "b2"
            analisis_pilihan["jangkar"] = "b3"
            u.cek("proses sebagian tanpa penalti",
                proses_analisis() == "sebagian" and rasionalitas.nilai == 100)
            u.cek("sesi ditutup setelah sebagian", pilihan_lengkap() is False)

            ## Proses lagi setelah salah: "coba lagi" dari nol (minor 3).
            mulai_analisis("uji_kasus")
            rasionalitas.nilai = 100
            analisis_pilihan["entitas"] = "b9"
            analisis_pilihan["jangkar"] = "b9"
            u.cek("proses salah lagi", proses_analisis() == "salah")
            mulai_analisis("uji_kasus")
            u.cek("pilihan kosong setelah salah", analisis_pilihan == {"entitas": None, "jangkar": None})

            ## Slot aktif juga dilepas saat sesi ditutup (temuan tinjauan M7
            ## kedua, mayor 2): masuk kembali tidak boleh menampilkan slot
            ## yang tersorot padahal belum ada pilihan dibuat.
            analisis_pilihan["entitas"] = "b1"
            analisis_pilihan["jangkar"] = "b3"
            proses_analisis()
            u.cek("slot aktif dilepas setelah simpulan", analisis_slot_aktif is None)
            rasionalitas.nilai = 100

            ## M7.3: opsi_analisis hanya membaca status_rasio.
            status_rasio = "normal"
            u.cek("opsi biasa tampil saat normal", opsi_analisis("b1") is True)
            u.cek("opsi teliti tampil saat normal", opsi_analisis("~b2") is True)
            status_rasio = "rendah"
            u.cek("opsi biasa tampil saat rendah", opsi_analisis("b1") is True)
            u.cek("opsi teliti hilang saat rendah", opsi_analisis("~b2") is False)
            status_rasio = "habis"
            u.cek("opsi teliti hilang saat habis", opsi_analisis("~b2") is False)
        finally:
            pulihkan_registry(ANALISIS, simpan_analisis)
            u.pulihkan()

        return u.laporan()

label uji_m7:
    if config.developer:
        $ hasil = jalankan_uji_m7()
        "[hasil!q]"
    return
