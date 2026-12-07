## M9.4 (irisan lobi) — babak 2: lobi hotel.
## Dialog mendahului data: ID bukti dan label aksi ditetapkan di sini, lalu
## data.rpy mendaftarkannya. Kru sisa tidak memakai label nama; dialog mereka
## disampaikan lewat narasi (keputusan pemilik proyek).
##
## Canon: pelaku, identitas korban, dan cara jasad berada di ruang listrik tidak
## dijawab di sini. Suhendra menunggu di ruang depan; lobi hanya latar survei.
##
## Sprite (keputusan pemilik proyek 2026-12-06, D-55/D-56): saat tidak ada NPC
## di hadapan, Zayn dan Lily keduanya tampil (Zayn kanan 0.80, Lily kiri 0.20),
## sprite non-pembicara dipudarkan; saat ada NPC yang belum punya sprite, hanya
## pembicara IHM yang tampil di kanan, bergantian.

label c01_b2_lobi:
    # Kunjungan ulang lewat papan navigasi: jangan ulangi dialog pembuka.
    if c01_lobi_diperkenalkan:
        jump .survei

    # Latar sementara dari token, bukan aset final (M10).
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__800) with fade

    "Lobi itu menyimpan sisa masa jayanya: lampu gantung yang redup, meja resepsionis berdebu, dan deretan kursi yang ditutup kain."
    "Suhendra menunggu di ruang depan. Yang tersisa di sini hanya bunyi langkah Zayn dan Lily."

    # Tanpa NPC: Zayn di kanan (0.80), Lily di kiri (0.20); non-pembicara pudar.
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Kita mulai dari meja resepsionis. Buku keluhan biasanya disimpan di laci."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Aku ikut."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Kalau kamu merasa sesuatu, bilang."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Itu bukan pertanyaan."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Bukan. Itu prosedur."
    "Lily menatapnya sebentar, lalu mengangguk."

    hide zayn with dissolve
    hide lily with dissolve
    $ c01_lobi_diperkenalkan = True

label .survei:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__800) with fade
    $ lokasi_survei = "c01_lobi"
    call investigasi_lokasi
    return


label c01_lobi_buku_keluhan:
    "Di dalam laci meja resepsionis ada buku bersampul kulit yang tepinya sudah mengeras."
    # Tanpa NPC: Zayn di kanan (0.80), Lily di kiri (0.20); non-pembicara pudar.
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Buku keluhan. Masih ada beberapa halaman terisi."
    "Zayn membuka halaman pertama. Tulisan tangan berganti-ganti, tetapi keluhannya mirip."
    z "\"Lampu di lorong berkedip lagi.\""
    z "\"Hawa dingin di lantai dua, padahal AC mati.\""
    z "Semuanya dimulai sekitar 2008. Sebelum itu, keluhannya biasa: air panas, kebersihan, suara dari kamar sebelah."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Setelah 2008, keluhannya berubah."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Iya. Dan ada catatan di margin."
    z "\"Hotel terkutuk.\""
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Siapa yang menulis itu?"
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Tidak ada nama. Tulisan tangannya sama, berulang di beberapa halaman."
    "Zayn memotret halaman yang paling banyak ditandai."
    hide zayn with dissolve
    hide lily with dissolve
    $ temukan_bukti("c01_keluhan_tamu")
    return


label c01_lobi_penjaga:
    "Seorang penjaga berusia sekitar enam puluhan muncul dari balik pintu samping. Seragamnya sudah tidak resmi lagi: kemeja lusuh dengan logo hotel yang hampir hilang."
    "Zayn memperkenalkan diri. Penjaga itu mengangguk pelan, seperti sudah lama menunggu ada yang bertanya."

    # Ada NPC (penjaga) tetapi belum punya sprite: hanya pembicara IHM yang
    # tampil di kanan, bergantian (D-55/D-56). Garis penjaga (narasi) tidak
    # mengubah sprite.
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Anda masih menjaga gedung ini?"
    "Penjaga itu mengangkat bahu. \"Saya tinggal di belakang. Kalau tidak ada yang menjaga, gedung ini sudah lama kosong.\""
    z "Sejak kapan gangguannya memburuk?"
    "\"Sejak 2008. Dulu lampu berkedip sesekali. Sekarang genset bisa mati tiga kali semalam.\""
    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Apa yang berubah tahun itu?"
    "Penjaga itu terdiam. \"Ada orang hilang. Di sekitar hotel. Kasusnya tidak pernah jelas.\""
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Siapa yang hilang?"
    "\"Saya tidak tahu namanya. Yang saya ingat, setelah itu tamu mulai berkurang.\""
    "Zayn mencatat. Lily tidak bertanya lagi, tetapi tangannya menggenggam lengan jaket Zayn."
    hide pembicara with dissolve
    $ temukan_bukti("c01_kehilangan_2008")
    return


label c01_lobi_housekeeping:
    "Di ujung lorong, seorang perempuan paruh baya sedang melipat kain penutup kursi. Gerakannya lambat, tetapi rapi."
    # Ada NPC (housekeeping) tanpa sprite: hanya pembicara IHM yang tampil di
    # kanan, bergantian (D-55/D-56). Garis NPC (narasi) tidak mengubah sprite.
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Anda masih merawat tempat ini?"
    "\"Saya datang dua kali seminggu. Menyapu, membuka jendela. Setidaknya gedung ini tidak berdebu seluruhnya.\""
    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Sejak kapan Anda masih ke sini?"
    "\"Sejak sebelum hotel ditutup. Saya dulu di housekeeping.\""
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Apa yang berubah setelah 2008?"
    "Perempuan itu berhenti melipat. \"Listrik. Lift. Suara di pipa. Dulu kami mengira pipa tua. Sekarang saya tidak yakin.\""
    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Ada yang lain?"
    "\"Ada orang hilang. Saya tidak tahu siapa. Yang saya ingat, polisi datang, lalu tidak ada kabar lagi.\""
    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Anda ingat kapan tepatnya?"
    "\"Sekitar waktu itu. Setelah kejadian, tamu-tamu mulai membatalkan pesanan.\""
    "Zayn mencatat. Lily menatap lantai, lalu mengalihkan pandangan ke lorong yang gelap."
    hide pembicara with dissolve
    $ temukan_bukti("c01_kehilangan_2008")
    return
