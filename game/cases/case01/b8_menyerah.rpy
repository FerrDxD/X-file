## Jalur menghentikan kasus lewat ponsel (permintaan pemilik 2026-12-08).
##
## Ponsel di papan tidak lagi membuka riwayat pesan. Setiap kali ditekan,
## pemain lebih dulu melihat konfirmasi (`screen konfirmasi_menyerah`), lalu
## label ini dijalankan lewat registry MENYERAH di core/navigation.rpy.
##
## Ini BUKAN penyelesaian kasus dan sengaja berbeda dari penutup biasa:
##   - tidak ada `screen laporan`,
##   - tidak ada laporan "kasus berhasil" di `c01_b7_percakapan`,
##   - koordinator menyatakan pencairan TIDAK diproses.
## Ending dicatat sebagai id baru `c01_menyerah` (id rilis tidak diganti).
## Canon tetap: koordinator tanpa nama dan tanpa sprite, hanya suara di
## telepon; IHM swasta dan hanya menangani hal supranatural. Pelaku, identitas
## korban, dan cara jasad berada di ruang listrik tetap tidak dijawab.
##
## Dua label, pola yang sama dengan b7_penutup: isi percakapan dipisah supaya
## bisa dijalankan tanpa mengakhiri sesi; pembungkus mencatat ending lalu
## kembali ke menu utama lewat `renpy.full_restart()`.

init python:
    ## Ending jalur menyerah. Tidak pernah tampil di `screen laporan`, tetapi
    ## wajib terdaftar supaya catat_kasus_menyerah() bisa mencatatnya ke
    ## persistent.endings sebagai ending tersendiri, bukan tercampur c01_buruk.
    def_ending(
        "c01_menyerah",
        "Menyerah",
        "Zayn dan Lily menghentikan kasus sebelum selesai. Tidak ada laporan "
        "penyelesaian yang diserahkan dan tidak ada pencairan bayaran. "
        "Gangguan di hotel tidak ditangani.",
        teks_koordinator=(
            "Koordinator IHM mencatat kasus C01 dihentikan, bukan diselesaikan. "
            "Tidak ada laporan yang bisa diserahkan ke klien; pencairan tidak diproses."
        ),
        teks_alasan={
            "menyerah": "Zayn memilih menghentikan kasus lewat ponsel, bukan menutupnya diam-diam.",
        },
    )


label c01_b8_menyerah_percakapan:
    ## Latar sama seperti prolog b0 dan penutup b7: hitam, hanya suara telepon.
    ## Tanpa sprite; koordinator tidak pernah muncul secara fisik.
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade

    "Ponsel di meja bergetar. Layar menyala: Koordinator."
    "Zayn menatap layar itu lebih lama dari yang perlu."

    $ mulai_panggilan("koordinator")
    $ bicara_telepon("koordinator", "Zayn. Ini belum jam laporan.")
    z "Saya tahu."
    z "Lily dan saya tidak bisa menangani kasus ini."
    $ bicara_telepon("koordinator", "Ulangi.")
    z "Bukan karena buktinya kurang. Kami tidak bisa melanjutkan."
    l "Aku yang pertama merasa ini di luar batas kami. Zayn yang memutuskan berhenti."
    $ bicara_telepon("koordinator", "Kalian sudah di lokasi. Klien menunggu.")
    z "Saya akan menghadap Pak Suhendra dan bilang kami mundur. Bukan menutup kasusnya diam-diam."
    $ bicara_telepon("koordinator", "Aku tidak bisa mengirim orang lain. Dan aku tidak akan memaksa kalian masuk lebih jauh.")
    l "Jangan kirim siapa pun."
    $ bicara_telepon("koordinator", "Baik.")
    $ bicara_telepon("koordinator", "Kasus ini kucatat dihentikan. Bukan selesai. Tidak ada laporan yang bisa kuserahkan ke klien, dan tidak ada pencairan.")
    z "Saya mengerti."
    $ bicara_telepon("koordinator", "Zayn. Setelah ini, jangan menelepon lagi soal kasus ini. Bukan karena aku marah. Karena tidak ada lagi yang bisa kami lakukan.")
    z "Sampai di sini."
    l "..."
    $ akhiri_panggilan()

    "Panggilan ditutup. Layar ponsel meredup, lalu mati."
    scene black with Fade(0.5, 0.4, 0.5)
    return


label c01_b8_menyerah:
    ## Catat ending dan tandai kasus berhenti SEBELUM percakapan. Keputusan
    ## pemain sudah dikunci di konfirmasi; catat_kasus_menyerah() memblokir
    ## rollback. `full_restart()` mengakhiri sesi seperti penutup biasa.
    $ catat_kasus_menyerah("c01")
    $ c01_kasus_selesai = True
    call c01_b8_menyerah_percakapan
    $ renpy.full_restart()
    return
