## Data kasus 1 (M9.1/M9.4). Diisi saat init (prioritas 0) supaya registry dan
## fungsi def_* dari core (init -40) sudah siap. Tidak diubah saat runtime.
##
## Isi: bukti, hotspot, firasat, analisis, dan lokasi papan navigasi.
##
## Analisis (M9.7, diisi 2026-12-07; permintaan pemilik "analisis & simpulan
## bisa diklik"): dua slot simpulan mengikuti PRD §7.5 — **Jenis Entitas** dan
## **Lokasi Jangkar**. Mekaniknya sudah ada di core/deduction.rpy (M7) dan
## ui/screen_analisis.rpy; data di bawah yang membuat buku Analisis di papan
## aktif (sensitive `kasus in ANALISIS`, lihat core/navigation.rpy).

init python:
    ## Lokasi papan navigasi. Posisi = koordinat 1920x1080 untuk polaroid 360x300.
    def_lokasi("c01_lobi", "Lobi Hotel", "c01_b2_lobi", (780, 470))

    ## Pembukaan progresif (keputusan pemilik proyek 2026-12-06): lokasi kedua
    ## hanya muncul di papan setelah semua bukti lobi terkumpul, supaya pemain
    ## tidak bisa menyimpulkan lokasi misteri dari lokasi yang terkunci.
    ## Lantai atas tidak punya bukti (babak branch choice), jadi status
    ## tuntasnya dibaca dari flag selesai, bukan semua_bukti_lokasi().
    def_lokasi("c01_lantai_atas", "Lantai Atas", "c01_b2_lantai_atas", (1160, 470),
               syarat=lambda: semua_bukti_lokasi("c01_lobi"),
               selesai=lambda: c01_lantai_atas_selesai)

    ## Pembukaan progresif M9.5 (keputusan pemilik proyek 2026-12-07): lokasi
    ## ketiga hanya muncul setelah scene lantai atas selesai. Gate Basement
    ## menyusul M9.6 lewat `semua_bukti_lokasi("c01_ruang_arsip")`.
    def_lokasi("c01_ruang_arsip", "Ruang Arsip", "c01_b3_riset", (960, 120),
               syarat=lambda: c01_lantai_atas_selesai)

    ## Pembukaan progresif M9.6 (disetujui pemilik proyek 2026-12-07): basement
    ## (area 4) hanya muncul setelah semua bukti ruang arsip terkumpul.
    ## Tambahan 2026-12-07 (permintaan pemilik): basement hanya terbuka ketika
    ## **kesimpulan benar** — `hasil_analisis["c01"] == "benar"`; syaratnya
    ## bukan hanya menyelesaikan area 3. Tidak ada deadlock: kombinasi `benar`
    ## hanya memakai bukti ruang arsip (`c01_arsip_hilang_2008`,
    ## `c01_denah_ruang_listrik`), jadi kesimpulan `benar` otomatis berarti
    ## semua bukti area 3 terkumpul. Syarat area3 tetap disertakan agar kuat.
    ## Posisi kiri-atas (560,120): tidak menabrak stempel/ponsel/perkamen di papan.
    def_lokasi("c01_basement", "Basement B1", "c01_b4_basement", (560, 120),
               syarat=lambda: semua_bukti_lokasi("c01_ruang_arsip")
                              and hasil_analisis.get("c01") == "benar")

    ## Jalur menghentikan kasus lewat ponsel di papan (permintaan pemilik
    ## 2026-12-08). Label pembungkus mengakhiri sesi; isi percakapan ada di
    ## label terpisah.
    def_menyerah("c01", "c01_b8_menyerah")


    def_bukti(
        "c01_keluhan_tamu",
        "Buku keluhan lama",
        "Catatan tamu 2008-2013: lampu berkedip dan hawa dingin muncul bersamaan, "
        "lalu isu \"hotel terkutuk\" mulai ditulis di margin.",
        "c01_lobi")

    def_bukti(
        "c01_kehilangan_2008",
        "Kehilangan 2008",
        "Cerita kru sisa: gangguan listrik makin sering sejak 2008, dan sekitar "
        "waktu itu ada orang hilang di sekitar hotel yang kasusnya tidak pernah jelas.",
        "c01_lobi")
    def_bukti(
        "c01_arsip_hilang_2008",
        "Arsip koran & buku tamu 2008",
        "Arsip penjaga: buku tamu dan salinan koran 2008 mencatat ada orang "
        "hilang di sekitar hotel; nama tidak tercatat jelas. Kasusnya tidak "
        "pernah jelas. Pola ini mengarah pada arwah, bukan perkara pidana; "
        "identitas korban tidak ditelusuri.",
        "c01_ruang_arsip")

    def_bukti(
        "c01_denah_ruang_listrik",
        "Denah & renovasi basement",
        "Denah hotel resmi dan catatan renovasi penjaga: satu ruang listrik "
        "untuk hotel lama diakali di luar denah resmi. Gangguan kelistrikan "
        "dan hawa berat mengarah ke lokasi jangkar di basement; tidak dijawab "
        "apa yang ada di dalamnya.",
        "c01_ruang_arsip")

    ## Bukti konfirmasi jangkar di lokasi (PRD §7.5; M9.6 basement). Tertahan
    ## dan hormat: tanpa nama korban, tanpa penjelasan cara jasad berada di
    ## ruang listrik, tanpa bau bangkai (yang ada karat, apek, anyir logam).
    def_bukti(
        "c01_konfirmasi_ruang_listrik",
        "Konfirmasi ruang listrik basement",
        "Panel rusak berkarat, genangan tipis, dan hawa berat memuncak tepat "
        "di ruang listrik yang diakali di luar denah resmi. Jangkar gangguan "
        "terkonfirmasi di lokasi; apa yang ada di dalamnya tidak dijawab, dan "
        "bagaimana ia sampai di sana tidak dapat dijelaskan secara teknis.",
        "c01_basement")

    ## Analisis kasus 1 (PRD §7.5; mekanik core/deduction.rpy M7, layar
    ## ui/screen_analisis.rpy). Dua simpul:
    ##   - Jenis Entitas  -> arwah gentayangan terikat jasad.
    ##   - Lokasi Jangkar -> basement, mengarah ke ruang listrik.
    ## `benar` = kombinasi yang dinilai benar (ending baik tersedia).
    ## `sebagian` = satu simpul tepat, satu mundur ke bukti lebih lemah
    ## (ending netral). Kombinasi lain dinilai `salah` (penalti rasionalitas).
    ## Canon: pelaku tak diketahui; identitas korban tak ditelusuri; cara jasad
    ## berada di ruang listrik tak dijelaskan — bukti pun tidak menutup itu.
    def_analisis(
        "c01",
        [
            ("Jenis Entitas", ["c01_arsip_hilang_2008", "c01_kehilangan_2008"]),
            ("Lokasi Jangkar", ["c01_denah_ruang_listrik"]),
        ],
        ## Benar: entitas dari arsip orang hilang 2008 (bukan perkara pidana);
        ## jangkar dari denah ruang listrik diakali di basement.
        {
            "Jenis Entitas": "c01_arsip_hilang_2008",
            "Lokasi Jangkar": "c01_denah_ruang_listrik",
        },
        ## Sebagian: jangkar tepat tapi entitas hanya dari cerita kru lobi;
        ## entitas tepat tapi jangkar mundur ke buku keluhan (gejala, bukan
        ## lokasi jangkar); atau entitas tepat dan jangkar dari konfirmasi
        ## langsung di basement (adil bagi pemain yang mengonfirmasi di lokasi).
        [
            {
                "Jenis Entitas": "c01_kehilangan_2008",
                "Lokasi Jangkar": "c01_denah_ruang_listrik",
            },
            {
                "Jenis Entitas": "c01_arsip_hilang_2008",
                "Lokasi Jangkar": "c01_keluhan_tamu",
            },
            {
                "Jenis Entitas": "c01_arsip_hilang_2008",
                "Lokasi Jangkar": "c01_konfirmasi_ruang_listrik",
            },
        ],
    )

    ## Area hotspot mengikuti objek pada bg_c01_lobi.webp (dicalibrasi pada
    ## kanvas 1920x1080): buku di meja resepsionis kiri, pintu samping tempat
    ## penjaga muncul (kiri tengah), dan kursi di sudut kanan untuk housekeeping.
    def_hotspot("c01_lobi", "buku_keluhan", (315, 570, 140, 100), "c01_lobi_buku_keluhan")
    def_hotspot("c01_lobi", "penjaga", (450, 340, 120, 210), "c01_lobi_penjaga")
    def_hotspot("c01_lobi", "housekeeping", (1370, 640, 300, 220), "c01_lobi_housekeeping")

    ## Firasat lobi: makin sering dipakai, makin spesifik. Versi samar dipakai
    ## saat ketakutan tinggi (mekanisme firasat.rpy), jadi teksnya sengaja tidak
    ## menambah jawaban baru.
    def_firasat(
        "c01_lobi",
        "Ada sesuatu yang tertinggal di lantai ini. Bukan benda.",
        "Aku tidak yakin. Mungkin hanya gedung tua.")
    def_firasat(
        "c01_lobi",
        "Dinginnya bukan dari AC. Rasanya seperti ada yang menunggu.",
        "Ada sesuatu. Aku tidak bisa menjelaskannya.")
    def_firasat(
        "c01_lobi",
        "Ada yang pernah terjadi di bawah sini. Lantainya... mengingatnya.",
        "Jangan turun dulu. Aku belum siap.")
