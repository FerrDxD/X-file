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
    basuki "Muhun. Sampéan ti IHM, leres? Mangga calik heula."
    basuki "Hapunten upami henteu rapi. Ti dua minggu iyeu warga terus sumping ka dieu."
    z "Kita mulai dari keluhannya. Apa yang terjadi?"
    basuki "Ingon-ingon leungit. Embé, hayam. Sanes hiji-dua. Wengi-wengi, panto kandang kabuka."
    basuki "Tuluy warga mimiti nguping ketukan. Dina jandela imah, tengah wengi."
    basuki "Nu kahiji Ibu Sari. Saur anjeunna tilu kali ketuk, tuluy meneng."
    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Ibu Sari tinggal di mana?"
    basuki "Imahna caket kandang. Anjeunna nu paling heuras nyarios éta kuyang."
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Dan warga lainnya?"
    basuki "Aya nu milu percanten. Aya nu meneng. Kang Rudi, sesepuh kampung, henteu acan hoyong nyarios seueur."
    z "Kami perlu bicara dengan Ibu Sari dan Kang Rudi."
    basuki "Mangga. Abdi ngan ukur nyuhunkeun sampéan ulah nambihan kasieun warga."
    z "Kami tidak datang untuk menguatkan cerita. Kami mencatat apa yang bisa diperiksa."
    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Pak Basuki, saat ada yang mengetuk jendela... apa ada ternak yang hilang malam itu juga?"
    basuki "Abdi henteu yakin. Meureun. Sadaya wengi karasa sarua ayeuna."
    l "Mungkin itu yang perlu kami cari tahu."
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Kami akan memeriksa kandang dulu. Setelah itu rumah saksi dan sesepuh."
    basuki "Sae. Upami aya nu diperyogikeun sampéan, kirim béja ngaliwatan papan di dieu."
    "Basuki menunjuk papan catatan di dinding. Papan itu sekaligus menjadi petunjuk lokasi bagi warga yang menunggu."

    hide pembicara with dissolve
    $ c02_balai_diperkenalkan = True
    return
