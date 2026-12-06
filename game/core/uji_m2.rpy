## Uji mesin state M2 (MILESTONES M2 "Selesai bila": uji lewat label debug).
## Hanya berjalan saat config.developer aktif. Panggil dengan `call uji_m2`, bukan
## `jump`, karena label ini berakhir dengan return. Snapshot/pemulihan state
## memakai kerangka bersama (uji_kerangka.rpy), jadi uji aman dijalankan di
## tengah sesi.
## Catatan: terapkan_penalti() memanggil renpy.block_rollback(). Efek itu tidak
## dibatalkan oleh pemulihan state dan tetap berlaku sampai sesi dimulai ulang.

init python:
    def jalankan_uji_m2():
        u = Uji("M2")
        u.simpan()

        def reset(r=RASIO_AWAL, t=TAKUT_AWAL):
            global rasionalitas, ketakutan, ambang_tercapai, bukti_ditemukan
            rasionalitas = Meter(r, 0, RASIO_MAKS)
            ketakutan = Meter(t, 0, TAKUT_MAKS)
            ambang_tercapai = set()
            bukti_ditemukan = set()

        try:
            m = Meter(5, 0, 100)
            m.ubah(-10)
            u.cek("ubah tidak turun di bawah minimum", m.nilai == 0)
            m.ubah(500)
            u.cek("ubah tidak naik di atas maksimum", m.nilai == 100)

            reset()
            on_aksi_investigasi()
            u.cek("aksi menambah ketakutan", ketakutan.nilai == TAKUT_PER_AKSI)
            u.cek("satu aksi belum memicu ambang", status_takut == "normal")

            reset(t=TAKUT_AMBANG_TINGGI - TAKUT_PER_AKSI)
            u.cek("ambang tinggi terdeteksi sekali", on_aksi_investigasi() == ["tinggi"])
            u.cek("ambang tinggi tidak terdeteksi ulang", on_aksi_investigasi() == [])

            reset(t=TAKUT_MAKS - TAKUT_PER_AKSI)
            u.cek("ketakutan penuh terdeteksi", on_aksi_investigasi() == ["penuh"] and status_takut == "penuh")

            reset()
            terapkan_penalti()
            u.cek("penalti mengurangi rasionalitas", rasionalitas.nilai == RASIO_AWAL - RASIO_PENALTI_SALAH)
            u.cek("penalti tanpa ambang tetap normal", status_rasio == "normal")

            reset(r=RASIO_AMBANG_RENDAH + RASIO_PENALTI_SALAH)
            u.cek("rasionalitas rendah terdeteksi", terapkan_penalti() == ["rendah"] and status_rasio == "rendah")
            u.cek("rasionalitas rendah tidak terdeteksi ulang", cek_ambang() == [])

            reset(r=RASIO_PENALTI_SALAH)
            u.cek("rasionalitas habis terdeteksi", terapkan_penalti() == ["habis"] and status_rasio == "habis")

            reset(r=RASIO_MAKS - RASIO_KEPUTUSAN_BENAR)
            u.cek("tambah rasionalitas menaikkan nilai",
                  tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR) == [] and
                  rasionalitas.nilai == RASIO_MAKS)
            u.cek("rasionalitas dibatasi maksimum",
                  tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR) == [] and
                  rasionalitas.nilai == RASIO_MAKS)
            reset(r=RASIO_AWAL)
            u.cek("tambah rasionalitas negatif menurunkan nilai",
                  tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH) == [] and
                  rasionalitas.nilai == RASIO_AWAL - RASIO_KEPUTUSAN_SALAH)

            reset()
            bukti_ditemukan.add("uji_a")
            u.cek("punya_bukti true untuk bukti yang ada", punya_bukti("uji_a"))
            u.cek("punya_bukti false untuk bukti yang belum ada", not punya_bukti("uji_b"))
            u.cek("bukti_cukup terpenuhi", bukti_cukup(["uji_a", "uji_b"], 1))
            u.cek("bukti_cukup tidak terpenuhi", not bukti_cukup(["uji_a", "uji_b"], 2))

            reset()
            u.cek("lokasi tanpa bukti belum lengkap", not semua_bukti_lokasi("lokasi_tanpa_bukti"))
            u.cek("lobi belum lengkap tanpa bukti", not semua_bukti_lokasi("c01_lobi"))
            bukti_ditemukan.add("c01_keluhan_tamu")
            u.cek("lobi belum lengkap dengan satu bukti", not semua_bukti_lokasi("c01_lobi"))
            bukti_ditemukan.add("c01_kehilangan_2008")
            u.cek("lobi lengkap setelah semua bukti", semua_bukti_lokasi("c01_lobi"))

            try:
                temukan_bukti("tidak_ada")
                u.cek("bukti tidak terdaftar ditolak", False)
            except KeyError:
                pass

            try:
                catat_ending("tidak_ada")
                u.cek("ending tidak terdaftar ditolak", False)
            except KeyError:
                pass
        finally:
            u.pulihkan()

        return u.laporan()

label uji_m2:
    if config.developer:
        $ hasil = jalankan_uji_m2()
        "[hasil!q]"
    return
