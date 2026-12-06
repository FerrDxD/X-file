## M9.x (irisan lantai atas) — babak 2: lantai atas hotel. STUB.
## Konten lokasi ini belum dikerjakan (MILESTONES: "lantai atas belum dikerjakan");
## yang dibangun di sini hanya titik masuk agar lokasi bisa dieksplorasi.
##
## Pembukaan progresif (keputusan pemilik proyek 2026-12-06): lokasi ini hanya
## muncul di papan setelah semua bukti lobi terkumpul (`semua_bukti_lokasi`).
## Belum ada hotspot/bukti/firasat di sini; survei kosong sampai konten menyusul.
##
## Canon: lokasi jasad (ruang listrik) sengaja tidak dijawab di sini; lantai atas
## adalah area survei netral, bukan tempat jasad.

label c01_b2_lantai_atas:
    # Kunjungan ulang lewat papan navigasi: jangan ulangi dialog pembuka.
    if c01_lantai_atas_diperkenalkan:
        jump .survei

    # Latar sementara dari token, bukan aset final (M10).
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__800) with fade

    "Lantai atas masih gelap. Belum ada yang bisa diselidiki di sini."
    $ c01_lantai_atas_diperkenalkan = True

label .survei:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__800) with fade
    $ lokasi_survei = "c01_lantai_atas"
    call investigasi_lokasi
    return
