## M9.4 (irisan lantai atas) — babak 2: lantai atas hotel.
## Mekanik BEDA dari lobi: lobi memakai hotspot (`investigasi_lokasi`), lantai
## atas memakai branch choice (`menu:` bercaption) — keputusan pemilik proyek.
## Tiap titik keputusan menawarkan EMPAT opsi: satu metodis, tiga terburu-buru,
## TANPA label — pemain harus menalar sendiri mana yang mengikuti cara Zayn.
## Keputusan metodis memulihkan rasionalitas; terburu-buru menurunkannya.
## Posisi metodis diacak (ke-3, ke-1, ke-4).
##
## Sprite (D-55/D-56, keputusan pemilik proyek): hanya satu sprite per karakter
## (`spr_zayn_default` / `spr_lily_default`). Saat tidak ada NPC, keduanya
## tampil — Zayn kanan (spr_zayn_kanan), Lily kiri (spr_lily_kiri) — dan sprite
## BUKAN pembicara dipudarkan (varian *_pudar, alpha 0.6). Konvensi diterapkan di
## SETIAP baris dialog, termasuk di dalam semua cabang `menu:`, bukan hanya satu
## lintasan linear + pergantian pembicara memakai `with dissolve`; jendela dialog
## dijaga tetap terbuka (menu bercaption + window anti-jeda).
##
## Cerita: "Kamar 207" — kamar tamu terakhir yang dibiarkan apa adanya sejak
## hotel ditutup (2013): koper tak dibawa, sepatu anak, gambar di dinding,
## cermin diselubungi kain. Lewat pilihan, Zayn dan Lily menyentuh biaya
## manusia dari penutupan hotel — tanpa menjawab pelaku/korban/jasad.
##
## Rantai petunjuk (PRD 7.5, ditetapkan): lantai atas TIDAK menghasilkan bukti
## baru — dua bukti babak 2 sudah lengkap di lobi. Temuan berikutnya di babak 3.
##
## Canon: pelaku, identitas korban, dan cara jasad di ruang listrik sengaja
## tidak dijawab di sini. Pintu kamar tetap tidak dibuka paksa. Zayn
## profesional, Lily peka; kepercayaan lokal (cermin diselubungi) dipakai
## dengan hormat.

