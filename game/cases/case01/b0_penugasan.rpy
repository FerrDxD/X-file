## M9.2 — Penugasan dari Koordinator (PRD 6 langkah 0; FR-17).
## Konten hanya memanggil API inti (R3): pesan() dari core/comms.rpy.
## Koordinator tanpa nama dan tanpa sprite (AGENTS 7.1); semua kontak lewat
## ponsel, sebelum kasus dimulai.
##
## Canon yang dijaga: IHM swasta dan hanya menangani hal supranatural. Zayn
## profesional dan metodis; Lily peka. Latar belakang keduanya tetap samar.

label c01_b0_penugasan:
    # Latar sementara dari token (bukan aset final): malam, layar ponsel menyala.
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade

    "Jakarta, 2023."
    "Ponsel di meja bergetar. Layar menyala."

    $ pesan("koordinator", "Zayn, Lily. Ada klien baru.")
    $ pesan("koordinator", "Hotel di Jakarta Barat. Sudah lama kosong.")
    $ pesan("koordinator", "Pemiliknya, Suhendra. Dia bilang gangguan listrik dan hawa aneh sudah bertahun-tahun.")
    $ pesan("koordinator", "Dia mau menjual gedungnya. Ini percobaan terakhir sebelum aset dilepas.")
    $ pesan("koordinator", "Temui dia besok pagi di lobi. Bawa Lily.")
    $ pesan("koordinator", "Ingat: lingkup kita hanya gangguan supranatural. Jangan menjanjikan penyelidikan pidana.")

    z "Hotel di Jakarta Barat. Sudah bertahun-tahun kosong."
    l "Aku belum melihat tempatnya."
    z "Kita berangkat besok."
    l "Zayn."
    z "Hm?"
    l "Pesan itu... aku belum tahu kenapa, tapi aku sudah tidak suka."
    z "Kita baru dapat pesan."
    l "Aku tahu."
    z "Jangan menyimpulkan dari perasaan."
    l "Aku tidak menyimpulkan. Aku hanya mengatakan apa yang kurasakan."

    scene black with Fade(0.5, 0.4, 0.5)
    return
