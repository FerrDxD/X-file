## Uji M3 (developer). Data uji hanya dipasang selama uji berjalan, lalu
## HOTSPOT dan BUKTI dikembalikan seperti semula. Panggil dengan `call uji_m3`
## saat config.developer aktif.

init python:
    def jalankan_uji_m3():
        simpan_hotspot = {k: list(v) for k, v in HOTSPOT.items()}
        simpan_bukti = dict(BUKTI)
        simpan_ditemukan = set(bukti_ditemukan)
        gagal = []

        def cek(nama, kondisi):
            if not kondisi:
                gagal.append(nama)

        try:
            HOTSPOT.clear()
            def_bukti("uji_bukti_a", "Bukti uji", "Bukti untuk uji M3.", "uji_lobi")
            def_hotspot("uji_lobi", "uji_pintu", (100, 100, 200, 200), "uji_aksi_pintu")
            def_hotspot("uji_lobi", "uji_laci", (500, 400, 200, 200), "uji_aksi_laci",
                syarat=lambda: punya_bukti("uji_bukti_a"))

            bukti_ditemukan.clear()
            cek("hotspot terkunci tersaring", [h["id"] for h in daftar_hotspot("uji_lobi")] == ["uji_pintu"])
            bukti_ditemukan.add("uji_bukti_a")
            cek("daftar berkas hanya bukti yang ditemukan", [i for i, b in daftar_berkas()] == ["uji_bukti_a"])
            cek("hotspot terbuka tampil", [h["id"] for h in daftar_hotspot("uji_lobi")] == ["uji_pintu", "uji_laci"])
            cek("aksi dicari dari id", aksi_hotspot("uji_lobi", "uji_laci") == "uji_aksi_laci")
            cek("lokasi tanpa hotspot kosong", daftar_hotspot("tidak_ada") == [])
            try:
                aksi_hotspot("uji_lobi", "tidak_ada")
                cek("id hotspot tak dikenal ditolak", False)
            except KeyError:
                pass
        finally:
            HOTSPOT.clear()
            HOTSPOT.update(simpan_hotspot)
            BUKTI.clear()
            BUKTI.update(simpan_bukti)
            bukti_ditemukan.clear()
            bukti_ditemukan.update(simpan_ditemukan)

        if gagal:
            return "Uji M3 gagal: " + ", ".join(gagal)
        return "Semua uji M3 lulus."

label uji_m3:
    if config.developer:
        $ hasil = jalankan_uji_m3()
        "[hasil!q]"
    return
