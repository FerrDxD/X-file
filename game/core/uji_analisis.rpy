## Uji konten analisis kasus 1 (M9.7; data `def_analisis("c01", ...)` di
## cases/case01/data.rpy). Mekanik evaluasi sudah diuji uji_m7; uji ini menjaga
## KONTEN kasus 1 tetap konsisten: dua simpulan (jenis entitas + lokasi jangkar),
## kombinasi benar/sebagian/salah sesuai PRD §7.5, dan semua bukti yang dirujuk
## terdaftar di BUKTI. Murni logika: hanya membaca ANALISIS/BUKTI dan
## evaluasi_analisis(); tidak menyentuh meteran (proses_analisis tidak dipanggil).
## State pemilihan di-snapshot lewat Uji.simpan()/pulihkan().

init python:
    def jalankan_uji_analisis():
        u = Uji("M9Analisis")
        u.simpan()
        try:
            u.cek("c01 terdaftar di ANALISIS", "c01" in ANALISIS)
            if "c01" not in ANALISIS:
                return u.laporan()

            data = ANALISIS["c01"]
            nama_slot = [n for n, _wajib in data["slots"]]
            u.cek("dua simpulan", len(nama_slot) == 2)
            u.cek("ada simpulan Jenis Entitas", "Jenis Entitas" in nama_slot)
            u.cek("ada simpulan Lokasi Jangkar", "Lokasi Jangkar" in nama_slot)

            ## Semua bukti yang dirujuk (benar + sebagian) harus terdaftar.
            dirujuk = set(data["benar"].values())
            for kombinasi in data["sebagian"]:
                dirujuk.update(kombinasi.values())
            u.cek("semua bukti terdaftar di BUKTI",
                  all(b in BUKTI for b in dirujuk))

            global analisis_aktif
            analisis_aktif = "c01"

            ## Kombinasi benar -> "benar".
            analisis_pilihan.clear()
            analisis_pilihan.update(data["benar"])
            u.cek("kombinasi benar dinilai benar",
                  evaluasi_analisis() == "benar")

            ## Tiap kombinasi sebagian yang terdaftar -> "sebagian".
            for kombinasi in data["sebagian"]:
                analisis_pilihan.clear()
                analisis_pilihan.update(kombinasi)
                u.cek("kombinasi sebagian dinilai sebagian",
                      evaluasi_analisis() == "sebagian")

            ## Kombinasi lain (bukan benar, bukan sebagian) -> "salah".
            analisis_pilihan.clear()
            for n in nama_slot:
                analisis_pilihan[n] = None
            ## Isi semua slot dengan bukti pertama yang terdaftar supaya
            ## pilihan_lengkap() True, lalu pastikan dinilai salah.
            kandidat = [b for b in dirujuk if b in BUKTI]
            if kandidat:
                for n in nama_slot:
                    analisis_pilihan[n] = kandidat[0]
                if pilihan_lengkap():
                    hasil = evaluasi_analisis()
                    u.cek("kombinasi salah dinilai salah", hasil == "salah")
        finally:
            u.pulihkan()
        return u.laporan()


label uji_analisis:
    if config.developer:
        $ hasil = jalankan_uji_analisis()
        "[hasil!q]"
    return
