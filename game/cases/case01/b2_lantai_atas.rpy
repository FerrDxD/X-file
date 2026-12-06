## M9.4 (irisan lantai atas) — babak 2: lantai atas hotel.
## Mekanik BEDA dari lobi: lobi memakai hotspot (`investigasi_lokasi`), lantai
## atas memakai branch choice (`menu:`) — keputusan pemilik proyek 2026-12-06.
## Tiap titik keputusan menawarkan EMPAT opsi: satu metodis, tiga terburu-buru,
## TANPA label — pemain harus menalar sendiri mana yang mengikuti cara Zayn
## (keputusan pemilik proyek: "dinyatakan secara implisit, biar pemain
## kesulitan"). Keputusan metodis memulihkan rasionalitas; terburu-buru
## menurunkannya. Posisi opsi metodis diacak antar-titik supaya tidak mudah
## ditebak. Ketakutan Lily naik sekali pada momen atmosferik.
##
## Rantai petunjuk (PRD 7.5, ditetapkan): lantai atas TIDAK menghasilkan bukti
## baru — dua bukti babak 2 sudah lengkap di lobi. Scene ini atmosfer +
## karakter + mekanik meteran; temuan berikutnya ada di babak 3 (Riset).
##
## Canon: lokasi jasad (ruang listrik) sengaja tidak dijawab di sini; lantai atas
## adalah area survei netral. Setengah lantai tertutup dan listrik seadanya
## (PRD 7.4) adalah latar, bukan petunjuk baru. Zayn tetap profesional,
## Lily peka — suara masing-masing dipertahankan.

