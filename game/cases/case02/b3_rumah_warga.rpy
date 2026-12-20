## Kasus 2 - Babak 2: Rumah Warga Saksi (spec kasus 2 §2, §6).
## Mekanik: branch choice tiga babak (`menu:` bercaption), pola yang sama
## dengan lantai atas kasus 1. Tiap babak menawarkan empat opsi: satu metodis
## (rasionalitas naik, RASIO_KEPUTUSAN_BENAR) dan tiga terburu-buru
## (rasionalitas turun -RASIO_KEPUTUSAN_SALAH, ketakutan naik TAKUT_BRANCH;
## angka dari tuning.rpy). Posisi opsi metodis diacak (ke-3, ke-1, ke-4).
## Opsi metodis di babak kedua (detail ketukan) memberi bukti
## c02_ketukan_kaca.
##
## Setelah percakapan selesai, c02_rumah_warga_selesai = True membuka Rumah
## Sesepuh di papan lewat gerbang bukti. Latar sementara dari token (bukan
## aset final). Ibu Sari tanpa sprite (belum ada aset); barisnya tampil sebagai
## dialog karakter.
##
## Tanpa soft-lock: bila opsi metodis babak kedua belum dipilih dan bukti
## c02_ketukan_kaca belum didapat, pemain boleh kembali ke rumah Ibu Sari dan
## mengulang wawancara. Lokasi baru terkunci permanen bila bukti sudah didapat.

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
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Bu Sari? Kami dari IHM. Pak Basuki yang meminta kami datang."
        ibu_sari "Muhun... mangga lebet. Hapunten, rorompok abdi alit."
        show spr_lily_default as pembicara at spr_lily_kanan with dissolve
        l "Kami hanya ingin mendengar apa yang Ibu alami."
        ibu_sari "Wengi iyeu ketukna parantos tilu kali. Abdi mah henteu percanten kana kuyang, tapi henteu terang naon iyeu."
        "Ibu Sari menggenggam ujung selendangnya. Tangannya tidak berhenti bergerak."
        hide pembicara with dissolve
        $ c02_rumah_warga_diperkenalkan = True
    elif c02_rumah_warga_selesai:
        "Kami mengetuk lagi pintu Ibu Sari. Ia membukanya perlahan, terkejut melihat kami kembali."
        $ putar_suara("audio/sfx/sfx_pintu_ketuk.ogg")
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Maaf mengganggu lagi, Bu. Kami ingin menanyakan hal yang belum sempat kami catat."
        ibu_sari "Muhun... mangga. Abdi masih sesah kulem ti wengi éta."
        hide pembicara with dissolve

    "Ibu Sari mempersilakan kami duduk, lalu menunggu. Suara jam di dinding berdetak jarang-jarang."

    # Babak 1 - membuka wawancara. Metodis di posisi ke-3.
    menu:
        "Ibu Sari masih tegang. Bagaimana kamu memulai wawancara?"

        "Minta dia cerita dari awal malam itu.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Abdi mulih ti pasar, masak, tuluy kulem. Tuluy aya ketukan..."
            "Cerita Ibu Sari berputar ke sana ke mari. Ia mengulang bagian yang sama berkali-kali, dan suaranya makin lama makin kecil."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Ceritanya panjang, tapi tidak ada yang bisa kami pegang."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Dia tidak sedang menyembunyikan apa-apa. Dia hanya ketakutan."
            hide pembicara with dissolve

        "Tanya apakah dia percaya kuyang.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Baheula percanten. Ayeuna... ragu."
            ibu_sari "Jalma-jalma nyarios kuyang. Tapi abdi henteu pernah ningali anjeunna hiber atanapi milarian naon."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Jadi Ibu sendiri ragu."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Ragu karena ceritanya tidak cocok dengan yang dia dengar."
            hide pembicara with dissolve

        "Minta izin duduk dan mencatat, biarkan dia bicara pelan-pelan.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Bu, boleh kami duduk dulu? Kami hanya perlu mencatat apa yang Ibu dengar, bukan menilai kepercayaan Ibu."
            "Ibu Sari mengangguk pelan, dan bahunya turun sedikit."
            ibu_sari "Mangga. Abdi badé nyobian ngelingan deui."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Dari yang paling dekat dengan Ibu. Yang paling jelas diingat."
            hide pembicara with dissolve

        "Tanya apakah dia melihat wujudnya.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Poek, Nak. Abdi ngan ningali kalangkang di tukang kaca."
            ibu_sari "Luhurna ngaliwat jandela. Abdi henteu wani ningali lami-lami."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Bayangan. Tidak ada ciri lain yang bisa dicatat."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Coba tanya hal lain, Zayn. Yang bisa diperiksa."
            hide pembicara with dissolve

    "Di luar, angin menyentuh daun pisang. Ibu Sari melirik jendela kamarnya, lalu cepat-cepat menunduk."

    # Babak 2 - detail ketukan. Metodis di posisi ke-1; memberi bukti.
    menu:
        "Jendela kamar itu ada di sisi kanan ruang tamu. Apa yang kamu tanyakan?"

        "Tanyakan jam, tinggi, dan bunyi ketukannya.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            $ putar_suara("audio/sfx/sfx_ketukan_kaca.ogg")
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Ketukannya berapa kali? Jam berapa? Bunyinya seperti apa?"
            ibu_sari "Tilu kali. Biasana ngaliwat tengah wengi, sakitar jam dua."
            ibu_sari "Sorana kawas kayu heuras nu neunggar kaca. Sanes kuku. Sanes dahan."
            z "Tinggi ketukannya di jendela?"
            ibu_sari "Luhur pisan. Teu kajangkau ku barudak. Meureun hiji satengah, ampir dua meter."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Orang dewasa yang mengetuk. Sengaja, bukan tidak sengaja."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Jendela kamar tidur, jam dua, tiga kali, tinggi. Semua bisa diperiksa."
            hide pembicara with dissolve
            $ temukan_bukti("c02_ketukan_kaca")

        "Tanya apakah dia pernah melihat kuyang di kampung ini.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Abdi mah henteu pernah ningali. Anu nyarios kuyang mah urang-urang dieu."
            ibu_sari "Ari wengi éta, abdi ngan ukur nguping sora ketukan."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Cerita warga tidak sama dengan yang Ibu alami."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Dan itu justru membuatnya makin bingung."
            hide pembicara with dissolve

        "Minta dia menirukan suara kuyang dari cerita warga.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Abdi teu terang kumaha sorana... aranjeunna nyarios nguk-nguk dina hateup."
            "Ibu Sari mencoba menirukan suara yang pernah dia dengar dari orang lain. Suaranya serak, lalu berhenti. Yang dia tirukan bukan yang dia dengar sendiri."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Itu cerita orang, bukan kesaksian Ibu."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Dia jadi mengulang cerita orang, bukan ingatannya sendiri."
            hide pembicara with dissolve

        "Minta dia cerita soal tetangga yang juga menyebut kuyang.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Seueur anu nyarios. Ngan... abdi henteu terang saha anu leres-leres nguping ketukan."
            "Ibu Sari mulai menyebut nama-nama warga, lalu berhenti di tengah kalimat. Ia tidak yakin siapa yang benar-benar mendengar dan siapa yang hanya ikut bicara."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Gosip warga tidak menambah apa yang bisa kami periksa."
            hide pembicara with dissolve

    "Ibu Sari menarik napas. Ia masih belum berani menatap jendela terlalu lama."

    # Babak 3 - menutup wawancara. Metodis di posisi ke-4.
    menu:
        "Wawancara hampir selesai. Apa yang kamu lakukan?"

        "Minta dia menyimpulkan sendiri siapa pelakunya.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Abdi... abdi henteu terang. Meureun kuyang. Meureun jalma."
            "Ibu Sari tersentak. Pertanyaan itu membuatnya menarik selendang lebih erat ke bahunya."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Maaf. Seharusnya saya tidak meminta Ibu menebak."
            hide pembicara with dissolve

        "Tanya sudah berapa banyak warga yang dia ceritai soal kuyang.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            ibu_sari "Seueur... unggal aya nu sumping, abdi nyarioskeun. Ngan ayeuna abdi jadi sieun sorangan."
            "Makin sering dia mengulang ceritanya, makin yakin dia pada bayangannya sendiri. Suaranya mulai bergetar lagi."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Cerita yang terus diulang lama-lama terasa nyata."
            hide pembicara with dissolve

        "Tutup wawancara sekarang supaya dia tidak makin takut.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Cukup, Bu. Maaf sudah mengganggu."
            "Kami berdiri sebelum Ibu Sari selesai mengangguk. Di ambang pintu, ada satu hal yang belum kami tanyakan, tapi kami tidak kembali."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Kita terburu-buru. Dia masih punya sesuatu untuk diceritakan."
            hide pembicara with dissolve

        "Minta dia menunjukkan jendela kamar yang diketuk, tanpa menyentuh apa pun.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Bu, boleh kami lihat jendela kamarnya sebentar? Kami tidak akan menyentuh apa pun."
            ibu_sari "Mangga, di kamar hareup. Jandelana memang henteu ditutup rapet."
            "Jendela itu rendah dari pandangan, tetapi daun jendelanya jauh di atas kepala. Tidak ada bekas cakaran, hanya bingkai kayu yang sudah lama dimakan cuaca."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Tingginya cocok dengan yang dia dengar. Orang dewasa, berdiri di luar."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Dicatat. Tidak ada yang perlu kami pindahkan."
            hide pembicara with dissolve

    $ c02_rumah_warga_selesai = True
    if punya_bukti("c02_ketukan_kaca"):
        "Kami berpamitan. Ibu Sari menutup pintu pelan-pelan, tidak seperti orang yang mengusir tamu."
    else:
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Masih ada yang belum kami tanyakan. Kita perlu kembali ke sini."
        show spr_lily_default as pembicara at spr_lily_kanan with dissolve
        l "Dia masih menunggu. Pintunya belum dikunci."
        hide pembicara with dissolve
        "Kami berpamitan dengan alasan akan kembali nanti. Ibu Sari menutup pintu cepat-cepat."
    return
