## M9.8 `b6_penyelesaian` — penyelesaian kasus 1.
##
## Setelah area 4 (basement) selesai, story **otomatis melanjutkan** (tidak ke
## papan dulu). Untuk kasus satu: percakapan dengan **Suhendra** lagi. Zayn
## memberikan **laporan** + **kesimpulan** dari hasil penelusuran. Dari sini,
## **pilihan yang mempengaruhi ending**: `cara` penyelesaian
##   "pemakaman"  -> jasad diserahkan ke klien untuk diuruskan penguburan layak
##   "pengusiran" -> ritual pengusiran paksa tanpa memindahkan jasad
##   "tutup"      -> menutup kasus tanpa menemukan sumber
##
## `$ laporan = selesaikan_kasus({"kasus": "c01", "cara": cara})` (M8.1; membaca
## `hasil_analisis`, meteran, `CARA_PENYELESAIAN`; mencatat `persistent.endings`;
## `laporan_terakhir`); `call screen laporan`. Ending (PRD §7.6):
##   Baik   = kesimpulan benar + pemakaman   -> `c01_baik`
##   Netral = kesimpulan benar + pengusiran  -> `c01_netral`
##            (atau kesimpulan `sebagian`)   -> `c01_netral`
##   Buruk  = kesimpulan `salah` / menutup kasus tanpa sumber / meteran ekstrem
##            / kesimpulan kosong             -> `c01_buruk`
##
## Canon (PRD §7.1, §10; pemeriksaan sensitif non-eksplisit): pelaku tidak
## diketahui; identitas korban tidak ditelusuri; cara jasad berada di ruang
## listrik tak dijelaskan; korban mendapat penanganan tertahan dan hormat. Tidak
## ada nama korban, tidak ada penjelasan pelaku. IHM swasta-supranatural. Konten
## ini penutup penyelesaian; penutup penyelesaian laporan + pencairan bayaran
## koordinator (PRD §7.4 babak 7) menyusul M9.9.
##
## Sprite (D-55/D-56): Suhendra = NPC di kiri (`spr_npc_kiri`); pembicara IHM
## bergantian di slot kanan (`pembicara`); non-pembicara `*_pudar`;
## `with dissolve`. Jendela dialog dijaga tetap terbuka.

init python:
    ## Ending kasus 1 (PRD §7.6; kontrak endings.rpy M8; id stabil, tidak boleh
    ## diganti nama). `tentukan_ending()` memetakan `cara` + `hasil_analisis` +
    ## meteran ke id `c01_baik` / `c01_netral` / `c01_buruk`.
    def_ending(
        "c01_baik",
        "Baik",
        "Jasad korban ditemukan dan diserahkan kepada klien untuk diuruskan "
        "penguburan yang layak. Korban tidak pernah dikuburkan dengan layak "
        "sejak 2008. Jangkar gangguan terkonfirmasi dan ditangani; arwah tenang, "
        "gangguan berhenti.",
        teks_koordinator=(
            "Koordinator IHM mencatat kasus C01 berakhir Baik. Laporan diserahkan. "
            "Pemindahan jasad + penguburan layak diurus klien; pencairan pembayaran "
            "menunggu penutup kasus."
        ),
        teks_alasan={
            "pemakaman": "Simpulan dibaca utuh, lalu jasad korban diserahkan kepada klien untuk diuruskan dengan layak.",
        },
    )
    def_ending(
        "c01_netral",
        "Netral",
        "Ritual pengusiran paksa dijalankan tanpa memindahkan jasad. Jangkar "
        "terkonfirmasi, tapi akar penyebab tidak diatasi. Gangguan reda sementara; "
        "akar belum selesai.",
        teks_koordinator=(
            "Koordinator IHM mencatat kasus C01 berakhir Netral. Gangguan reda "
            "sementara; akar belum selesai. Pencairan terbatas menunggu penutup kasus."
        ),
        teks_alasan={
            "pengusiran": "Simpulan dibaca utuh, tetapi jasad korban tidak dipindahkan; pengusiran hanya meredakan gangguan untuk sementara.",
            "sebagian": "Bukti hanya cukup untuk sebagian simpulan; yang bisa ditunjukkan ditutup dengan hati-hati.",
        },
    )
    def_ending(
        "c01_buruk",
        "Buruk",
        "Kasus ditutup atau pembacaan bukti keliru; sumber gangguan tidak "
        "dihadapi. Arwah makin marah, gangguan berlanjut.",
        teks_koordinator=(
            "Koordinator IHM mencatat kasus C01 berakhir Buruk. Gangguan berlanjut. "
            "Laporan apa adanya diserahkan; pencairan pembayaran ditunda."
        ),
        teks_alasan={
            "tanpa_sumber": "Kasus ditutup sebelum sumber gangguan ditemukan dan dihadapi.",
            "salah_baca": "Simpulan yang dicatat keliru; bukti dibaca dengan cara yang salah.",
            "meter": "Zayn dan Lily sampai di ujung kekuatan mereka sebelum kasus ini selesai.",
        },
    )


