## Layar urutan kronologi (M9.5). Displayable only (R3): pemain mengklik kartu
## untuk menyusunnya; evaluasi ada di `core/kronologi.rpy`, konten kasus.
## `Return(list(urutan))` bila lengkap + Periksa; `Return(None)` bila keluar.
## Tidak ada `threading`. Target sentuh ≥48px.
##
## Visual (2026-12-07, disetujui pemilik; arah "kertas arsip"): panel kertas
## `paper` + kartu `paper_elevated`, bingkai paper-border, font dossier + UI,
## amber700 untuk aksen, ink untuk teks. Hanya token generated; tanpa aset,
## shadow, gradien. Logika `SetVariable`/`sensitive`/`Return`, items, evaluasi,
## dan protokol TIDAK berubah.

screen kronologi(items, judul="Susun kronologi"):

    modal True

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1500
        ysize 800
        background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
        padding (24, 24)

        vbox:
            spacing 14

            text judul:
                style "kronologi_title"
                xalign 0.5

            if kronologi_urutan:
                text _("Urutan kamu — klik kartu sesuai kejadian paling awal dulu."):
                    style "kronologi_help"
                    xalign 0.5
            else:
                text _("Klik kartu sesuai kejadian paling awal dulu."):
                    style "kronologi_help"
                    xalign 0.5

            ## Kartu yang belum dipakai bisa diklik; yang sudah dipakai mati.
            hbox:
                spacing 16
                xalign 0.5

                for item in items:
                    ## Bingkai kartu dari token tanpa aset; bingkai + kertas
                    ## terpisah supaya ada kedalaman (tanpa shadow).
                    ##
                    ## Perbaikan 2026-12-07: bingkai dulu duduk di LUAR tombol
                    ## (frame pembungkus), jadi warnanya tidak pernah ikut
                    ## keadaan - hover hanya menggeser isi kertas dari
                    ## PAPER_ELEVATED #F7F3EA ke PAPER #EFE8D8 (1.10:1, tak
                    ## terasa) dan kartu yang sudah dipakai memakai isi yang
                    ## sama persis dengan kartu yang masih bisa diklik.
                    ## Sekarang tombolnya sendiri yang memuat bingkai.
                    button:
                        style "kronologi_card"
                        action SetVariable(
                            "kronologi_urutan", kronologi_urutan + [item["id"]])
                        sensitive item["id"] not in kronologi_urutan

                        frame:
                            style "kronologi_card_kertas"

                            vbox:
                                spacing 6
                                xalign 0.5
                                yalign 0.5

                                if item["id"] in kronologi_urutan:
                                    text ("%d" % (kronologi_urutan.index(item["id"]) + 1)):
                                        style "kronologi_badge"
                                        xalign 0.5

                                text item["judul"]:
                                    style "kronologi_card_title"
                                    xalign 0.5

                                if item["teks"] is not None:
                                    text item["teks"]:
                                        style "kronologi_card_body"
                                        xalign 0.5

            ## Urutan yang kamu susun sejauh ini; slot kosong + terisi.
            text _("URUTAN KAMU"):
                style "kronologi_slot_label"
                xalign 0.5

            hbox:
                spacing 12
                xalign 0.5

                for i in range(len(items)):
                    frame:
                        xsize 360
                        ysize 56
                        background Solid(
                            TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED
                            if i < len(kronologi_urutan)
                            else TOKEN_SEMANTIC_COLOR_PAPER)
                        padding (12, 12)

                        if i < len(kronologi_urutan):
                            text ("%d. %s" % (
                                i + 1,
                                [c["judul"] for c in items if c["id"] == kronologi_urutan[i]][0])):
                                style "kronologi_slot_filled"
                                xalign 0.5
                        else:
                            text ("%d. —" % (i + 1)):
                                style "kronologi_slot_empty"
                                xalign 0.5

            hbox:
                spacing 12
                xalign 0.5

                textbutton _("Reset"):
                    style "kronologi_button"
                    xminimum 48
                    yminimum 48
                    action SetVariable("kronologi_urutan", [])

                if len(kronologi_urutan) == len(items):
                    textbutton _("Periksa"):
                        style "kronologi_primary"
                        xminimum 48
                        yminimum 48
                        action Return(list(kronologi_urutan))

                textbutton _("Keluar"):
                    style "kronologi_button"
                    xminimum 48
                    yminimum 48
                    action Return(None)


style kronologi_title is say_label:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size 44
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    xalign 0.5

style kronologi_help is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size 24
    color TOKEN_PRIMITIVE_COLOR_INK__600
    xalign 0.5
    text_align 0.5

## Bingkai kartu membawa keadaan (perbaikan 2026-12-07). Bingkai 2px dulu
## berada di luar tombol, sehingga tidak pernah ikut berubah: hover hanya
## menggeser isi kertas PAPER_ELEVATED #F7F3EA -> PAPER #EFE8D8 = 1.10:1
## (praktis tak terasa di teka-teki yang seluruh interaksinya mengklik kartu),
## dan kartu yang sudah dipakai (insensitive) memakai isi yang sama persis
## dengan kartu yang masih bisa diklik. Pola lapis-luar-garis yang sama dengan
## dialog_garis (screens.rpy) dan analisis_slot_tombol:
##   bisa dipakai  PAPER_BORDER #C4B79B - 1.62:1 lawan kertas layar
##   kena kursor   AMBER__700  #92400E - 5.81:1, aksen "kartu ini bisa diambil"
##   sudah dipakai PAPER       #EFE8D8 - menyatu dengan layar, kartu turun rata
## Isi kartu sengaja tetap PAPER_ELEVATED di semua keadaan: warna teks judul
## (amber 6.40:1) dan isi (ink600 8.24:1) jadi tidak pernah berubah
## keterbacaannya hanya karena kartu disorot atau sudah dipakai.
##
## `xsize`/`ysize` di sini 360x180 (bingkai), isi 356x176 - angka yang sama
## dengan bingkai pembungkus yang lama, jadi posisi kartu di layar tidak
## bergeser. Padding teks pindah ke `kronologi_card_kertas` (14,12).
style kronologi_card is button:
    xsize 360
    ysize 180
    xalign 0.5
    padding (2, 2, 2, 2)
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    insensitive_background Solid(TOKEN_SEMANTIC_COLOR_PAPER)

style kronologi_card_kertas is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    padding (14, 12, 14, 12)
    xfill True
    yfill True

style kronologi_card_title is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size 24
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    xalign 0.5
    text_align 0.5

style kronologi_card_body is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size 16
    color TOKEN_PRIMITIVE_COLOR_INK__600
    xalign 0.5
    text_align 0.5

style kronologi_badge is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size 16
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    xalign 0.5

style kronologi_slot_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size 16
    color TOKEN_PRIMITIVE_COLOR_INK__600
    xalign 0.5

style kronologi_slot_filled is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size 16
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    xalign 0.5
    text_align 0.5

style kronologi_slot_empty is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size 16
    color TOKEN_PRIMITIVE_COLOR_INK__600
    xalign 0.5
    text_align 0.5

style kronologi_button is button:
    xminimum 48
    yminimum 48
    xpadding 16
    ypadding 8
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style kronologi_primary is button:
    xminimum 48
    yminimum 48
    xpadding 16
    ypadding 8
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
