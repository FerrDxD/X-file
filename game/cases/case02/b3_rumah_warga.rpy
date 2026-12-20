## Kasus 2 — Babak 2: Rumah Warga Saksi (spec kasus 2 §2, §6).
## Mekanik: branch choice (`menu:` bercaption). Empat opsi: satu metodis
## (detail ketukan) memberi bukti c02_ketukan_kaca dan rasionalitas naik;
## tiga opsi terburu-buru menurunkan rasionalitas dan menaikkan ketakutan
## (angka dari tuning.rpy, bukan hardcode).
##
## Setelah percakapan selesai, c02_rumah_warga_selesai = True membuka Rumah
## Sesepuh di papan. Latar sementara dari token (bukan aset final). Ibu Sari
## tanpa sprite (belum ada aset); barisnya tampil sebagai dialog karakter.
##
## Tanpa soft-lock: bila opsi metodis belum dipilih dan bukti c02_ketukan_kaca
## belum didapat, pemain boleh kembali ke rumah Ibu Sari dan bertanya ulang
## (opsi metodis selalu tersedia di menu). Lokasi baru terkunci permanen bila
## bukti sudah didapat.

label c02_b3_rumah_warga:
    if c02_rumah_warga_selesai and punya_bukti("c02_ketukan_kaca"):
        "Rumah Ibu Sari sudah kami tinggalkan. Lampu di terasnya masih menyala tipis."
        return

    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade
    ## Variasi audio lokasi: di dalam rumah, suara luar teredam (jam, kayu).
    $ mulai_dengung("audio/ambient/amb_rumah_malam.ogg")
    $ lokasi_survei = "c02_rumah_warga"

    if not c02_rumah_warga_diperkenalkan:
        "Rumah Ibu Sari beratap seng, berdiri paling dekat dengan kandang. Jendela kamarnya menghadap ke jalan kampung."
        $ putar_suara("audio/sfx/sfx_pintu_ketuk.ogg")
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Bu Sari? Kami dari IHM. Pak Basuki yang meminta kami datang."
        ibu_sari "Muhun... mangga lebet. Hapunten, rorompok abdi alit."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Kami hanya ingin mendengar apa yang Ibu alami."
        ibu_sari "Wengi iyeu ketukna parantos tilu kali. Abdi mah henteu percanten kana kuyang, tapi henteu terang naon iyeu."
        "Ibu Sari menggenggam ujung selendangnya. Tangannya tidak berhenti bergerak."
        hide zayn with dissolve
        hide lily with dissolve
        $ c02_rumah_warga_diperkenalkan = True
    elif c02_rumah_warga_selesai:
        "Kami mengetuk lagi pintu Ibu Sari. Ia membukanya perlahan, terkejut melihat kami kembali."
        $ putar_suara("audio/sfx/sfx_pintu_ketuk.ogg")
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Maaf mengganggu lagi, Bu. Kami ingin menanyakan hal yang belum sempat kami catat."
        ibu_sari "Muhun... mangga. Abdi masih sesah kulem ti wengi éta."
        hide zayn with dissolve
        hide lily with dissolve

    menu:
        "Apa yang kamu tanyakan pada Ibu Sari?"

        "Tanya apakah dia melihat wujudnya.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Poek, Bu... maksud abdi, Nak. Abdi ngan ningali kalangkang di tukang kaca."
            ibu_sari "Luhurna ngaliwat jandela. Abdi henteu wani ningali lami-lami."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Bayangan. Tidak ada ciri lain yang bisa dicatat."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Coba tanya hal lain, Zayn. Yang bisa diperiksa."
            hide zayn with dissolve
            hide lily with dissolve

        "Tanyakan detail ketukan: jam, tinggi, suara.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            $ putar_suara("audio/sfx/sfx_ketukan_kaca.ogg")
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Ketukannya berapa kali? Jam berapa? Suaranya seperti apa?"
            ibu_sari "Tilu kali. Biasana ngaliwat tengah wengi, sakitar jam dua."
            ibu_sari "Sorana kawas kayu heuras nu neunggar kaca. Sanes kuku. Sanes dahan."
            z "Tinggi ketukannya di jendela?"
            ibu_sari "Luhur pisan. Teu kajangkau ku barudak. Meureun hiji satengah, ampir dua meter."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Orang dewasa yang mengetuk, disengaja."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Jendela kamar tidur, jam dua, tiga kali, tinggi. Itu bisa dicatat."
            hide zayn with dissolve
            hide lily with dissolve
            $ temukan_bukti("c02_ketukan_kaca")

        "Tanya apakah dia percaya kuyang.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Baheula percanten. Ayeuna... ragu."
            ibu_sari "Jalma-jalma nyarios kuyang. Tapi abdi henteu pernah ningali anjeunna hiber atanapi milarian naon."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Jadi Ibu sendiri ragu."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Ragu karena ceritanya tidak cocok dengan yang dia dengar."
            hide zayn with dissolve
            hide lily with dissolve

        "Minta dia cerita dari awal malam itu.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Abdi mulih ti pasar, masak, tuluy kulem. Tuluy aya ketukan..."
            "Cerita Ibu Sari berputar panjang. Ia mengulang bagian yang sama berkali-kali, dan setiap kali suaranya makin kecil."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Tidak ada yang baru dari cerita itu. Kita kehabisan waktu."
            hide zayn with dissolve
            hide lily with dissolve

    $ c02_rumah_warga_selesai = True
    "Kami berpamitan. Ibu Sari menutup pintu lebih cepat dari yang perlu."
    return