label c01_b6_penyelesaian:
    scene bg_c01_hotel with fade

    "Kami kembali ke ruang depan. Suhendra sudah menunggu di kursi pemilik, kertas melipat di atas meja, kunci basement masih di tangan Zayn."
    show spr_suhendra_default as suhendra at spr_npc_kiri with dissolve
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Pak Suhendra."
    suhendra "Kalian ketemu apa di basement. Saya bisa melihatnya di wajah kalian."
    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Bukan hanya apa. Juga di mana."
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Kami punya laporan. Boleh kami sampaikan?"

    suhendra "Saya mendengarkan."

    ## --- Laporan & kesimpulan Zayn (hasil penelusuran) ---
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Ringkasnya: gangguan kelistrikan + hawa berat di hotel ini mulai bersamaan sejak 2008, bukan masalah hawa dingin kosmetik."
    z "Buku keluhan era masih beroperasi + arsip koran + cerita kru sisa menunjukkan ada orang hilang di sekitar hotel ±2008; kasusnya tidak pernah jelas. Hotel pernah tidak laku, terus terangkat sejak kejadian itu, hingga kasus ini 2023."
    z "Arsip penjaga + denah + renovasi menunjukkan satu ruang listrik untuk hotel lama diakali di luar denah resmi. Di basement kami konfirmasi ruang itu ada; panel rusak berkarat, ada genangan, hawa berat memuncak di titik itu."
    z "Kronologi menurut arsip: 2008 - kejadian & gangguan mulai; hingga ~2013 operasional tersisa; lalu hotel gagal dijual, Suhendra menyewa IHM."

    ## Simpulan dinilai mekanik (M7); basement dibuka bila `benar`, tetapi
    ## rendering tetap membaca `hasil_analisis` apa adanya untuk jujur.
    $ hasil_c01 = hasil_analisis.get("c01", "")

    if hasil_c01 == "benar":
        z "Simpulan kami: **jenis entitas**nya arwah gentayangan yang terikat jasad. **Lokasi jangkar**nya basement, khususnya ruang listrik diakali di luar denah. Jangkar terkonfirmasi di lokasi."
        z "Jasad korban ditemukan, ditangani tertahan dan hormat. Dendam yang dihadapi adalah korban yang tidak dikuburkan layak. Kami tidak tebak-tebak siapa pelakunya, siapa nama korbannya, atau bagaimana jasad sampai di sana; laporan kami tidak bisa mengisi bagian itu."
    elif hasil_c01 == "sebagian":
        z "Simpulan kami sebagian: sebagian simpulan cocok, tapi bukti tak cukup untuk jangkar + entitas penuh. Kami menutup hanya yang bisa ditunjukkan."
    elif hasil_c01 == "salah":
        z "Kesimpulan yang terakhir kami catat keliru. Kami koreksi jujur daripada memaksakan jawaban."
    else:
        z "Bukti kami tak cukup untuk menutup simpulan; kami menuliskan itu."

    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Inti mudah diberi nama. Menutupnya saja yang berat."
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Jenis + lokasi kami simpulkan. Yang tersisa: bagaimana menghadapinya."

    suhendra "Dan apa arti temuan itu untuk gedung ini?"
    z "Jasadnya harus dipindahkan + diuruskan dengan layak; sumber gangguan di ruang listrik harus dihadapi, bukan ditutup rapi. Pilihan yang ada saya sampaikan seadanya."

    ## Dampak meteran di cerita (hanya membaca status, R2). Bila meteran
    ## ekstrem, kondisi Zayn/Lily terlihat sebelum pilihan penyelesaian,
    ## sehingga ending buruk karena meteran (M8.3) punya sebab yang terbaca.
    if status_takut in ("tinggi", "penuh"):
        show spr_lily_default as pembicara at spr_lily_kanan with dissolve
        l "Zayn... beratnya masih terbawa. Tanganku belum berhenti gemetar."
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Kita selesaikan di meja ini. Setelah itu kita keluar."
    if status_rasio in ("rendah", "habis"):
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Aku akan menjawab pelan-pelan. Kepalaku belum sejernih tadi pagi."

    menu:
        "Bagaimana menghadapi arwah korban?"

        "Pemakaman layak.":
            ## Kesimpulan `benar` + pemakaman -> `c01_baik`. Jasad diserahkan ke
            ## klien untuk diuruskan penguburan yang layak; arwah tenang; gangguan
            ## berhenti. Pilihan ini paling melayani ketulusan peringatan konten.
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Pilihan pertama: memindahkan jasad untuk penguburan yang layak."
            suhendra "Kalau itu menghentikan ini... saya sudah lewat lama harusnya mengaturnya."
            $ cara = "pemakaman"

        "Pengusiran paksa.":
            ## Kesimpulan `benar` + pengusiran -> `c01_netral`. Ritual pengusiran
            ## paksa tanpa memindahkan jasad; gangguan reda sementara; akar belum
            ## selesai. Jasad sudah ditemukan; memindahkannya adalah langkah lain.
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Pilihan kedua: ritual pengusiran paksa. Jasad kami tidak pindahkan; akar belum tuntas."
            suhendra "Cuma mengusirnya... mudah kedengarannya."
            $ cara = "pengusiran"

        "Menutup kasus.":
            ## `cara="tutup"` -> `c01_buruk`. Menutup tanpa melakukan penyelesaian;
            ## jangkar sudah ditemukan tetapi tidak dihadapi; arwah makin marah;
            ## gangguan berlanjut. Bukan "bukti tak cukup" karena kesimpulan
            ## `benar`, melainkan memilih menutup kasus meski sumber diketahui.
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Pilihan ketiga: menutup kasus. Saya mencatat apa yang kami temukan, tapi sumber tidak kami hadapi."
            suhendra "Jadi jangkar tahu. Bukan berarti kita membiarkannya."
            $ cara = "tutup"

    ## Penyelesaian: evaluasi ending + laporan + persistent; tidak menampilkan
    ## apa pun di `selesaikan_kasus()`, konten memanggil `call screen laporan`.
    $ laporan = selesaikan_kasus({"kasus": "c01", "cara": cara})

    hide pembicara with dissolve
    hide suhendra with dissolve

    call screen laporan

    $ c01_kasus_selesai = True

    ## Setelah ending, cerita langsung lanjut ke penutup (PRD §7.4 babak 7):
    ## percakapan telepon dengan koordinator di layar hitam tanpa sprite, lalu
    ## kembali ke menu utama. `c01_b7_penutup` mengakhiri sesi permainan.
    call c01_b7_penutup
    return
