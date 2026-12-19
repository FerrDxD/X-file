## Kasus 2 — Babak 5: Debrief di Balai Desa (spec kasus 2 §2, §7, §11).
## Kronologi (mekanik yang sama dengan Ruang Arsip kasus 1) lalu analisis
## bukti lewat `call screen analisis("c02")`. Kedua mekanik ada di core
## (core/kronologi.rpy, core/deduction.rpy); label ini hanya konten.
##
## Alur:
##   - Kronologi salah -> retry tanpa soft-lock (tidak ada penalti meteran).
##   - Kronologi keluar (None) -> kembali ke papan; balai bisa diklik lagi.
##   - Analisis: "berkas" membuka layar berkas lalu kembali ke analisis;
##     None kembali ke papan; "benar"/"sebagian"/"salah" lanjut ke
##     c02_b7_penyelesaian (penalti "salah" sudah diterapkan proses_analisis).
##   - Analisis benar diperlukan untuk membuka Kebun lewat papan; karena itu
##     debrief baru berjalan setelah c02_kebun_selesai (semua bukti terkumpul).

label c02_b6_analisis:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade
    "Balai desa kembali sunyi. Basuki sudah pulang; hanya papan catatan dan tumpukan berkas yang tersisa di meja."

    if not c02_analisis_selesai:
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Sebelum kita menyimpulkan, susun kronologinya dulu. Urutan yang salah akan membuat simpulan ikut salah."
        show spr_lily_default as pembicara at spr_lily_kanan with dissolve
        l "Mulai dari yang pertama terjadi."
        hide pembicara with dissolve

label .kronologi:
    $ kronologi_urutan = []
    call screen kronologi(C02_KRONOLOGI_ITEMS, "Kronologi Kasus C02")
    $ urutan_kronologi = _return

    if urutan_kronologi is None:
        "Kami menunda penyusunan kronologi. Papan catatan menunggu di dinding."
        return

    if not evaluasi_kronologi(urutan_kronologi, C02_KRONOLOGI_KUNCI):
        $ renpy.notify("Urutan kronologi keliru.")
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Ada yang salah urut. Mulai lagi dari yang paling awal."
        show spr_lily_default as pembicara at spr_lily_kanan with dissolve
        l "Tenang. Kita susun ulang."
        hide pembicara with dissolve
        jump .kronologi

    show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
    z "Urutannya cocok. Ternak hilang dulu, lalu ketukan, warga gelisah, baru kita datang."
    z "Setelah itu jejak kandang, cerita sesepuh, kuburan, dan jasad."
    show spr_lily_default as pembicara at spr_lily_kanan with dissolve
    l "Semuanya mengarah ke satu tempat. Ke kebun."
    hide pembicara with dissolve

label .analisis:
    call screen analisis("c02")
    $ hasil_c02 = _return

    if hasil_c02 == SURVEI_BERKAS:
        call screen berkas
        jump .analisis

    if hasil_c02 is None:
        "Kami belum siap menyimpulkan. Berkas masih terbuka di meja."
        return

    if hasil_c02 == "salah":
        $ renpy.notify("Simpulan keliru. Rasionalitas Zayn turun.")
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Simpulan ini keliru. Aku catat apa adanya, walaupun berat."
        show spr_lily_default as pembicara at spr_lily_kanan with dissolve
        l "Kita tetap harus memutuskan langkah berikutnya."
    elif hasil_c02 == "sebagian":
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Simpulan kami baru sebagian. Bukti belum cukup untuk menutup semuanya."
    else:
        show spr_zayn_default as pembicara at spr_zayn_kanan with dissolve
        z "Simpulan kami: ini bukan kuyang, tapi manusia. Dan jangkar masalahnya ada di tanah yang terganggu di kebun."
    hide pembicara with dissolve

    $ c02_analisis_selesai = True
    call c02_b7_penyelesaian
    return
