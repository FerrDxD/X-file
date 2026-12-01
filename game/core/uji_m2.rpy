## Uji mesin state M2 (MILESTONES M2 "Selesai bila": uji lewat label debug).
## Hanya berjalan saat config.developer aktif. Panggil dengan `call uji_m2`, bukan
## `jump`, karena label ini berakhir dengan return. Nilai state permainan disimpan
## lalu dipulihkan, jadi uji aman dijalankan di tengah sesi.
## Catatan: terapkan_penalti() memanggil renpy.block_rollback(). Efek itu tidak
## dibatalkan oleh pemulihan state dan tetap berlaku sampai sesi dimulai ulang.

init python:
    def jalankan_uji_m2():
        global rasionalitas, ketakutan, ambang_tercapai, bukti_ditemukan
        global status_rasio, status_takut
        simpan = (
            rasionalitas,
            ketakutan,
            set(ambang_tercapai),
            set(bukti_ditemukan),
            status_rasio,
            status_takut,
        )
        gagal = []

        def cek(nama, kondisi):
            if not kondisi:
                gagal.append(nama)

        def reset(r=RASIO_AWAL, t=TAKUT_AWAL):
            global rasionalitas, ketakutan, ambang_tercapai, bukti_ditemukan
            rasionalitas = Meter(r, 0, RASIO_MAKS)
            ketakutan = Meter(t, 0, TAKUT_MAKS)
            ambang_tercapai = set()
            bukti_ditemukan = set()

        try:
            m = Meter(5, 0, 100)
            m.ubah(-10)
            cek("ubah tidak turun di bawah minimum", m.nilai == 0)
            m.ubah(500)
            cek("ubah tidak naik di atas maksimum", m.nilai == 100)

            reset()
            on_aksi_investigasi()
            cek("aksi menambah ketakutan", ketakutan.nilai == TAKUT_PER_AKSI)
            cek("satu aksi belum memicu ambang", status_takut == "normal")

            reset(t=TAKUT_AMBANG_TINGGI - TAKUT_PER_AKSI)
            cek("ambang tinggi terdeteksi sekali", on_aksi_investigasi() == ["tinggi"])
            cek("ambang tinggi tidak terdeteksi ulang", on_aksi_investigasi() == [])

            reset(t=TAKUT_MAKS - TAKUT_PER_AKSI)
            cek("ketakutan penuh terdeteksi", on_aksi_investigasi() == ["penuh"] and status_takut == "penuh")

            reset()
            terapkan_penalti()
            cek("penalti mengurangi rasionalitas", rasionalitas.nilai == RASIO_AWAL - RASIO_PENALTI_SALAH)
            cek("penalti tanpa ambang tetap normal", status_rasio == "normal")

            reset(r=RASIO_AMBANG_RENDAH + RASIO_PENALTI_SALAH)
            cek("rasionalitas rendah terdeteksi", terapkan_penalti() == ["rendah"] and status_rasio == "rendah")
            cek("rasionalitas rendah tidak terdeteksi ulang", cek_ambang() == [])

            reset(r=RASIO_PENALTI_SALAH)
            cek("rasionalitas habis terdeteksi", terapkan_penalti() == ["habis"] and status_rasio == "habis")

            reset()
            bukti_ditemukan.add("uji_a")
            cek("punya_bukti true untuk bukti yang ada", punya_bukti("uji_a"))
            cek("punya_bukti false untuk bukti yang belum ada", not punya_bukti("uji_b"))
            cek("bukti_cukup terpenuhi", bukti_cukup(["uji_a", "uji_b"], 1))
            cek("bukti_cukup tidak terpenuhi", not bukti_cukup(["uji_a", "uji_b"], 2))

            try:
                temukan_bukti("tidak_ada")
                cek("bukti tidak terdaftar ditolak", False)
            except KeyError:
                pass

            try:
                catat_ending("tidak_ada")
                cek("ending tidak terdaftar ditolak", False)
            except KeyError:
                pass
        finally:
            (rasionalitas, ketakutan, ambang_tercapai, bukti_ditemukan,
             status_rasio, status_takut) = (
                simpan[0], simpan[1], set(simpan[2]), set(simpan[3]),
                simpan[4], simpan[5],
            )

        if gagal:
            return "Uji M2 gagal: " + ", ".join(gagal)
        return "Semua uji M2 lulus."

label uji_m2:
    if config.developer:
        $ hasil = jalankan_uji_m2()
        "[hasil!q]"
    return
