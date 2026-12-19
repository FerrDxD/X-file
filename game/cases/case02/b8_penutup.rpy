## Kasus 2 — Penutup (spec kasus 2 §8, §11; pola b7_penutup kasus 1).
## Layar hitam dari token, tanpa sprite, hanya suara telepon koordinator.
## Cabang mengikuti ending yang tercatat di laporan_terakhir ("c02_baik",
## "c02_netral", "c02_buruk"). Tidak ada nominal pembayaran; hanya status
## pencairan. Setelah percakapan selesai, kembali ke menu utama.
##
## Dua label: `c02_b8_percakapan` (isi) dan `c02_b8_penutup` (pembungkus).

label c02_b8_percakapan:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade

    "Ponsel di meja bergetar. Layar menyala: Koordinator."
    "Balai desa sudah kosong; laporan kasus baru saja terkirim."

    $ mulai_panggilan("koordinator")
    $ bicara_telepon("koordinator", "Laporan kalian sudah masuk. Aku baca sampai habis.")
    z "Isinya tidak panjang."
    $ bicara_telepon("koordinator", "Cukup. Basuki sudah menerima salinan yang sama.")

    $ _akhir_c02 = (laporan_terakhir or {}).get("ending", "")

    if _akhir_c02 == "c02_baik":
        $ bicara_telepon("koordinator", "Keadilan lewat bukti, bukan legenda. Itu kalimatmu sendiri, kan?")
        z "Saya mencatatnya di laporan."
        $ bicara_telepon("koordinator", "Bagus. Jasad korban diurus secara layak, pelaku ditangkap polisi. Pencairan pembayaran diproses sesuai laporan.")
        l "Warga masih akan bicara tentang kuyang."
        $ bicara_telepon("koordinator", "Biarkan. Yang penting mereka tahu siapa pelakunya yang sebenarnya.")
    elif _akhir_c02 == "c02_netral":
        $ bicara_telepon("koordinator", "Gangguan reda sementara, tapi pelakunya belum tentu tertangkap. Itu bukan hasil yang bersih.")
        z "Kami tulis apa adanya. Bukti belum cukup untuk semuanya."
        $ bicara_telepon("koordinator", "Masih ada yang tersisa di kampung itu. Pencairan terbatas menunggu penutup kasus.")
        l "Aku masih memikirkan tanah di kebun."
    elif _akhir_c02 == "c02_buruk":
        $ bicara_telepon("koordinator", "Kasus ditutup. Pelaku bebas. Ternak terus hilang. Warga kehilangan kepercayaan pada kita.")
        z "Saya mencatat semua yang bisa saya tunjukkan."
        $ bicara_telepon("koordinator", "Aku tahu. Pencairan ditunda. IHM gagal di kampung ini.")
        l "Aku masih dengar ketukan itu di kepalaku."
    else:
        $ bicara_telepon("koordinator", "Aku belum menerima laporan yang bisa kubaca. Kirim ulang kalau sudah selesai.")

    $ bicara_telepon("koordinator", "Zayn. Lily. Istirahat. Perjalanan pulang masih jauh.")
    z "Sampai kasus berikutnya."
    l "Koordinator."
    $ bicara_telepon("koordinator", "Hm?")
    l "Kalau ada kasus lagi di kampung... tolong pastikan kami datang sebelum warga main hakim sendiri."
    $ bicara_telepon("koordinator", "Aku tidak bisa menjanjikan itu. Tapi aku catat.")
    $ akhiri_panggilan()
    "Panggilan ditutup. Layar ponsel meredup, lalu mati."

    scene black with Fade(0.5, 0.4, 0.5)
    return


label c02_b8_penutup:
    call c02_b8_percakapan
    $ renpy.full_restart()
    return
