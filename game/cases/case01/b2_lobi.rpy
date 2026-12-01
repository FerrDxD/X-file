## M9.4 (irisan lobi) — babak 2: lobi hotel.
## Dialog mendahului data: ID bukti dan label aksi ditetapkan di sini, lalu
## data.rpy mendaftarkannya. Kru sisa tidak memakai label nama; dialog mereka
## disampaikan lewat narasi (keputusan pemilik proyek).
##
## Canon: pelaku, identitas korban, dan cara jasad berada di ruang listrik tidak
## dijawab di sini. Suhendra menunggu di ruang depan; lobi hanya latar survei.

label c01_b2_lobi:
    # Latar sementara dari token, bukan aset final (M10).
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__800) with fade

    "Lobi itu menyimpan sisa masa jayanya: lampu gantung yang redup, meja resepsionis berdebu, dan deretan kursi yang ditutup kain."
    "Suhendra menunggu di ruang depan. Yang tersisa di sini hanya bunyi langkah Zayn dan Lily."

    z "Kita mulai dari meja resepsionis. Buku keluhan biasanya disimpan di laci."
    l "Aku ikut."
    z "Kalau kamu merasa sesuatu, bilang."
    l "Itu bukan pertanyaan."
    z "Bukan. Itu prosedur."
    "Lily menatapnya sebentar, lalu mengangguk."

    $ lokasi_survei = "c01_lobi"
    call investigasi_lokasi
    return


label c01_lobi_buku_keluhan:
    "Di dalam laci meja resepsionis ada buku bersampul kulit yang tepinya sudah mengeras."
    z "Buku keluhan. Masih ada beberapa halaman terisi."
    "Zayn membuka halaman pertama. Tulisan tangan berganti-ganti, tetapi keluhannya mirip."
    z "\"Lampu di lorong berkedip lagi.\""
    z "\"Hawa dingin di lantai dua, padahal AC mati.\""
    z "Semuanya dimulai sekitar 2008. Sebelum itu, keluhannya biasa: air panas, kebersihan, suara dari kamar sebelah."
    l "Setelah 2008, keluhannya berubah."
    z "Iya. Dan ada catatan di margin."
    z "\"Hotel terkutuk.\""
    l "Siapa yang menulis itu?"
    z "Tidak ada nama. Tulisan tangannya sama, berulang di beberapa halaman."
    "Zayn memotret halaman yang paling banyak ditandai."
    $ temukan_bukti("c01_keluhan_tamu")
    return
