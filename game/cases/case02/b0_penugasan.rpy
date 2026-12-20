## Kasus 2 — Penugasan dari Koordinator (spec kasus 2 §2, §11).
## Konten hanya memanggil API inti (R3): pesan() dari core/comms.rpy.
## Koordinator tanpa nama dan tanpa sprite (AGENTS 7.1); kontak lewat ponsel.
## Latar sementara dari token (bukan aset final): belum ada aset kasus 2.

label c02_b0_penugasan:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade

    "Banten, 2023. Empat bulan setelah kasus hotel."
    "Ponsel di meja bergetar. Layar menyala."

    $ pesan("koordinator", "Zayn, Lily. Ada klien baru.")
    $ pesan("koordinator", "Kampung di Banten, dekat jalan utama. Ketua RT-nya bernama Basuki.")
    $ pesan("koordinator", "Ternak warga hilang berturut-turut. Warga mendengar ketukan di jendela malam-malam.")
    $ pesan("koordinator", "Mereka menyebut kuyang.")
    $ pesan("koordinator", "Basuki minta kita memeriksa sebelum warga bertindak sendiri.")
    $ pesan("koordinator", "Temui dia di balai desa. Bawa Lily.")
    $ pesan("koordinator", "Ingat lingkup kita: hanya gangguan supranatural. Kalau ternyata pelakunya manusia, serahkan ke pihak berwenang.")

    z "Kuyang."
    l "Legenda Sunda. Biasanya dikaitkan dengan perempuan yang mencari janin."
    z "Itu kata warga. Belum ada bukti."
    l "Aku belum melihat kampungnya."
    z "Kita berangkat besok pagi."
    l "Zayn."
    z "Hm?"
    l "Ketukan di jendela... itu bukan cerita kuyang yang biasa kudengar."
    z "Kalau begitu kita mulai dari yang bisa diperiksa."
    l "Aku tahu. Aku hanya belum suka rasanya."

    scene black with Fade(0.5, 0.4, 0.5)
    return
