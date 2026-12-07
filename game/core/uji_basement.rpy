## Uji basement (M9.6; mekanik senter+denah & urutan listrik). Evaluasi murni di
## core/basement.rpy; uji ini menjaga logika DAN integritas konten kasus 1 di
## cases/case01/b4_basement.rpy (pintu off-plan benar-benar tidak tercatat di
## denah resmi; kunci panel memuat tiap id tepat sekali). Murni logika: tidak
## menyentuh meteran (tambah_ketakutan dipanggil konten, bukan di sini).

init python:
    def jalankan_uji_basement():
        u = Uji("M9Basement")
        u.simpan()
        try:
            ## --- Logika denah ---
            u.cek("denah: pintu off-plan benar",
                  evaluasi_denah(BASEMENT_RUANG_BENAR, BASEMENT_RUANG_BENAR))
            u.cek("denah: pintu lain salah",
                  not evaluasi_denah("p_dapur", BASEMENT_RUANG_BENAR))
            u.cek("denah: None salah",
                  not evaluasi_denah(None, BASEMENT_RUANG_BENAR))

            ## --- Integritas konten denah ---
            nama_benar = [p["nama"] for p in BASEMENT_PINTU
                          if p["id"] == BASEMENT_RUANG_BENAR]
            u.cek("denah: pintu jawaban ada", len(nama_benar) == 1)
            if nama_benar:
                u.cek("denah: jawaban TIDAK tercatat di denah resmi",
                      nama_benar[0] not in BASEMENT_DENAH_RESMI)
            u.cek("denah: ada lebih dari satu pintu",
                  len(BASEMENT_PINTU) > 1)

            ## --- Logika urutan listrik ---
            kunci = BASEMENT_PANEL_KUNCI
            u.cek("listrik: urutan tepat",
                  evaluasi_urutan_listrik(kunci, kunci))
            u.cek("listrik: urutan terbalik salah",
                  not evaluasi_urutan_listrik(list(reversed(kunci)), kunci))
            u.cek("listrik: kurang elemen salah",
                  not evaluasi_urutan_listrik(kunci[:-1], kunci))
            u.cek("listrik: lebih elemen salah",
                  not evaluasi_urutan_listrik(kunci + [kunci[0]], kunci))
            u.cek("listrik: kosong salah",
                  not evaluasi_urutan_listrik([], kunci))
            u.cek("listrik: salinan list tepat",
                  evaluasi_urutan_listrik(list(kunci), kunci))

            ## --- Integritas konten panel ---
            id_panel = [b["id"] for b in BASEMENT_PANEL]
            u.cek("listrik: kunci memakai tiap panel tepat sekali",
                  sorted(kunci) == sorted(id_panel))

            ## --- Gate pembukaan basement di papan (pemilik 2026-12-07) ---
            ## Hanya muncul bila semua bukti area 3 terkumpul DAN kesimpulan
            ## `benar` (`hasil_analisis["c01"]`); bukan hanya menyelesaikan
            ## area 3. State di-snapshot Uji.simpan()/pulihkan().
            def _ids_lokasi():
                return [l["id"] for l in daftar_lokasi()]

            area3 = [id for id, b in BUKTI.items()
                     if b["lokasi"] == "c01_ruang_arsip"]
            for id in area3:
                bukti_ditemukan.discard(id)
            hasil_analisis.pop("c01", None)
            u.cek("gate: kosong tertutup", "c01_basement" not in _ids_lokasi())

            bukti_ditemukan.update(area3)
            u.cek("gate: area3 saja tertutup",
                  "c01_basement" not in _ids_lokasi())

            hasil_analisis["c01"] = "salah"
            u.cek("gate: kesimpulan salah tertutup",
                  "c01_basement" not in _ids_lokasi())

            hasil_analisis["c01"] = "sebagian"
            u.cek("gate: kesimpulan sebagian tertutup",
                  "c01_basement" not in _ids_lokasi())

            hasil_analisis["c01"] = "benar"
            u.cek("gate: area3 + kesimpulan benar terbuka",
                  "c01_basement" in _ids_lokasi())

            if area3:
                bukti_ditemukan.discard(area3[0])
                u.cek("gate: area3 tak lengkap + kesimpulan benar tertutup",
                      "c01_basement" not in _ids_lokasi())
        finally:
            u.pulihkan()
        return u.laporan()


label uji_basement:
    if config.developer:
        $ hasil = jalankan_uji_basement()
        "[hasil!q]"
    return
