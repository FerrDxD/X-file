## Kasus 2 — Jalur menghentikan kasus lewat ponsel (spec kasus 2 §8, §11).
## Pola yang sama dengan c01_b8_menyerah: bukan penyelesaian kasus, tidak ada
## laporan, tidak ada pencairan. Ending dicatat sebagai c02_menyerah (sudah
## didaftarkan di data.rpy lewat def_ending). Koordinator tanpa nama dan tanpa
## sprite, hanya suara telepon.
##
## Dua label: `c02_b9_percakapan` (isi) dan `c02_b9_menyerah` (pembungkus).

init python:
    ## Tidak ada entri tambahan di sini: c02_menyerah sudah didaftarkan di
    ## data.rpy. Label ini hanya dipanggil lewat registry MENYERAH.

label c02_b9_percakapan:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade

    "Ponsel di meja bergetar. Layar menyala: Koordinator."
    "Zayn menatap layar itu lebih lama dari yang perlu."

    $ mulai_panggilan("koordinator")
    $ bicara_telepon("koordinator", "Zayn. Ini belum jam laporan.")
    z "Saya tahu."
    z "Lily dan saya tidak bisa menangani kasus ini."
    $ bicara_telepon("koordinator", "Ulangi.")
    z "Kampung itu menyimpan terlalu banyak. Warga menunggu jawaban, dan kami tidak bisa memberi yang mereka mau."
    l "Aku yang pertama merasa berat di kebun. Zayn yang memutuskan berhenti."
    $ bicara_telepon("koordinator", "Kalian sudah di lokasi. Basuki menunggu.")
    z "Saya akan menghadap Pak Basuki dan bilang kami mundur. Bukan menutup kasusnya diam-diam."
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


label c02_b9_menyerah:
    ## Catat ending dan tandai kasus berhenti SEBELUM percakapan.
    ## catat_kasus_menyerah() memblokir rollback. full_restart() mengakhiri
    ## sesi seperti penutup biasa.
    $ catat_kasus_menyerah("c02")
    $ c02_kasus_selesai = True
    call c02_b9_percakapan
    $ renpy.full_restart()
    return