label c01_b2_lantai_atas:
    if c01_lantai_atas_diperkenalkan:
        jump .selesai

    scene bg_c01_lantai_atas with fade

    "Tangga berakhir di lorong lantai atas. Koridor ini lebih sunyi daripada lobi — lampunya mati separuh, dan sebagian pintu kamar disegel pita polisi yang sudah mengeras."
    "Di ujung lorong, satu pintu berdiri sedikit terbuka."

    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Nomornya 207. Menurut catatan hotel, ini kamar yang tidak pernah dibersihkan setelah gedung ditutup."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Kenapa dibiarkan terbuka?"
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Itu yang mau kita cari tahu. Pelan-pelan."

    # Keputusan 1 — mendekati kamar 207. Satu metodis, tiga terburu-buru.
    # Satu menu bercaption menahan dialog window (anti-jeda). Posisi metodis: ke-3.
    menu:
        "Pintu 207 terbuka sedikit. Apa yang kamu lakukan?"

        "Dorong pintunya dan langsung masuk.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Pintu itu bergerak tanpa suara. Debu terangkat, dan untuk sesaat aku berdiri di ambang tanpa tahu apa yang harus kulihat dulu."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Zayn... kamu masuk duluan tanpa melihat apa pun."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Sudah masuk. Sekarang lihat."
        "Ketuk dan panggil, siapa tahu masih ada penghuni.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku mengetuk tiga kali. \"Permisi, IHM.\" Tidak ada jawaban — hanya dengung lampu di ujung lorong yang tiba-tiba berhenti."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Kenapa kamu mengetuk? Kalau ada yang menjawab, kamu mau bilang apa?"
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "...Aku tidak tahu. Mungkin aku hanya butuh alasan untuk tidak masuk duluan."
        "Periksa nomor kamar dan papan catatan koridor dulu.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            "Papan catatan koridor masih tergantung. Di baris terakhir, tulisan tangan: '207 — ditinggalkan tanpa check-out. Jangan dibersihkan sampai ada instruksi.'"
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Kamar ini sengaja tidak disentuh. Bukan karena lupa — diperintahkan."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Jadi ada yang pergi tanpa pamit, dan manajemen memilih membiarkan kamarnya begitu?"
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Atau ada yang tidak sanggup mengakuinya sudah pergi."
        "Suruh Lily masuk lebih dulu — dia yang peka.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Lily menatapku lama sebelum melangkah. Di ambang pintu, langkahnya melambat, lalu berhenti."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Aku tidak bisa. Bukan karena takut — tapi karena kamu menyuruhku masuk duluan, bukan karena kamu percaya aku."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Maaf. Itu tidak adil."

    scene bg_c01_kamar_207 with dissolve
    "Kamar 207 berhenti tepat saat pintunya ditutup. Tempat tidur belum dirapikan, seprai mengeras oleh waktu. Sebuah koper terbuka di lantai, isinya masih tersusun. Di kursi, sepotong kardigan wanita tergantung seperti baru dilepas."
    "Di dinding, sebuah gambar anak-anak dipaku hati-hati. Di sudut, cermin besar diselubungi kain putih."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Mereka pergi buru-buru. Lihat — cuma satu sepatu anak di bawah kasur."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Kalau buru-buru, kenapa kopernya tidak dibawa?"
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "..."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Cerminnya ditutup. Itu kebiasaan orang tua kalau ada yang meninggal di rumah."

    # Keputusan 2 — barang-barang yang tertinggal. Satu metodis, tiga terburu-buru.
    # Satu menu bercaption. Posisi metodis: ke-1.
    menu:
        "Di kamar ada gambar anak, cermin tertutup, koper, dan barang tertinggal. Apa yang kamu periksa?"

        "Periksa gambar anak itu tanpa menyentuhnya.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            "Gambar itu sederhana: rumah besar berjendela, dan di bawahnya — di ruang yang digambar seperti ruang bawah tanah — sesosok perempuan berdiri sendirian, dengan wajah tanpa mata."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Anak ini menggambar sesuatu yang ia lihat, bukan yang ia bayangkan."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Kenapa wajahnya tidak punya mata?"
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Mungkin karena dia tidak pernah melihat wajahnya. Hanya tahu ada seseorang di bawah sana."
        "Singkap kain di cermin untuk melihat pantulannya.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Kain itu jatuh. Debu berhamburan, dan di cermin kulihat kamar ini — dan diriku — seperti seharusnya. Hanya itu."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Kenapa kamu membukanya? Cermin ditutup bukan tanpa alasan."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Tidak ada apa-apa. Cuma cermin."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Itu yang membuatku takut."
        "Ambil gambar itu sebagai temuan.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku melepas gambar dari dinding. Paku kecilnya tertinggal, meninggalkan lubang di kertas dinding."
            "Lily tidak berkata apa-apa. Tatapannya cukup untuk membuatku berhenti — dan kuselipkan gambar itu kembali, meski tidak lagi rata."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Maaf. Ini bukan milik kita."
        "Bongkar koper dan lemari untuk mencari identitas mereka.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku menggeledah koper: pakaian, beberapa mainan, sebuah buku tabungan dengan nama yang sudah pudar hingga tak terbaca. Lemari hanya berisi gantungan kosong."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Tidak ada yang jelas. Nama di buku ini sudah hilang."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Mungkin memang seharusnya tidak kita cari."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Atau mungkin memang sengaja tidak ditinggalkan."

    # Insiden: suasana memburuk. Ketakutan Lily naik dari lingkungan.
    $ putar_suara("audio/sfx/pintu_banting.ogg")
    "Saat aku berbalik, pintu kamar bergerak sendiri — pelan, lalu membanting. Lampu di lorong mati semua sekaligus."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Zayn—"
    $ tambah_ketakutan(TAKUT_PER_FIRASAT)
    "Dengung listrik yang tadi berhenti kini kembali, lebih dekat, seolah merambat di sepanjang dinding."

    # Keputusan 3 — di dalam gelap. Satu metodis, tiga terburu-buru.
    # Satu menu bercaption. Posisi metodis: ke-4.
    menu:
        "Pintu membanting dan lorong gelap. Apa yang kamu lakukan?"

        "Terobos pintu dan lari ke tangga.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku meraba pintu, mendorongnya terlalu keras, dan nyaris menjatuhkan Lily yang berdiri di belakangku. Kami berlari dalam gelap sampai tangga."
            "Di ujung koridor, dengung itu berhenti — seperti menunggu kami pergi."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Kita tidak memeriksa apa pun. Kita cuma lari."
        "Panggil penjaga sekeras mungkin.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "\"Pak! Pak Penjaga!\" Suaraku memantul di koridor kosong. Tidak ada jawaban. Bahkan dengung listrik pun seolah menahan diri."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Dia tinggal di belakang. Kalau dia tidak mendengar ini, berarti lantai ini benar-benar kosong."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Atau dia sengaja tidak mau naik."
        "Dorong pintu sampai jebol dengan tenaga.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku menubruk pintu dengan bahu. Engsel tua itu mengerang, tapi pintu hanya terbuka sedikit — cukup untuk kulihat lorong yang gelap dan dengung yang tak berujung."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Berhenti. Kamu bisa melukai dirimu sendiri."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Aku hanya butuh jalan keluar."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Atau kamu butuh alasan untuk tidak berpikir."
        "Tenangkan Lily dulu, lalu telusuri sumber dengung dengan lampu ponsel.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            "Aku menyalakan lampu ponsel dan menaruh tangan di bahu Lily sampai napasnya melambat. Lalu kutaruh cahaya itu ke dinding, mengikuti dengung dari panel ke panel — sampai berhenti di sekring lorong yang sudah lama terbakar."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Ini bukan hantu. Ini sekring yang mau mati sejak 2013. Dengungnya ikut arus, bukan ikut kita."
            show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
            show spr_lily_default as lily at spr_lily_kiri with dissolve
            l "Tapi pintunya tadi bergerak..."
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Angin. Jendela di ujung koridor tidak pernah ditutup. Aku akan memeriksanya nanti."

    "Pintu akhirnya terbuka. Lorong kembali seperti tadi — sunyi, setengah gelap, seolah tidak pernah terjadi apa-apa. Lampu di ujung koridor menyala lagi, satu per satu."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Orang yang menggambar itu... dia masih menunggu sesuatu, ya?"
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Aku tidak tahu. Tapi kita sudah mencatat tempat ini. Kalau nanti kita perlu kembali, kita tahu harus mulai dari mana."
    "Kami meninggalkan kamar itu dengan pintu tetap terbuka — seperti saat kami menemukannya."

    $ c01_lantai_atas_diperkenalkan = True
    $ c01_lantai_atas_selesai = True

label .selesai:
    "Kami turun kembali ke lobi. Lantai atas masih menyimpan kamar yang tidak pernah selesai ditinggalkan."
    return
