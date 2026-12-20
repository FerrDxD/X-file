## Kasus 2 — Babak 5: Debrief di Balai Desa (spec kasus 2 §2, §7, §11).
## Dipanggil dari papan_navigasi setelah Analisis di papan menyimpulkan
## "benar" dan semua area tuntas (def_debrief di data.rpy). Analisis tidak
## diulang di sini; label ini menyusun kronologi lalu lanjut ke penyelesaian.
##
## Alur:
##   - Kronologi salah -> retry tanpa soft-lock (tidak ada penalti meteran).
##   - Kronologi keluar (None) -> kembali ke papan; pemain bisa membuka
##     Analisis lagi untuk memicu debrief.

label c02_b6_analisis:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade
    "Balai desa kembali sunyi. Basuki sudah pulang; hanya papan catatan dan tumpukan berkas yang tersisa di meja."

    if not c02_analisis_selesai:
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Sebelum kita menyimpulkan, susun kronologinya dulu. Urutan yang salah akan membuat simpulan ikut salah."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Mulai dari yang pertama terjadi."
        hide zayn with dissolve
        hide lily with dissolve

label .kronologi:
    $ kronologi_urutan = []
    call screen kronologi(C02_KRONOLOGI_ITEMS, "Kronologi Kasus C02")
    $ urutan_kronologi = _return

    if urutan_kronologi is None:
        "Kami menunda penyusunan kronologi. Papan catatan menunggu di dinding."
        return

    if not evaluasi_kronologi(urutan_kronologi, C02_KRONOLOGI_KUNCI):
        $ renpy.notify("Urutan kronologi keliru.")
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Ada yang salah urut. Mulai lagi dari yang paling awal."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Tenang. Kita susun ulang."
        hide zayn with dissolve
        hide lily with dissolve
        jump .kronologi

    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Urutannya cocok. Ternak hilang dulu, lalu ketukan, warga gelisah, baru kita datang."
    z "Setelah itu jejak kandang, cerita sesepuh, kuburan, dan jasad."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Semuanya mengarah ke satu tempat. Ke kebun."
    hide zayn with dissolve
    hide lily with dissolve

    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Simpulan kami: ini bukan kuyang. Pelakunya manusia, dan semuanya bermula dari tanah yang terganggu di kebun."
    hide zayn with dissolve
    hide lily with dissolve

    $ c02_analisis_selesai = True
    call c02_b7_penyelesaian
    return
