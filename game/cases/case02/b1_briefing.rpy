## Kasus 2 — Briefing di Balai Desa (spec kasus 2 §2, §9, §11).
## Basuki (Ketua RT) menjelaskan keluhan warga; Zayn bertanya prosedural; Lily
## menangkap hal yang tidak cocok dengan cerita kuyang.
##
## Label ini juga menjadi pintu masuk balai desa di papan: bila kebun sudah
## selesai, klik Balai Desa langsung menjalankan debrief (c02_b6_analisis).
## Kunjungan ulang sebelum itu hanya memberi suasana.
##
## Latar sementara dari token (bukan aset final). Sprite NPC kasus 2 belum
## tersedia; baris Basuki tampil sebagai dialog tanpa sprite.

label c02_b1_briefing:
    if c02_kasus_selesai:
        return

    ## Debrief: kebun selesai (semua bukti kebun terkumpul) -> kronologi +
    ## analisis + penyelesaian di balai.
    if c02_kebun_selesai:
        call c02_b6_analisis
        return

    if c02_balai_diperkenalkan:
        "Balai desa sudah lengang. Papan nama di dinding berdebu, dan Basuki tidak terlihat di mejanya."
        "Kami kembali ke papan catatan untuk memilih lokasi berikutnya."
        return

    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade

    "Balai desa itu kecil: satu ruang depan, beberapa kursi plastik, dan meja kayu dengan tumpukan surat pengaduan."
    "Bau tanah basah dari sawah terbawa angin pagi."

    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Pak Basuki?"
    basuki "Iya. Kalian dari IHM, ya? Duduk dulu."
    basuki "Maaf kalau berantakan. Sejak dua minggu ini warga terus datang ke sini."
    z "Kita mulai dari keluhannya. Apa yang terjadi?"
    basuki "Ternak hilang. Kambing, ayam. Bukan satu-dua. Malam-malam, pintu kandang terbuka."
    basuki "Lalu warga mulai dengar ketukan. Di jendela rumah, tengah malam."
    basuki "Yang pertama Ibu Sari. Katanya tiga kali ketuk, lalu diam."
    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Ibu Sari tinggal di mana?"
    basuki "Rumahnya di dekat kandang. Dia yang paling keras bilang itu kuyang."
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Dan warga lainnya?"
    basuki "Ada yang ikut percaya. Ada yang diam. Kang Rudi, sesepuh kampung, belum mau bicara banyak."
    z "Kami perlu bicara dengan Ibu Sari dan Kang Rudi."
    basuki "Silakan. Saya hanya minta kalian tidak membuat warga makin takut."
    z "Kami tidak datang untuk menguatkan cerita. Kami mencatat apa yang bisa diperiksa."
    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Pak Basuki, saat ada yang mengetuk jendela... apa ada ternak yang hilang malam itu juga?"
    basuki "Saya tidak yakin. Mungkin. Semua malam terasa sama sekarang."
    l "Mungkin itu yang perlu kami cari tahu."
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Kami akan memeriksa kandang dulu. Setelah itu rumah saksi dan sesepuh."
    basuki "Baik. Kalau ada yang kalian butuhkan, kirim kabar lewat papan di sini."
    "Basuki menunjuk papan catatan di dinding. Papan itu sekaligus menjadi petunjuk lokasi bagi warga yang menunggu."

    hide pembicara with dissolve
    $ c02_balai_diperkenalkan = True
    return
