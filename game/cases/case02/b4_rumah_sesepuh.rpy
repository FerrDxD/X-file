## Kasus 2 - Babak 3: Rumah Sesepuh (spec kasus 2 §2, §6, §9).
## Mekanik: branch choice tiga babak (`menu:` bercaption), pola yang sama
## dengan lantai atas kasus 1. Tiap babak menawarkan empat opsi: satu metodis
## (rasionalitas naik, RASIO_KEPUTUSAN_BENAR) dan tiga terburu-buru
## (rasionalitas turun -RASIO_KEPUTUSAN_SALAH, ketakutan naik TAKUT_BRANCH;
## angka dari tuning.rpy). Posisi opsi metodis diacak (ke-2, ke-4, ke-1).
## Opsi metodis di babak kedua (perbedaan kuyang asli dan kejadian ini)
## memberi bukti c02_cerita_sesepuh.
##
## Tanpa soft-lock: bila bukti c02_cerita_sesepuh belum didapat, pemain boleh
## kembali ke teras Kang Rudi dan mengulang wawancara. Bukti ini yang membuka
## Kebun di papan. Latar sementara dari token (bukan aset final). Kang Rudi
## tanpa sprite (belum ada aset).

label c02_b4_rumah_sesepuh:
    if punya_bukti("c02_cerita_sesepuh"):
        "Rumah Kang Rudi sudah kami tinggalkan. Ia kembali duduk di teras, menatap arah kebun."
        return

    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__900) with fade
    $ lokasi_survei = "c02_rumah_sesepuh"

    if not c02_rumah_sesepuh_diperkenalkan:
        "Rumah Kang Rudi paling ujung, dikelilingi pohon pisang. Halaman belakangnya menuju langsung ke kebun."
        $ putar_suara("audio/sfx/sfx_pintu_ketuk.ogg")
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Kang Rudi? Kami dari IHM."
        kang_rudi "Ahirna aya anu naros langsung. Sanes ngan ukur milu percanten."
        show spr_lily_default as pembicara at spr_lily_kanan with dissolve
        l "Warga bilang ini kuyang. Kang sendiri bagaimana?"
        kang_rudi "Kuyang mah kasohor nguk-nguk dina hateup, ngayangan. Iyeu mah sanes. Iyeu jalma."
        "Kang Rudi menyebut itu tanpa ragu, lalu menunggu kami bertanya lagi. Kopi di gelasnya sudah lama dingin."
        hide pembicara with dissolve
        $ c02_rumah_sesepuh_diperkenalkan = True
    elif c02_rumah_sesepuh_selesai:
        "Kami kembali ke teras Kang Rudi. Ia mengangkat wajah dari gelas kopinya."
        $ putar_suara("audio/sfx/sfx_pintu_ketuk.ogg")
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Maaf, Kang. Kami mau bertanya lagi soal yang tadi."
        kang_rudi "Mangga. Nu penting ulah ngan ukur nguping carita jalma."
        hide pembicara with dissolve

    "Kang Rudi menyeruput kopinya, lalu meletakkan gelas di lantai teras. Mata tuanya tetap ke arah jalan kampung."

    # Babak 1 - membuka percakapan. Metodis di posisi ke-2.
    menu:
        "Kang Rudi menunggu. Pertanyaan apa yang kamu ajukan lebih dulu?"

        "Minta dia cerita panjang soal legenda kuyang di kampung.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Legenda mah masih aya. Turun-tumurun. Ti baheula..."
            "Kang Rudi bercerita panjang soal kuyang yang katanya pernah terlihat puluhan tahun lalu. Tidak ada satu pun yang menyentuh kejadian dua minggu ini."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Itu cerita lama. Bukan petunjuk."
            hide pembicara with dissolve

        "Tanya apa yang membuat dia yakin ini perbuatan manusia.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Kang, kenapa yakin ini bukan kuyang?"
            kang_rudi "Kuyang henteu ngetuk jandela. Kuyang nguk-nguk dina hateup, ngayangan ka imah nu aya orokna."
            kang_rudi "Anu di dieu mah jalma. Leumpangna jalma. Sok sanajan poek, abdi terang."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Dia tahu bedanya dari apa yang pernah dia lihat sendiri."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Itu sudah lebih jelas. Sekarang kami perlu tahu bedanya satu per satu."
            hide pembicara with dissolve

        "Tanya apakah warga sudah ada yang menyalahkan kuyang.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Seueur. Barudak, bapa-bapa, sadayana nyarios kuyang."
            kang_rudi "Abdi mah embung milu. Tapi lamun sadayana percanten, nu sieun teh katambah-tambah."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Kami tidak sedang mengumpulkan pendapat warga."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Kita malah membahas warga lain, bukan yang dia lihat."
            hide pembicara with dissolve

        "Tanya siapa warga yang dia curigai.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Abdi henteu tuduh saha-saha. Nu terang mah ngan nu ningali."
            kang_rudi "Lamun abdi sebut ngaran, warga tangtu langsung percaya. Abdi embung kitu."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Kami belum punya dasar untuk mencurigai nama."
            hide pembicara with dissolve

    "Jalan kampung mulai lengang. Kang Rudi menggeser kursinya, lalu menunduk sebentar."

    # Babak 2 - ciri kuyang vs kejadian ini. Metodis di posisi ke-4; memberi bukti.
    menu:
        "Bagaimana kamu menggali ciri yang dia sebut tadi?"

        "Tanya apakah dia pernah melihat pelaku.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Ngan siluet. Tapi suku... suku jalma."
            kang_rudi "Sanes hantu. Jalma anu pura-pura jadi hantu."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Itu hanya dugaan, belum cukup untuk dicatat sebagai bukti."
            hide pembicara with dissolve

        "Minta dia menyebut nama warga kampung sebelah.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Nya... tiasa waé ti peuntas jalan. Tapi abdi henteu ningali beungeutna."
            kang_rudi "Abdi henteu hoyong nuduh tanpa bukti."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Maaf, Kang. Kami tidak seharusnya meminta Kang menyebut nama."
            hide pembicara with dissolve

        "Tanya apakah dia sendiri pernah melihat kuyang terbang.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Henteu. Salila abdi hirup, henteu acan pernah nyata di kampung iyeu."
            kang_rudi "Nu katingali mah jalma. Suku jalma. Leumpangna jalma."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Cerita lama tidak menjelaskan jejak yang kami lihat di kandang."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Kita belum menanyakan bedanya."
            hide pembicara with dissolve

        "Tanyakan perbedaan kuyang asli dan kejadian ini.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Kang, apa bedanya kuyang sungguhan dengan yang terjadi di sini?"
            kang_rudi "Kuyang hiber. Mawa sirah dina leungeun. Milarian janin."
            kang_rudi "Sorana nguk-nguk dina hateup. Henteu ngetuk jandela."
            kang_rudi "Sareng kuyang henteu nyésakeun tapak sendal dina taneuh. Nu di kandang éta suku jalma."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Jadi ketukan di jendela dan jejak kaki itu bukan ciri kuyang."
            kang_rudi "Iyeu jalma. Manusa. Bisa jadi ti peuntas jalan, ti kampung sabeulah."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Kuyang tidak mengetuk kaca dan tidak meninggalkan jejak kaki manusia. Itu cukup untuk dicatat."
            hide pembicara with dissolve
            $ temukan_bukti("c02_cerita_sesepuh")

    "Kang Rudi mengangguk pelan, seperti baru menyadari sudah bicara cukup panjang."

    # Babak 3 - tindak lanjut. Metodis di posisi ke-1.
    menu:
        "Kang Rudi sudah cukup banyak bicara. Apa yang kamu lakukan sekarang?"

        "Tanya apakah ada jalan lain ke kandang selain lewat jalan utama.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Kang, apa ada jalan lain ke kandang selain lewat jalan utama?"
            kang_rudi "Aya. Ti tukang imah ieu, ngaliwatan kebun. Jalanna dipegatkeun ku tatangkalan, henteu katingali ti jalan."
            "Kang Rudi berdiri perlahan, lalu menunjuk ke belakang rumah. Di ujung jarinya: deretan pohon pisang, lalu pohon tua yang menjulur ke arah kandang."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Dari situ orang bisa lewat tanpa terlihat dari jalan utama."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Arahnya cocok dengan jejak di kandang. Dicatat."
            hide pembicara with dissolve

        "Desak dia ikut mengantar kami ke kebun sekarang.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Abdi... abdi mah geus sepuh. Henteu wani ka dinya wengi-wengi."
            "Kang Rudi mengangkat tangannya, menolak pelan. Wajahnya berubah tegang, seperti orang yang dipaksa membuka luka lama."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Maaf, Kang. Kami terlalu memaksa."
            hide pembicara with dissolve

        "Minta dia berjanji tidak menceritakan wawancara ini ke warga.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Naha kitu? Warga mah kudu terang..."
            kang_rudi "Lamun dititah cicing, sieunna malah jadi gede. Abdi henteu tiasa ngajangjikeun."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Saya tidak seharusnya meminta itu."
            hide pembicara with dissolve

        "Minta nasihat: apa yang harus kami lakukan.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Milarian bukti. Carita mah kedah ditilik heula."
            show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
            z "Itu memang rencana kami."
            show spr_lily_default as pembicara at spr_lily_kanan with dissolve
            l "Tapi kami belum bertanya hal yang lebih penting."
            hide pembicara with dissolve

    $ c02_rumah_sesepuh_selesai = True
    if punya_bukti("c02_cerita_sesepuh"):
        "Kang Rudi mengantar kami sampai pagar, lalu menunjuk arah kebun di belakang rumahnya tanpa berkata apa-apa."
    else:
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Masih ada yang belum terang. Kita perlu kembali ke sini."
        show spr_lily_default as pembicara at spr_lily_kanan with dissolve
        l "Dia mau bicara. Kita hanya belum bertanya dengan benar."
        hide pembicara with dissolve
        "Kami berpamitan. Kang Rudi tetap duduk di teras, menunggu kami kembali."
    return
