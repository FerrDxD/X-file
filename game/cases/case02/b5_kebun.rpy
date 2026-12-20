## Kasus 2 — Babak 4: Kebun / Kuburan (spec kasus 2 §2, §3, §6).
## Mekanik: hotspot loop lewat `call investigasi_lokasi`. Lokasi ini terbuka
## bila semua bukti Rumah Sesepuh terkumpul (syarat di data.rpy). Semua hotspot
## langsung terbuka; debrief dipicu saat Analisis di papan benar setelah semua
## area tuntas (lihat core/navigation.rpy dan c02_b6_analisis).
## Dua bukti: c02_tanah_terganggu dan c02_jasad_pisau_catatan. Satu flavor:
## pohon_tua (tali bekas di cabang).
##
## Canon: jasad diperlakukan tertahan dan hormat; kekerasan disiratkan lewat
## luka tikam dan catatan harian, tanpa gore. Latar sementara dari token
## (bukan aset final). Sprite NPC kasus 2 belum ada.

label c02_b5_kebun:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade
    ## Variasi audio lokasi: kebun gelap, angin dedaunan dan drone rendah.
    $ mulai_dengung("audio/ambient/amb_kebun_malam.ogg")

    if not c02_kebun_diperkenalkan:
        "Kebun di belakang rumah Kang Rudi gelap dan lembap. Di tengahnya berdiri pohon tua, cabangnya menjulur ke arah kandang."
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Kita periksa tanah dan pohon tua dulu. Pelan-pelan, jangan rusak jejaknya."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Tanah di sini... menangis. Sedang, dalam-dalam."
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Aku tidak bisa mencatat itu sebagai bukti, Lily."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Aku tahu. Catat saja apa yang kau temukan. Tapi jangan lihat ke kandang terus. Lihat ke arah tanah ini."
        hide zayn with dissolve
        hide lily with dissolve
        $ c02_kebun_diperkenalkan = True

    $ lokasi_survei = "c02_kebun"
    call investigasi_lokasi

    ## Area dianggap selesai bila semua bukti kebun terkumpul. Debrief tidak
    ## dipanggil di sini: pemain menyimpulkannya lewat buku Analisis di papan.
    if semua_bukti_lokasi("c02_kebun"):
        $ c02_kebun_selesai = True
        "Kami meninggalkan kebun dengan langkah lambat. Semua yang perlu diperiksa sudah tercatat; sekarang saatnya menyimpulkan di papan."
    return


label c02_kebun_tanah:
    "Tanah dekat pohon tua itu tidak rata. Warna dan teksturnya lebih segar daripada tanah di sekitarnya."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Tanah ini pernah digali, lalu ditimbun kembali. Belum lama."
    z "Posisinya tepat di jalur antara kandang dan halaman belakang."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Ada yang dikuburkan buru-buru di sini. Dia masih punya cerita."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Kita catat lokasinya dulu. Belum digali sebelum kita yakin."
    hide zayn with dissolve
    hide lily with dissolve
    $ temukan_bukti("c02_tanah_terganggu")
    return


label c02_kebun_pohon:
    "Di cabang pohon tua menggantung seutas tali tua. Ujungnya terikat kuat, bekas gesekan di kulit kayu masih terlihat."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Tali ini pernah dipakai mengikat sesuatu yang berat. Bukan untuk menjemur."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Bekasnya masih baru. Seseorang ingin memastikan tidak ada yang keluar dari tanah itu."
    hide zayn with dissolve
    hide lily with dissolve
    return


label c02_kebun_gali:
    $ putar_suara("audio/sfx/sfx_gali_tanah.ogg")
    "Zayn menggali perlahan. Sekitar satu hasta di bawah permukaan, sekop mengenai sesuatu yang bukan tanah."
    "Jasad seorang warga, terkubur dengan tergesa-gesa. Di dekat tangannya ada pisau dan buku catatan kecil yang dibungkus kantong plastik."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Jangan disentuh lebih jauh. Kita catat posisinya apa adanya."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Dia tidak sempat membawa apa-apa. Tapi catatan ini sepertinya sengaja ditinggalkan di sini."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Catatan harian. Ada nama, ada kebiasaan mencuri ternak. Pelakunya warga kampung sebelah."
    z "Korban mencatat pencurian itu, lalu ditepis pisau dan dikuburkan buru-buru. Ini bukan perbuatan kuyang."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Kuyang cuma cerita. Yang nyata lebih kejam."
    hide zayn with dissolve
    hide lily with dissolve
    $ temukan_bukti("c02_jasad_pisau_catatan")
    return
