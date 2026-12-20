## Kasus 2 — Babak 3: Rumah Sesepuh (spec kasus 2 §2, §6, §9).
## Mekanik: branch choice (`menu:` bercaption). Satu opsi metodis (perbedaan
## kuyang asli vs kejadian ini) memberi bukti c02_cerita_sesepuh dan
## rasionalitas naik; tiga opsi terburu-buru menurunkan rasionalitas dan
## menaikkan ketakutan (angka dari tuning.rpy).
##
## Tanpa soft-lock: bila bukti c02_cerita_sesepuh belum didapat, pemain boleh
## kembali ke teras Kang Rudi dan bertanya ulang; opsi metodis selalu tersedia
## di menu. Bukti ini yang membuka Kebun di papan. Latar sementara dari token
## (bukan aset final). Kang Rudi tanpa sprite (belum ada aset).

label c02_b4_rumah_sesepuh:
    if punya_bukti("c02_cerita_sesepuh"):
        "Rumah Kang Rudi sudah kami tinggalkan. Ia kembali duduk di teras, menatap arah kebun."
        return

    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__900) with fade
    $ lokasi_survei = "c02_rumah_sesepuh"

    if not c02_rumah_sesepuh_diperkenalkan:
        "Rumah Kang Rudi paling ujung, dikelilingi pohon pisang. Halaman belakangnya menuju langsung ke kebun."
        $ putar_suara("audio/sfx/sfx_pintu_ketuk.ogg")
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Kang Rudi? Kami dari IHM."
        kang_rudi "Ahirna aya anu naros langsung. Sanes ngan ukur milu percanten."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Warga bilang ini kuyang. Bapak sendiri bagaimana?"
        kang_rudi "Kuyang mah kasohor nguk-nguk dina hateup, ngayangan. Iyeu mah sanes. Iyeu jalma."
        "Kang Rudi menyebut itu tanpa ragu, lalu menunggu kami bertanya lagi."
        hide zayn with dissolve
        hide lily with dissolve
        $ c02_rumah_sesepuh_diperkenalkan = True
    elif c02_rumah_sesepuh_selesai:
        "Kami kembali ke teras Kang Rudi. Ia mengangkat wajah dari gelas kopinya."
        $ putar_suara("audio/sfx/sfx_pintu_ketuk.ogg")
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Maaf, Kang. Kami mau bertanya lagi soal yang tadi."
        kang_rudi "Mangga. Nu penting ulah ngan ukur nguping carita jalma."
        hide zayn with dissolve
        hide lily with dissolve

    menu:
        "Apa yang kamu tanyakan pada Kang Rudi?"

        "Tanya apakah dia pernah melihat pelaku.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Ngan siluet. Tapi suku... suku jalma."
            kang_rudi "Sanes hantu. Jalma anu pura-pura jadi hantu."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Itu hanya dugaan, belum cukup untuk dicatat sebagai bukti."
            hide zayn with dissolve
            hide lily with dissolve

        "Tanyakan perbedaan kuyang asli vs ini.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Kang, apa bedanya kuyang sungguhan dengan yang terjadi di sini?"
            kang_rudi "Kuyang hiber. Mawa sirah dina leungeun. Milarian janin."
            kang_rudi "Sorana nguk-nguk dina hateup. Henteu ngetuk jandela."
            kang_rudi "Sareng kuyang henteu nyésakeun tapak sendal dina taneuh. Nu di kandang éta suku jalma."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Jadi ketukan itu bukan ciri kuyang."
            kang_rudi "Iyeu jalma. Manusa. Bisa jadi ti peuntas jalan, ti kampung sabeulah."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Kuyang tidak mengetuk kaca, tidak memakai jejak kaki manusia. Dicatat."
            hide zayn with dissolve
            hide lily with dissolve
            $ temukan_bukti("c02_cerita_sesepuh")

        "Tanya soal legenda kuyang di sini.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Legenda mah masih aya. Turun-tumurun."
            kang_rudi "Tapi salila abdi hirup, henteu acan pernah nyata di kampung iyeu."
            "Kang Rudi bercerita panjang soal legenda lama. Tidak ada yang menyentuh kejadian dua minggu ini."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Itu cerita lama. Bukan petunjuk."
            hide zayn with dissolve
            hide lily with dissolve

        "Minta nasihat: apa yang harus kami lakukan.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            $ tambah_ketakutan(TAKUT_BRANCH)
            kang_rudi "Milarian bukti. Carita mah kedah ditilik heula."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Itu memang rencana kami."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Tapi kami belum bertanya hal yang lebih penting."
            hide zayn with dissolve
            hide lily with dissolve

    $ c02_rumah_sesepuh_selesai = True
    "Kang Rudi mengantar kami sampai pagar, lalu menunjuk arah kebun di belakang rumahnya tanpa berkata apa-apa."
    return
