## M9.4 (irisan lantai atas) — babak 2: lantai atas hotel.
## Mekanik BEDA dari lobi: lobi memakai hotspot (`investigasi_lokasi`), lantai
## atas memakai branch choice (`menu:`) — keputusan pemilik proyek 2026-12-06.
## Tiap keputusan menggerakkan meteran rasionalitas Zayn (naik bila metodis,
## turun bila terburu-buru); ketakutan Lily naik sekali pada momen atmosferik.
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

    "Tangga berakhir di lorong yang setengah gelap. Sebagian koridor ditutup garis polisi yang sudah lusuh dan papan 'DILARANG MASUK' yang kusam."
    "Lily berjalan pelan di belakangku. Di ujung lorong, lampu neon berkedip dengan ritme yang tidak teratur."
    l "Lantai ini... kenapa rasanya seperti tidak pernah ditinggalkan dengan benar?"
    z "Karena memang tidak. Hotel ini tutup sebagian, bukan sekalian. Tamu terakhir pergi lama sebelum gedungnya mati."
    z "Ada dua cara menangani tempat ini: baca dulu apa yang tertinggal, atau langsung cari celah."

    # Keputusan 1: membaca lingkungan vs. menerobos.
    menu:
        "Baca catatan perawatan di dinding dulu.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            "Di dinding ada papan catatan perawatan yang digantung. Sebagian besar sudah pudar, tapi satu kalimat masih terbaca: 'pemadaman berulang sejak 2013, perbaikan dihentikan, lantai ditutup sementara'."
            z "Mereka berhenti memperbaiki, lalu menutup lantai. Bukan karena gedungnya mati — biaya perawatannya yang tidak masuk akal."
            l "Jadi yang menutup lantai ini bukan hantu, tapi kertas?"
            z "Belum tentu. Tapi kalau mau menyalahkan sesuatu, mulai dari yang bisa dibaca."
        "Abaikan catatan dan cari celah masuk.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            z "Catatan itu pasti daftar keluhan lama. Kita tidak punya waktu untuk membacanya."
            "Aku mendorong garis polisi dan melangkah ke bagian lorong yang tertutup. Lily menahan napas."
            l "Zayn... jangan terburu-buru."
            z "Aku hanya melihat-lihat."

    # Momen atmosferik: ketakutan Lily naik dari lingkungan, bukan dari pilihan.
    "Di tengah lorong, lampu neon berkedip sekali lagi — lebih lama, sampai terdengar dengung dari balik dinding."
    l "Itu bukan lampu biasa. Rasanya seperti ada yang menunggu di baliknya."
    $ tambah_ketakutan(TAKUT_PER_FIRASAT)
    z "Bisa jadi. Atau bisa jadi panel listriknya yang longgar. Kita buktikan."

    # Keputusan 2: pola teknis vs. intuisi.
    menu:
        "Periksa pola kedipannya dulu.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            "Kuperhatikan: kedipan itu mengikuti dengung, dan dengung itu datang dari panel di ujung lorong — bukan dari ruangan kosong."
            z "Kedip ini ada polanya. Kalau ada yang 'menunggu', dia ikut sirkuit listriknya."
            l "Aku tetap tidak suka lantai ini."
        "Percaya perasaan Lily dan ikuti dinginnya.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            z "Kalau kamu merasa begitu, kita ikuti saja."
            "Aku berjalan mengikuti arah yang ditunjuk Lily, tanpa tahu ke mana ujungnya. Lampu di belakang kami mati satu per satu."
            l "Jangan berhenti. Ayo terus."

    # Ujung lorong: pintu besi bersegel — titik yang sengaja tidak dibuka.
    "Kami berhenti di ujung lorong. Sebuah pintu besi tertutup rapat dengan segel yang sudah berkarat. Di baliknya, dengung listrik tidak pernah berhenti."
    z "Ini yang menutup lantai. Bukan kunci — segel yang tidak pernah dibuka lagi."
    l "Kamu mau membukanya?"
    z "Tidak. Belum waktunya. Kalau dipaksakan sekarang, kita kehilangan cara membacanya dengan benar."

    # Keputusan 3: mencatat vs. memaksa.
    menu:
        "Catat posisinya untuk laporan — jangan dipaksa.":
            $ tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)
            "Aku mencatat posisi segel dan arah dengung listriknya. Nanti, kalau semua bukti sudah terkumpul, pintu ini akan terbuka dengan sendirinya."
            z "Kita kembali. Masih ada bagian lain hotel ini yang harus kita baca dulu."
        "Paksakan pintu itu sekarang.":
            $ tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)
            "Aku menarik segelnya. Besi berkarat itu tidak bergerak — hanya mengeluarkan suara yang membuat Lily mundur selangkah."
            l "Zayn, berhenti. Kita belum tahu apa yang di balik itu."
            z "Kamu benar. Kita belum siap."

    $ c01_lantai_atas_diperkenalkan = True

label .selesai:
    "Kami turun kembali ke lobi. Lantai atas masih menyimpan pertanyaan yang sama seperti sebelumnya."
    return
