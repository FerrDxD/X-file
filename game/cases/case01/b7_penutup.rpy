## M9.9 `b7_penutup` — penutup kasus 1 (PRD §7.4 babak 7; FR-17).
##
## Layar hitam yang sama seperti prolog `b0` (Solid dari token), **tanpa sprite,
## hanya dialog**: percakapan telepon antara koordinator dengan Zayn dan Lily
## setelah laporan kasus diserahkan. Setelah percakapan selesai, game kembali ke
## **menu utama** (permintaan pemilik proyek 2026-12-07).
##
## Canon (AGENTS §7.1): koordinator tanpa nama, tanpa sprite, tanpa adegan tatap
## muka — hanya suara di telepon. IHM swasta dan hanya menangani hal
## supranatural. Pelaku tidak diketahui; identitas korban tidak ditelusuri; cara
## jasad berada di ruang listrik tidak dijelaskan. Tidak ada angka nominal
## pembayaran — hanya status pencairan.
##
## Dua label, dipisah supaya isi percakapan bisa diuji tanpa mengakhiri sesi:
##   - `c01_b7_percakapan` : isi percakapan (murni konten).
##   - `c01_b7_penutup`    : pembungkus — percakapan lalu kembali ke menu utama
##                           lewat `renpy.full_restart()` (cara Ren'Py
##                           mengakhiri permainan dan menampilkan menu utama).
##
## Indikator panggilan ditahan sekali untuk seluruh percakapan lewat
## `mulai_panggilan()`/`akhiri_panggilan()` (core/comms.rpy), bukan per kalimat,
## supaya tidak berkedip. Tidak ada mekanik atau layar baru.

label c01_b7_percakapan:
    ## Latar sementara dari token (bukan aset final) — sama seperti prolog:
    ## hitam, hanya layar ponsel yang menyala. Tanpa sprite.
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade

    "Ponsel di meja bergetar. Layar menyala: Koordinator."
    "Malam sudah larut. Laporan kasus baru saja terkirim."

    $ mulai_panggilan("koordinator")
    $ bicara_telepon("koordinator", "Laporan kalian sudah masuk. Aku baca sampai habis, dua kali.")
    z "Isinya tidak panjang."
    $ bicara_telepon("koordinator", "Cukup. Klien sudah menerima salinan yang sama.")
    l "Dia membacanya?"
    $ bicara_telepon("koordinator", "Dia membacanya. Dia tidak bertanya lebih jauh soal ruang itu, dan aku tidak mendorongnya.")

    ## Cabang penutup mengikuti ending yang sudah dicatat penyelesaian (M8.1).
    ## Pembicaraan berbeda menurut hasil, tetapi tidak menambah jawaban atas apa
    ## yang sengaja dibiarkan terbuka.
    $ _akhir_c01 = (laporan_terakhir or {}).get("ending", "")

    if _akhir_c01 == "c01_baik":
        $ bicara_telepon("koordinator", "Pemindahan dan penguburan yang layak kuuruskan ke klien. Aku minta bukti tertulis, bukan janji.")
        z "Sudah kami minta. Tertulis."
        $ bicara_telepon("koordinator", "Bagus. Pencairan pembayaran diproses sesuai laporan.")
        $ bicara_telepon("koordinator", "Satu hal. Di laporan itu tidak ada nama siapa pun, dan tidak ada tebakan siapa yang melakukan apa. Bagus. Bukan urusan kita.")
        z "Bukan."
        l "Aku sempat ingin menuliskannya."
        $ bicara_telepon("koordinator", "Aku tahu. Jangan.")
    elif _akhir_c01 == "c01_netral":
        $ bicara_telepon("koordinator", "Pengusiran tanpa memindahkan jasad. Aku tidak akan bilang itu keputusan yang salah.")
        $ bicara_telepon("koordinator", "Tapi kalian tahu akarnya masih di sana.")
        z "Kami tulis itu di laporan. Tidak kami sembunyikan."
        $ bicara_telepon("koordinator", "Pencairan sebagian. Bukan karena kerja kalian kurang.")
        l "Karena belum selesai."
        $ bicara_telepon("koordinator", "Ya.")
    elif _akhir_c01 == "c01_buruk":
        $ bicara_telepon("koordinator", "Laporannya tipis. Aku tidak akan menebak kenapa.")
        z "Kami menulis yang bisa kami tunjukkan."
        $ bicara_telepon("koordinator", "Gangguan di gedung itu berlanjut. Klien menelepon lagi tadi malam.")
        l "Aku masih memikirkan ruang itu."
        $ bicara_telepon("koordinator", "Pencairan ditunda. Bukan hukuman — hanya belum ada yang bisa dibayar.")
    else:
        $ bicara_telepon("koordinator", "Aku belum menerima laporan yang bisa kubaca. Kirim ulang kalau memang sudah selesai.")

    $ bicara_telepon("koordinator", "Zayn. Lily. Istirahat. Kalian berdua belum tidur.")
    z "Sampai kasus berikutnya."
    l "Koordinator."
    $ bicara_telepon("koordinator", "Hm?")
    l "Kalau ada kasus lain seperti ini... beri kami jeda sehari dulu."
    $ bicara_telepon("koordinator", "Aku tidak bisa menjanjikan itu.")

    $ akhiri_panggilan()
    "Panggilan ditutup. Layar ponsel meredup, lalu mati."

    scene black with Fade(0.5, 0.4, 0.5)
    return


label c01_b7_penutup:
    call c01_b7_percakapan

    ## Kembali ke menu utama (permintaan pemilik proyek 2026-12-07).
    ## `full_restart()` membuang konteks permainan dan menampilkan menu utama
    ## memakai `config.end_game_transition`; `label start` tidak dijalankan lagi
    ## sampai pemain memilih menu baru. Tidak ada jalur yang kembali ke papan
    ## setelah kasus selesai.
    $ renpy.full_restart()
    return
