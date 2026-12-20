## Kasus 2 — Briefing di Balai Desa (spec kasus 2 §2, §9, §11).
## Basuki (Ketua RT) menjelaskan keluhan warga; Zayn bertanya prosedural; Lily
## menangkap hal yang tidak cocok dengan cerita kuyang.
##
## Balai desa hanya latar cerita (briefing di awal, debrief di c02_b6_analisis
## setelah kebun tuntas), bukan area di papan investigasi.
##
## Latar sementara dari token (bukan aset final). Sprite NPC kasus 2 belum
## tersedia; baris Basuki tampil sebagai dialog tanpa sprite.

label c02_b1_briefing:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade

    "Balai desa itu kecil: satu ruang depan, beberapa kursi plastik, dan meja kayu dengan tumpukan surat pengaduan."
    "Bau tanah basah dari sawah terbawa angin pagi."

    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Pak Basuki?"
    basuki "Muhun. Sampéan ti IHM, leres? Mangga calik heula."
    basuki "Hapunten upami henteu rapi. Ti dua minggu iyeu warga terus sumping ka dieu."
    z "Kita mulai dari keluhannya. Apa yang terjadi?"
    basuki "Ingon-ingon leungit. Embé, hayam. Sanes hiji-dua. Wengi-wengi, panto kandang kabuka."
    basuki "Tuluy warga mimiti nguping ketukan. Dina jandela imah, tengah wengi."
    basuki "Nu kahiji Ibu Sari. Saur anjeunna tilu kali ketuk, tuluy meneng."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Ibu Sari tinggal di mana?"
    basuki "Imahna caket kandang. Anjeunna nu paling heuras nyarios éta kuyang."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Dan warga lainnya?"
    basuki "Aya nu milu percanten. Aya nu meneng. Kang Rudi, sesepuh kampung, henteu acan hoyong nyarios seueur."
    z "Kami perlu bicara dengan Ibu Sari dan Kang Rudi."
    basuki "Mangga. Abdi ngan ukur nyuhunkeun sampéan ulah nambihan kasieun warga."
    z "Kami tidak datang untuk menguatkan cerita. Kami mencatat apa yang bisa diperiksa."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Pak Basuki, saat ada yang mengetuk jendela... apa ada ternak yang hilang malam itu juga?"
    basuki "Abdi henteu yakin. Meureun. Sadaya wengi karasa sarua ayeuna."
    l "Mungkin itu yang perlu kami cari tahu."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Kami akan memeriksa kandang dulu. Setelah itu rumah saksi dan sesepuh."
    basuki "Sae. Upami aya nu diperyogikeun sampéan, kirim béja ngaliwatan papan di dieu."
    "Basuki menunjuk papan catatan di dinding. Papan itu sekaligus menjadi petunjuk lokasi bagi warga yang menunggu."

    hide zayn with dissolve
    hide lily with dissolve
    $ c02_balai_diperkenalkan = True
    return
