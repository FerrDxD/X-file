## M9.3 — Briefing kasus 1 (PRD 7.4 babak 1; FR-04).
## Suhendra menjelaskan masalahnya; Zayn bertanya prosedural; Lily tidak nyaman
## memegang brosur/foto hotel. Latar belakang Zayn dan Lily tetap samar.
##
## Canon yang dijaga: Suhendra tidak tahu apa yang terjadi di basement; pelaku,
## identitas korban, dan cara jasad berada di ruang listrik tidak dijawab di sini.
## IHM swasta dan hanya menangani hal supranatural — Zayn menegaskan batas itu.
##
## Latar sementara memakai Solid dari token, bukan aset final. Ganti dengan
## bg_c01_lobi saat aset M10 siap.

label c01_b1_briefing:
    # Fade in dari layar ponsel di b0. Warna sementara, bukan aset final.
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__900) with fade

    "Jakarta Barat, keesokan paginya."
    "Lobi hotel itu lebih besar dari bayangan Zayn. Debu menutupi lampu gantung yang sudah lama tidak menyala."

    suhendra "Zayn? Lily? Terima kasih sudah datang."
    z "Pak Suhendra."
    suhendra "Saya sudah menunggu sejak pagi. Maaf, tempat ini tidak seperti dulu."
    l "Hotel ini masih terlihat... utuh."
    suhendra "Yang terlihat, iya. Yang tidak terlihat, sudah lama tidak."

    z "Kami membaca pesan dari kantor. Anda bilang ada gangguan listrik."
    suhendra "Bukan hanya listrik. Genset mati tanpa sebab. Lift berhenti di basement. Suhu di lorong bisa turun tiba-tiba."
    z "Sejak kapan?"
    suhendra "Sejak 2008. Sejak saya berhenti mengurus operasional."
    z "Apa yang terjadi tahun itu?"
    suhendra "Banyak. Terlalu banyak untuk satu pagi."
    "Jawabannya terlalu cepat. Zayn mencatatnya tanpa berkomentar."

    z "Sudah ada teknisi yang memeriksa?"
    suhendra "Beberapa. Yang terakhir bilang kabelnya sudah diganti, tapi masalahnya kembali dalam seminggu."
    z "Dan Anda menghubungi kami karena..."
    suhendra "Karena saya sudah kehabisan cara lain. Saya mau menjual gedung ini. Setiap calon pembeli mundur setelah survei malam."
    l "Semuanya mundur?"
    suhendra "Semuanya. Tidak ada yang mau menjelaskan alasannya."

    z "Kami dari IHM swasta. Kami tidak menangani pidana, dan kami tidak menjanjikan identitas pelaku."
    suhendra "Saya tidak minta itu. Saya hanya ingin tahu apakah gedung ini masih bisa dijual."
    z "Kami akan memeriksa sumber gangguannya. Kalau ada yang bisa dijelaskan secara teknis, kami catat. Kalau tidak, kami catat juga."

    suhendra "Ini brosur lama. Foto-fotonya diambil sebelum hotel ditutup."
    "Suhendra menyodorkan map tipis. Lily menerimanya, lalu berhenti membuka halaman kedua."
    l "..."
    z "Lily?"
    l "Tidak apa-apa."
    z "Kamu belum melihatnya."
    l "Aku sudah melihat cukup."
    suhendra "Maaf. Kalau foto itu mengganggu—"
    l "Bukan fotonya."
    "Lily mengembalikan map itu tanpa menjelaskan."

    z "Apa yang ada di basement?"
    suhendra "Area parkir lama. Ruang listrik. Saya tidak turun ke sana sejak bertahun-tahun."
    z "Kenapa?"
    suhendra "Karena tidak ada yang perlu saya lihat di sana."
    l "Kunci basement masih ada?"
    suhendra "Ada. Saya serahkan ke Anda."
    "Suhendra meletakkan satu set kunci di atas meja. Bunyinya terlalu keras di lobi yang sepi."

    z "Kami mulai dari lobi dan lantai atas. Kalau perlu, kami turun ke basement."
    suhendra "Silakan. Saya akan menunggu di ruang depan."
    l "Pak Suhendra."
    suhendra "Ya?"
    l "Kalau boleh tahu... kenapa hotel ini tidak pernah laku?"
    suhendra "Karena orang datang, melihat, lalu merasa ada yang salah. Saya tidak bisa menyalahkan mereka."
    "Lily tidak bertanya lagi."
    z "Baik. Kita mulai."

    # Penanda sementara sampai babak lobi (M9.4) diisi.
    "Bersambung."

    return