label c01_b2_lantai_atas:
    # Kunjungan pertama: scene penuh dengan pilihan. Kunjungan berikutnya tidak
    # mengulang (flag di state.rpy) supaya konsekuensi meteran tidak dipanen
    # ulang dengan keluar-masuk papan.
    if c01_lantai_atas_diperkenalkan:
        jump .selesai

    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__800) with fade

    "Tangga berakhir di lorong yang setengah gelap. Sebagian koridor ditutup garis polisi yang lusuh dan papan 'DILARANG MASUK' yang kusam."
    "Lily berjalan pelan di belakangku. Di dinding ada papan catatan perawatan yang digantung, sebagian besar sudah pudar. Di ujung lorong, lampu neon berkedip dengan ritme yang tidak teratur."
    l "Lantai ini... kenapa rasanya seperti tidak pernah ditinggalkan dengan benar?"
    z "Karena memang tidak. Hotel ini tutup sebagian, bukan sekalian. Tamu terakhir pergi lama sebelum gedungnya mati."
    z "Tempat seperti ini tidak memberi jawaban cuma-cuma. Yang menentukan adalah urutan kita membacanya."

    # Keputusan 1 — membaca lingkungan. Satu opsi metodis, tiga terburu-buru.
    menu:
        "Abaikan papan catatan dan cari celah masuk ke bagian tertutup.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            z "Catatan itu pasti daftar keluhan lama. Kita tidak punya waktu untuk membacanya."
            "Aku mendorong garis polisi dan melangkah ke bagian lorong yang tertutup. Lily menahan napas."
            l "Zayn... jangan terburu-buru."
            z "Aku hanya melihat-lihat."
        "Foto papan catatannya dengan ponsel, nanti dibaca di lobi.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku memotret papan catatan itu sekejap lalu melangkah melewati garis polisi. Detail halusnya hilang di layar."
            z "Catatan ini tidak akan ke mana-mana. Kita baca nanti saja, sambil duduk."
            l "Nanti mungkin sudah terlambat. Catatannya ada di sini, bukan di lobi."
        "Periksa bagian lantai yang tidak tertutup lebih dulu.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku memilih melewati bagian lorong yang terbuka, melihat kamar-kamar kosong dengan pintu terbuka. Tidak ada yang aneh — hanya debu dan kamar mandi kering."
            z "Bagian terbuka tidak menyimpan apa-apa. Membuang waktu."
            "Lily menatapku seperti ingin mengatakan sesuatu, lalu memilih diam."
        "Baca papan catatan perawatan di dinding.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            "Satu kalimat di papan catatan masih terbaca jelas: 'pemadaman berulang sejak 2013, perbaikan dihentikan, lantai ditutup sementara'."
            z "Mereka berhenti memperbaiki, lalu menutup lantai. Bukan karena gedungnya mati — biaya perawatannya yang tidak masuk akal."
            l "Jadi yang menutup lantai ini bukan hantu, tapi kertas?"
            z "Belum tentu. Tapi kalau mau menyalahkan sesuatu, mulai dari yang bisa dibaca."

    # Momen atmosferik: ketakutan Lily naik dari lingkungan, bukan dari pilihan.
    "Di tengah lorong, lampu neon berkedip sekali lagi — lebih lama, sampai terdengar dengung dari balik dinding."
    l "Itu bukan lampu biasa. Rasanya seperti ada yang menunggu di baliknya."
    $ tambah_ketakutan(TAKUT_PER_FIRASAT)
    z "Bisa jadi. Atau bisa jadi panel listriknya yang longgar. Kita buktikan."

    # Keputusan 2 — lampu berkedip. Satu opsi metodis, tiga terburu-buru.
    menu:
        "Periksa pola kedipan dan telusuri sumber dengungnya.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            "Kuperhatikan: kedipan itu mengikuti dengung, dan dengung itu datang dari panel di ujung lorong — bukan dari ruangan kosong."
            z "Kedip ini ada polanya. Kalau ada yang 'menunggu', dia ikut sirkuit listriknya."
            l "Aku tetap tidak suka lantai ini."
        "Ikuti perasaan Lily dan terus berjalan ke arah yang dia tunjuk.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            z "Kalau kamu merasa begitu, kita ikuti saja."
            "Aku berjalan mengikuti arah yang ditunjuk Lily, tanpa tahu ke mana ujungnya. Lampu di belakang kami mati satu per satu."
            l "Jangan berhenti. Ayo terus."
        "Buka panel listrik di dinding untuk melihat isinya langsung.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku memaksa penutup panel yang berkarat terbuka. Isinya kering dan sepi — tidak ada yang menyala atau berkedip sekarang."
            z "Tidak ada apa-apa di sini. Panelnya mati."
            l "Kamu membukanya terlalu cepat. Dengungnya baru saja."
        "Abaikan lampu itu dan lanjut mencari ruangan yang lebih besar.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            z "Lampu berkedip itu cuma lampu tua. Gedung ini sudah 15 tahun mati — bukan segalanya harus dikaitkan."
            "Aku melewati lampu itu. Sedetik kemudian kedipan berhenti sendiri, dan Lily melihat ke belakang."
            l "Zayn, itu tadi... aku merasakannya berhenti tepat saat kita lewat."

    # Ujung lorong: pintu besi bersegel — titik yang sengaja tidak dibuka.
    "Kami berhenti di ujung lorong. Sebuah pintu besi tertutup rapat dengan segel yang sudah berkarat. Di baliknya, dengung listrik tidak pernah berhenti."
    z "Ini yang menutup lantai. Bukan kunci — segel yang tidak pernah dibuka lagi."
    l "Kamu mau membukanya?"
    z "Tidak. Belum waktunya."

    # Keputusan 3 — pintu bersegel. Satu opsi metodis, tiga terburu-buru.
    menu:
        "Paksakan buka pintu itu sekarang.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku menarik segelnya. Besi berkarat itu tidak bergerak — hanya mengeluarkan suara yang membuat Lily mundur selangkah."
            l "Zayn, berhenti. Kita belum tahu apa yang di balik itu."
            z "Kamu benar. Kita belum siap."
        "Catat posisi pintu dan arah dengungnya untuk laporan.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            "Aku mencatat posisi segel dan arah dengung listriknya. Nanti, kalau semua bukti sudah terkumpul, pintu ini akan terbuka dengan sendirinya."
            z "Kita kembali. Masih ada bagian lain hotel ini yang harus kita baca dulu."
        "Suruh Lily periksa pintunya — dia lebih peka dari aku.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Lily mendekati pintu perlahan, tangan kanannya terjulur. Saat jarinya nyaris menyentuh segel, dia berhenti dan menggeleng."
            l "Aku tidak mau menyentuhnya. Ini... terlalu dekat dengan sesuatu."
            z "Baiklah. Kalau Lily berkata begitu, kita mundur."
        "Langsung turun tanpa mencatat apa-apa.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            z "Lantai ini tidak menyimpan apa-apa. Kita turun saja, laporan nanti."
            "Aku berbalik tanpa membuka buku catatan. Lily melihat sekilas ke pintu bersegel itu, lalu mengikuti."
            l "Aku harap kamu benar soal laporan nanti."

    $ c01_lantai_atas_diperkenalkan = True

label .selesai:
    "Kami turun kembali ke lobi. Lantai atas masih menyimpan pertanyaan yang sama seperti sebelumnya."
    return
