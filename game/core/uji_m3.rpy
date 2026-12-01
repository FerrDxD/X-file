## Uji M3 (developer). Data uji hanya dipasang selama uji berjalan, lalu
## HOTSPOT dan BUKTI dikembalikan seperti semula. Snapshot state standar dan
## registry memakai kerangka bersama (uji_kerangka.rpy). Panggil dengan
## `call uji_m3` saat config.developer aktif.

init python:
    def jalankan_uji_m3():
        u = Uji("M3")
        u.simpan()
        simpan_hotspot = salin_registry(HOTSPOT)
        simpan_bukti = salin_registry(BUKTI)

        try:
            HOTSPOT.clear()
            def_bukti("uji_bukti_a", "Bukti uji", "Bukti untuk uji M3.", "uji_lobi")
            def_hotspot("uji_lobi", "uji_pintu", (100, 100, 200, 200), "uji_aksi_pintu")
            def_hotspot("uji_lobi", "uji_laci", (500, 400, 200, 200), "uji_aksi_laci",
                syarat=lambda: punya_bukti("uji_bukti_a"))

            bukti_ditemukan.clear()
            u.cek("hotspot terkunci tersaring", [h["id"] for h in daftar_hotspot("uji_lobi")] == ["uji_pintu"])
            bukti_ditemukan.add("uji_bukti_a")
            u.cek("daftar berkas hanya bukti yang ditemukan", [i for i, b in daftar_berkas()] == ["uji_bukti_a"])
            u.cek("hotspot terbuka tampil", [h["id"] for h in daftar_hotspot("uji_lobi")] == ["uji_pintu", "uji_laci"])
            u.cek("aksi dicari dari id", aksi_hotspot("uji_lobi", "uji_laci") == "uji_aksi_laci")
            u.cek("lokasi tanpa hotspot kosong", daftar_hotspot("tidak_ada") == [])
            try:
                aksi_hotspot("uji_lobi", "tidak_ada")
                u.cek("id hotspot tak dikenal ditolak", False)
            except KeyError:
                pass

            ## Protokol kawat survei (kandidat 4): nilai konstanta tetap sama
            ## seperti literal sebelumnya, dan id cadangan masih ditolak.
            u.cek("nilai kawat survei tetap",
                (SURVEI_BERKAS, SURVEI_KELUAR, SURVEI_LILY) == ("berkas", "keluar", "lily"))
            for id_cadangan in HOTSPOT_ID_CADANGAN:
                try:
                    def_hotspot("uji_lobi", id_cadangan, (100, 100, 200, 200), "uji_aksi_cadangan")
                    u.cek("id cadangan " + id_cadangan + " ditolak", False)
                except ValueError:
                    u.cek("id cadangan " + id_cadangan + " ditolak", True)
        finally:
            pulihkan_registry(HOTSPOT, simpan_hotspot)
            pulihkan_registry(BUKTI, simpan_bukti)
            u.pulihkan()

        return u.laporan()

label uji_m3:
    if config.developer:
        $ hasil = jalankan_uji_m3()
        "[hasil!q]"
    return
