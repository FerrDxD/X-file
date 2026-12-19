## Data kasus 2 — "Kuyang di Kampung Banten"
## Diisi saat init (prioritas 0) supaya registry dan fungsi def_* dari core (init -40) sudah siap.
## Tidak diubah saat runtime.

init python:
    ## Lokasi papan navigasi. Posisi = koordinat 1920x1080 untuk polaroid 360x300.
    def_lokasi("c02_balai", "Balai Desa", "c02_b1_briefing", (780, 470))

    ## Kandang buka setelah briefing selesai (pakai flag, bukan bukti — balai tidak punya bukti)
    def_lokasi("c02_kandang", "Kandang Ternak", "c02_b2_kandang", (1160, 470),
               syarat=lambda: c02_balai_diperkenalkan)

    ## Lokasi ketiga: buka setelah kandang selesai
    def_lokasi("c02_rumah_warga", "Rumah Warga Saksi", "c02_b3_rumah_warga", (960, 120),
               syarat=lambda: semua_bukti_lokasi("c02_kandang"))

    ## Lokasi keempat: buka setelah percakapan rumah warga selesai (spec §2).
    ## Memakai flag selesai, bukan semua_bukti_lokasi: opsi terburu-buru di
    ## rumah warga tidak menghasilkan bukti, jadi syarat bukti akan mengunci
    ## pemain (soft-lock).
    def_lokasi("c02_rumah_sesepuh", "Rumah Sesepuh", "c02_b4_rumah_sesepuh", (560, 120),
               syarat=lambda: c02_rumah_warga_selesai)

    ## Lokasi kelima (kebun/kuburan): buka setelah semua bukti rumah sesepuh.
    ## Analisis `benar` TIDAK dijadikan syarat di sini: kombinasi `benar`
    ## memakai c02_tanah_terganggu yang baru didapat DI kebun, jadi syarat itu
    ## membuat kebun tidak pernah bisa dibuka (soft-lock). Analisis `benar`
    ## dipakai untuk membuka hotspot lubang_gali (lihat def_hotspot).
    def_lokasi("c02_kebun", "Kebun / Kuburan", "c02_b5_kebun", (1360, 470),
               syarat=lambda: semua_bukti_lokasi("c02_rumah_sesepuh"))

    ## Jalur menghentikan kasus lewat ponsel di papan
    def_menyerah("c02", "c02_b9_menyerah")


    ## BUKTI (5 butir, menutup 2 simpul analisis)
    def_bukti(
        "c02_jejak_rapi",
        "Jejak Kaki Rapi di Kandang",
        "Jejak telapak kaki manusia (bukan hewan), pola teratur menuju pintu kandang, "
        "tidak acak seperti pencuri biasa. Arah jejak mengarah ke arah kebun di belakang.",
        "c02_kandang")

    def_bukti(
        "c02_ketukan_kaca",
        "Kesaksian Ketukan Kaca",
        "Ibu Sari, warga saksi, mendengar ketukan berulang di jendela kamar tidur malam hari, "
        "tinggi ±1,8 m — tidak bisa dijangkau anak atau hewan. Pelaku sengaja menakuti warga "
        "supaya tidak keluar rumah saat mencuri ternak.",
        "c02_rumah_warga")

    def_bukti(
        "c02_cerita_sesepuh",
        "Cerita Sesepuh: \"Bukan Kuyang\"",
        "Kang Rudi (sesepuh) mengaku pernah lihat \"orang\" bukan \"hantu\" di malam hari; "
        "ciri-ciri kuyang tidak cocok (tidak terbang, tidak cari janin, suara tidak \"nguk-nguk\"). "
        "Arahkan ke pelaku manusia dari kampung sebelah.",
        "c02_rumah_sesepuh")

    def_bukti(
        "c02_tanah_terganggu",
        "Tanah Terganggu di Kebun",
        "Tanah segar digali & ditimbun kembali dekat pohon tua, bau tanah basah kuat, "
        "posisi strategis dekat kandang. Tali bekas mengikat sesuatu masih ada di cabang pohon.",
        "c02_kebun")

    def_bukti(
        "c02_jasad_pisau_catatan",
        "Jasad + Pisau + Catatan Harian",
        "Jasad warga (korban saksi), luka tikam pisau di perut, pisau masih tertancam/tersimpan "
        "dekat tangan, catatan harian berisi observasi pencurian ternak & identitas pelaku "
        "(warga kampung sebelah bernama Bapak Deden). Korban menemukan pencurian, ditepis, "
        "dikuburkan buru-buru.",
        "c02_kebun")


    ## HOTSPOT — Kandang Ternak (3 hotspot)
    def_hotspot("c02_kandang", "jejak_masuk", (300, 400, 200, 150), "c02_kandang_jejak_masuk")
    def_hotspot("c02_kandang", "pintu_kandang", (800, 350, 180, 220), "c02_kandang_pintu")
    def_hotspot("c02_kandang", "sudut_pakan", (1200, 500, 250, 180), "c02_kandang_pakan")

    ## HOTSPOT — Kebun (3 hotspot, lubang_gali hanya muncul setelah analisis benar)
    def_hotspot("c02_kebun", "tanah_terganggu", (600, 400, 200, 150), "c02_kebun_tanah")
    def_hotspot("c02_kebun", "pohon_tua", (1000, 200, 180, 300), "c02_kebun_pohon")
    ## Lubang gali terbuka setelah analisis `benar` (Jenis Entitas =
    ## c02_cerita_sesepuh, Lokasi Jangkar = c02_tanah_terganggu dari kebun).
    def_hotspot("c02_kebun", "lubang_gali", (700, 600, 220, 180), "c02_kebun_gali",
                syarat=lambda: hasil_analisis.get("c02") == "benar")


    ## FIRASAT LILY — 3 tingkat per lokasi (makin spesifik, versi samar otomatis saat ketakutan ≥ 70)
    def_firasat(
        "c02_kandang",
        "Tanah di sini... mengingat langkah kaki. Bukan kaki empat.",
        "Bau darah tua. Masih ada di ujung hidungku.")
    def_firasat(
        "c02_kandang",
        "Jangan lihat ke kandang. Lihat ke **arah** jejak itu pergi.",
        "Dia pergi ke belakang. Ke pohon tua.")
    def_firasat(
        "c02_kandang",
        "Ada yang dikuburkan di sana. Baru. Masih panas.",
        "Jangan gali sendirian. Zayn, pegang tanganku.")

    def_firasat(
        "c02_rumah_warga",
        "Ketukan itu... sengaja. Bukan mainan.",
        "Dia tahu kami di dalam. Dia **mau** kami takut.")
    def_firasat(
        "c02_rumah_warga",
        "Bukan kuyang. Kuyang tidak butuh ketuk pintu.",
        "Iyeu jalma. Maling. Tapi... sieun kauninga.")
    def_firasat(
        "c02_rumah_warga",
        "Anjeunna ti sabeulah. Imahna di tungtung jalan.",
        "Lamun anjeun nuturkeun tapak, anjeun bakal papanggih jeung anjeunna.")

    def_firasat(
        "c02_rumah_sesepuh",
        "Banyak yang bilang kuyang. Tapi aku rasa... berbeda.",
        "Cahya panonna manusa. Tiis, tapi manusa.")
    def_firasat(
        "c02_rumah_sesepuh",
        "Dia dari **seberang**. Bukan dari sini.",
        "Kuyang mah kasohor nguk-nguk dina hateup, ngayangan... iyeu mah sanes. Iyeu jalma.")
    def_firasat(
        "c02_rumah_sesepuh",
        "Maling ternak, tuluy nyingsieunan warga sangkan henteu wani kaluar.",
        "Catetan korban... masih aya. Di kebun. Maos.")

    def_firasat(
        "c02_kebun",
        "Tanah di sini... menangis. Sedang, dalam-dalam.",
        "Ada yang dikuburkan buru-buru. Dia **masih punya cerita**.")
    def_firasat(
        "c02_kebun",
        "Gali. Tapi siap-terima apa yang kau temukan.",
        "Pisau... masih di tangan. Catatan... di sakunya.")
    def_firasat(
        "c02_kebun",
        "Korbanna sanes kuyang. Korbanna jalma. Sarua jeung urang.",
        "Basuki kedah terang. Polisi kedah terang. Keadilan lewat bukti, sanes legenda.")

    def_firasat(
        "c02_balai",
        "Semua jalannya mengarah ke sini. Ke kebun.",
        "Kuyang cuma cerita. Yang nyata... lebih kejam.")
    def_firasat(
        "c02_balai",
        "Basuki harus tahu. Tapi... siapkah dia?",
        "Jalan ke polisi... tapi bukti kami cukup.")
    def_firasat(
        "c02_balai",
        "Selesai. Tapi bukan berarti tenang.",
        "Arwah korban... ikut pulang. Bersama Zayn.")


    ## ANALISIS — 2 Simpul (Jenis Entitas + Lokasi Jangkar)
    def_analisis(
        "c02",
        [
            ("Jenis Entitas", ["c02_ketukan_kaca", "c02_cerita_sesepuh"]),
            ("Lokasi Jangkar", ["c02_jejak_rapi", "c02_tanah_terganggu"]),
        ],
        # BENAR: Entitas = Manusia (pelaku warga sebelah), Jangkar = Kuburan di kebun
        {
            "Jenis Entitas": "c02_cerita_sesepuh",
            "Lokasi Jangkar": "c02_tanah_terganggu",
        },
        # SEBAGIAN:
        [
            # Jangkar tepat, entitas hanya dari ketukan (lemah)
            {"Jenis Entitas": "c02_ketukan_kaca", "Lokasi Jangkar": "c02_tanah_terganggu"},
            # Entitas tepat, jangkar mundur ke jejak (gejala, bukan lokasi kuburan)
            {"Jenis Entitas": "c02_cerita_sesepuh", "Lokasi Jangkar": "c02_jejak_rapi"},
            # Entitas tepat, jangkar dari bukti penutup (adil: pemain konfirmasi di lokasi)
            {"Jenis Entitas": "c02_cerita_sesepuh", "Lokasi Jangkar": "c02_jasad_pisau_catatan"},
        ],
    )


    ## KRONOLOGI (Debrief di Balai Desa). Nama variabel diberi awalan C02_
    ## supaya tidak menimpa KRONOLOGI_ITEMS c01 (b3_riset.rpy) yang dimuat
    ## lebih dulu. Format item mengikuti screen_kronologi: dict id/judul/teks.
    C02_KRONOLOGI_ITEMS = [
        dict(id="ternak_hilang", judul="Ternak warga mulai hilang berturut-turut", teks=None),
        dict(id="ketukan_mulai", judul="Ketukan kaca di rumah warga mulai terjadi", teks=None),
        dict(id="warga_gelisah", judul="Warga gelisah, menyebut kuyang, minta bantu RT", teks=None),
        dict(id="ihm_datang", judul="Zayn & Lily tiba, mulai investigasi", teks=None),
        dict(id="jejak_ditemukan", judul="Jejak kaki rapi ditemukan di kandang", teks=None),
        dict(id="sesepuh_bicara", judul="Sesepuh membuka suara: bukan kuyang, tapi manusia", teks=None),
        dict(id="kuburan_ditemukan", judul="Tanah terganggu ditemukan di kebun", teks=None),
        dict(id="jasad_ditemukan", judul="Jasad + pisau + catatan ditemukan saat digali", teks=None),
    ]

    C02_KRONOLOGI_KUNCI = [
        "ternak_hilang", "ketukan_mulai", "warga_gelisah", "ihm_datang",
        "jejak_ditemukan", "sesepuh_bicara", "kuburan_ditemukan", "jasad_ditemukan"
    ]


    ## ENDING — Kasus 2 (wajib didaftarkan supaya galeri & persistent mengenali)
    def_ending(
        "c02_baik",
        "Keadilan Lewat Bukti",
        "Jasad korban ditemukan di kuburan buru-buru di kebun. Pisau & catatan harian "
        "mengungkap pelaku: warga kampung sebelah (Bapak Deden) yang mencuri ternak & "
        "menakuti warga dengan ketukan kaca. Korban, warga kampung yang menemukan "
        "pencurian, ditepis pisau, dikuburkan buru-buru. Polisi ditangkap pelaku. Jangkar gangguan "
        "terkonfirmasi & ditangani; arwah korban tenang, gangguan berhenti.",
        teks_koordinator=(
            "Koordinator IHM mencatat kasus C02 berakhir Baik. Laporan diserahkan. "
            "Pemindahan jasad + penguburan layak + penangkapan pelaku diurus klien & polisi; "
            "pencairan pembayaran menunggu penutup kasus. 'Keadilan lewat bukti, bukan legenda.'"
        ),
        teks_alasan={
            "pemakaman": "Simpulan dibaca utuh, jasad diserahkan untuk dikuburkan layak, pelaku ditangkap polisi.",
        },
    )
    def_ending(
        "c02_netral",
        "Gangguan Reda, Akar Tersisa",
        "Basuki & warga menggali kuburan bersama / melapor ke polisi tanpa bukti fisik penutup "
        "(pisau & catatan tidak diserahkan penuh). Pelaku kabur / proses lama. Jasad dikuburkan "
        "layak, tapi akar masalah (pelaku) belum pasti terungkap penuh. Gangguan reda sementara; "
        "rasa tidak tenang tersisa di kampung.",
        teks_koordinator=(
            "Koordinator IHM mencatat kasus C02 berakhir Netral. Gangguan reda sementara; "
            "pelaku belum pasti tertangkap. Pencairan terbatas menunggu penutup kasus. "
            "'Masih ada yang tersisa.'"
        ),
        teks_alasan={
            "pengusiran": "Simpulan benar, tetapi jasad & bukti tidak diserahkan penuh; pengusiran/penanganan tidak lengkap.",
            "sebagian": "Bukti hanya cukup untuk sebagian simpulan; yang bisa ditunjukkan ditutup dengan hati-hati.",
        },
    )
    def_ending(
        "c02_buruk",
        "Kasus Ditutup, Pelaku Bebas",
        "Kasus ditutup atau pembacaan bukti keliru; sumber gangguan tidak dihadapi. "
        "Pelaku (Bapak Deden) bebas terus mencuri ternak & menakuti warga. "
        "Warga kehilangan kepercayaan IHM. Arwah korban tidak tenang.",
        teks_koordinator=(
            "Koordinator IHM mencatat kasus C02 berakhir Buruk. Gangguan berlanjut, "
            "pelaku bebas. Laporan apa adanya diserahkan; pencairan pembayaran ditunda. "
            "'IHM gagal.'"
        ),
        teks_alasan={
            "tanpa_sumber": "Kasus ditutup sebelum sumber gangguan ditemukan dan dihadapi.",
            "salah_baca": "Simpulan yang dicatat keliru; bukti dibaca dengan cara yang salah.",
            "meter": "Zayn dan Lily sampai di ujung kekuatan mereka sebelum kasus ini selesai.",
        },
    )
    def_ending(
        "c02_menyerah",
        "Menyerah",
        "Zayn dan Lily menghentikan kasus sebelum selesai. Tidak ada laporan penyelesaian "
        "yang diserahkan dan tidak ada pencairan bayaran. Gangguan di kampung tidak ditangani. "
        "Pelaku terus bebas. Korban tidak mendapat keadilan.",
        teks_koordinator=(
            "Koordinator IHM mencatat kasus C02 dihentikan, bukan diselesaikan. "
            "Tidak ada laporan yang bisa diserahkan ke klien; pencairan tidak diproses. "
            "'Kasus ini kucatat dihentikan. Bukan selesai. Tidak ada pencairan.'"
        ),
        teks_alasan={
            "menyerah": "Zayn memilih menghentikan kasus lewat ponsel, bukan menutupnya diam-diam.",
        },
    )


## Flag state kasus 2 (module level, bukan di dalam init python)
default c02_balai_diperkenalkan = False
default c02_kandang_selesai = False
default c02_kandang_diperkenalkan = False
default c02_rumah_warga_selesai = False
default c02_rumah_warga_diperkenalkan = False
default c02_rumah_sesepuh_selesai = False
default c02_rumah_sesepuh_diperkenalkan = False
default c02_kebun_selesai = False
default c02_kebun_diperkenalkan = False
default c02_analisis_selesai = False
default c02_kasus_selesai = False