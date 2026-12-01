## Uji M8 (developer). Penyelesaian kasus: pemetaan tiga ending, pencatatan
## ke persistent, laporan, dan pesan penutup koordinator. Semua memakai data
## uji (ENDINGS/ANALISIS/BUKTI sintetis) dan dipulihkan di finally.
##
## Layar laporan dan tampilan pesan tidak diuji di sini (membuka interaksi);
## uji ini membuktikan logika murni dan state yang dibaca layar.

init python:
    def jalankan_uji_m8():
        u = Uji("M8")
        u.simpan()
        simpan_endings = salin_registry(ENDINGS)
        simpan_analisis = salin_registry(ANALISIS)
        simpan_bukti = salin_registry(BUKTI)

        def siapkan(hasil, cara="pemakaman", rasio="normal", takut="normal"):
            ## Siapkan state minimum untuk satu sel matriks. hasil None =
            ## kasus belum pernah dianalisis.
            global status_rasio, status_takut, laporan_terakhir
            global analisis_aktif, analisis_slot_aktif
            hasil_analisis.clear()
            if hasil is not None:
                hasil_analisis["uji"] = hasil
            status_rasio = rasio
            status_takut = takut
            laporan_terakhir = None
            analisis_aktif = ""
            analisis_slot_aktif = None
            analisis_pilihan.clear()
            return {"kasus": "uji", "cara": cara}

        def cek_sel(nama, hasil, cara, rasio, takut, ending, alasan):
            laporan = selesaikan_kasus(siapkan(hasil, cara, rasio, takut))
            u.cek(
                nama,
                laporan["ending"] == "uji_" + ending
                and laporan["alasan"] == alasan,
            )
            return laporan

        try:
            ENDINGS.clear()
            def_ending(
                "uji_baik", "Baik", "Laporan baik.",
                teks_koordinator="Pesan baik.",
                teks_alasan={"pemakaman": "Alasan baik."},
            )
            def_ending(
                "uji_netral", "Netral", "Laporan netral.",
                teks_koordinator="Pesan netral.",
            )
            def_ending(
                "uji_buruk", "Buruk", "Laporan buruk.",
                teks_koordinator="Pesan buruk.",
                teks_alasan={
                    "meter": "Kasus dihentikan.",
                    "tanpa_sumber": "Sumber tidak ditemukan.",
                    "salah_baca": "Bukti salah dibaca.",
                },
            )

            u.cek(
                "def_ending menyimpan teks koordinator",
                ENDINGS["uji_baik"]["teks_koordinator"] == "Pesan baik.",
            )
            u.cek(
                "def_ending menyimpan teks alasan",
                ENDINGS["uji_buruk"]["teks_alasan"]["meter"] == "Kasus dihentikan.",
            )

            ## Matriks analisis x pilihan (tanpa meteran ekstrem).
            laporan = cek_sel(
                "benar+pemakaman -> baik",
                "benar", "pemakaman", "normal", "normal", "baik", "pemakaman",
            )
            u.cek(
                "laporan memakai judul dan teks ending",
                laporan["judul"] == "Baik"
                and laporan["teks_laporan"] == "Laporan baik.",
            )
            u.cek(
                "laporan menyimpan label keputusan",
                laporan["label_cara"] == "Pemakaman layak",
            )
            u.cek(
                "laporan menyimpan pesan koordinator",
                laporan["teks_koordinator"] == "Pesan baik.",
            )
            u.cek(
                "laporan menyimpan teks alasan",
                laporan["teks_alasan"] == "Alasan baik.",
            )

            cek_sel(
                "benar+pengusiran -> netral",
                "benar", "pengusiran", "normal", "normal", "netral", "pengusiran",
            )
            cek_sel(
                "benar+tutup -> buruk",
                "benar", "tutup", "normal", "normal", "buruk", "tanpa_sumber",
            )
            cek_sel(
                "sebagian+pemakaman -> netral",
                "sebagian", "pemakaman", "normal", "normal", "netral", "sebagian",
            )
            cek_sel(
                "sebagian+pengusiran -> netral",
                "sebagian", "pengusiran", "normal", "normal", "netral", "sebagian",
            )
            cek_sel(
                "sebagian+tutup -> buruk",
                "sebagian", "tutup", "normal", "normal", "buruk", "tanpa_sumber",
            )
            cek_sel(
                "salah+pemakaman -> buruk",
                "salah", "pemakaman", "normal", "normal", "buruk", "salah_baca",
            )
            cek_sel(
                "salah+pengusiran -> buruk",
                "salah", "pengusiran", "normal", "normal", "buruk", "salah_baca",
            )
            cek_sel(
                "salah+tutup -> buruk",
                "salah", "tutup", "normal", "normal", "buruk", "tanpa_sumber",
            )
            cek_sel(
                "tanpa analisis+pemakaman -> buruk",
                None, "pemakaman", "normal", "normal", "buruk", "tanpa_sumber",
            )
            cek_sel(
                "tanpa analisis+pengusiran -> buruk",
                None, "pengusiran", "normal", "normal", "buruk", "tanpa_sumber",
            )
            cek_sel(
                "tanpa analisis+tutup -> buruk",
                None, "tutup", "normal", "normal", "buruk", "tanpa_sumber",
            )

            ## M8.3: meteran ekstrem memaksa buruk, menang atas pilihan.
            laporan = cek_sel(
                "rasionalitas habis memaksa buruk",
                "benar", "pemakaman", "habis", "normal", "buruk", "meter",
            )
            u.cek(
                "teks alasan meter dipakai",
                laporan["teks_alasan"] == "Kasus dihentikan.",
            )
            cek_sel(
                "ketakutan penuh memaksa buruk",
                "benar", "pemakaman", "normal", "penuh", "buruk", "meter",
            )
            cek_sel(
                "meter ekstrem menang atas tutup",
                "benar", "tutup", "habis", "normal", "buruk", "meter",
            )
            cek_sel(
                "meter ekstrem menang atas analisis kosong",
                None, "pemakaman", "normal", "penuh", "buruk", "meter",
            )

            ## Pencatatan persistent dan idempotensi.
            siapkan("benar", "pemakaman")
            selesaikan_kasus({"kasus": "uji", "cara": "pemakaman"})
            u.cek(
                "ending tercatat di persistent",
                "uji_baik" in persistent.endings,
            )
            jumlah = len(persistent.endings)
            selesaikan_kasus({"kasus": "uji", "cara": "pemakaman"})
            u.cek(
                "catat ending tidak menggandakan",
                len(persistent.endings) == jumlah,
            )

            ## Ending belum terdaftar: KeyError sebelum persistent berubah.
            ENDINGS.pop("uji_baik")
            jumlah = len(persistent.endings)
            try:
                selesaikan_kasus(siapkan("benar", "pemakaman"))
                u.cek("ending tidak terdaftar ditolak", False)
            except KeyError:
                u.cek(
                    "ending tidak terdaftar tidak mencatat",
                    len(persistent.endings) == jumlah,
                )
            def_ending(
                "uji_baik", "Baik", "Laporan baik.",
                teks_koordinator="Pesan baik.",
                teks_alasan={"pemakaman": "Alasan baik."},
            )

            ## Payload rusak adalah bug konten: selalu ValueError.
            payload_rusak = (
                None,
                "pemakaman",
                {},
                {"kasus": "", "cara": "pemakaman"},
                {"kasus": "uji", "cara": "salah"},
            )
            for i, payload in enumerate(payload_rusak):
                try:
                    selesaikan_kasus(payload)
                    u.cek("payload rusak ditolak #" + str(i), False)
                except ValueError:
                    pass

            ## tentukan_ending murni: tidak mengubah meteran/pilihan.
            siapkan("benar", "pemakaman")
            rasio_awal = rasionalitas.nilai
            takut_awal = ketakutan.nilai
            pilihan_awal = dict(analisis_pilihan)
            ending, alasan = tentukan_ending(
                {"kasus": "uji", "cara": "pemakaman"}
            )
            u.cek(
                "tentukan_ending mengembalikan id dan alasan",
                ending == "uji_baik" and alasan == "pemakaman",
            )
            u.cek(
                "tentukan_ending tidak mengubah meteran",
                rasionalitas.nilai == rasio_awal
                and ketakutan.nilai == takut_awal,
            )
            u.cek(
                "tentukan_ending tidak mengubah pilihan analisis",
                analisis_pilihan == pilihan_awal,
            )

            ## M8.1: proses_analisis menyimpan simpulan untuk ending.
            ANALISIS.clear()
            def_analisis(
                "uji",
                [("entitas", ["b1"])],
                {"entitas": "b1"},
                [],
            )
            mulai_analisis("uji")
            analisis_pilihan["entitas"] = "b1"
            hasil = proses_analisis()
            u.cek(
                "proses_analisis mencatat hasil",
                hasil == "benar" and hasil_analisis.get("uji") == "benar",
            )

            ## Laporan memuat temuan yang sudah dimiliki pemain.
            BUKTI.clear()
            BUKTI["uji_bukti"] = dict(
                judul="Bukti Uji",
                deskripsi="Deskripsi uji.",
                lokasi="uji",
            )
            bukti_ditemukan.add("uji_bukti")
            laporan = selesaikan_kasus(siapkan("benar", "pemakaman"))
            u.cek(
                "laporan memuat temuan",
                laporan["temuan"] == ["Bukti Uji"],
            )

            ## M8.4: laporan ditutup pesan koordinator (mekanisme M6).
            catat_pesan(
                "telepon", "koordinator", laporan["teks_koordinator"]
            )
            u.cek(
                "pesan koordinator tercatat setelah laporan",
                riwayat_pesan[-1:]
                == [("telepon", "koordinator", "Pesan baik.")],
            )
        finally:
            pulihkan_registry(ENDINGS, simpan_endings)
            pulihkan_registry(ANALISIS, simpan_analisis)
            pulihkan_registry(BUKTI, simpan_bukti)
            u.pulihkan()

        return u.laporan()


label uji_m8:
    if config.developer:
        $ hasil = jalankan_uji_m8()
        "[hasil!q]"
    return
