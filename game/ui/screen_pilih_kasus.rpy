## Layar pilih kasus (spec kasus 2 §15.4). Muncul dari `label start` hanya
## bila semua kasus sudah selesai (kasus_berikutnya() == None). Pemain memilih
## kasus untuk dimainkan ulang lewat Return(id_kasus), atau Return(None) untuk
## kembali ke menu utama.
##
## Tampilan mengikuti arah "kertas arsip" (DESIGN.md): latar `background`,
## lembar `paper` berbingkai `paper-border`, teks tinta, amber700 hanya untuk
## eyebrow dan tombol fokus. Semua warna/ukuran dari token generated.

init python:
    ## Daftar kasus yang bisa dipilih ulang. Tambah entri di sini saat kasus
    ## baru tersedia.
    PILIH_KASUS_DAFTAR = [
        ("c01", "Kasus 1 — Hotel Jakarta Barat"),
        ("c02", "Kasus 2 — Kuyang di Kampung Banten"),
    ]


screen pilih_kasus():

    modal True
    tag menu
    zorder 100

    $ kasus_terbuka = persistent.endings or set()

    add Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)

    frame:
        style "pilih_kasus_garis"

        frame:
            style "pilih_kasus_isi"

            vbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                xfill True

                vbox:
                    spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])
                    xfill True

                    text _("RUANG ARSIP — PILIH KASUS"):
                        style "pilih_kasus_eyebrow"

                    text _("Semua kasus terselesaikan."):
                        style "pilih_kasus_judul"

                    text _("Pilih kasus untuk dimainkan ulang:"):
                        style "pilih_kasus_petunjuk"

                vbox:
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                    xfill True

                    for kasus_id, judul_kasus in PILIH_KASUS_DAFTAR:
                        $ total_ending = len([e for e in ENDINGS if e.startswith(kasus_id + "_")])
                        $ ending_tercapai = len([e for e in kasus_terbuka if e.startswith(kasus_id + "_")])
                        button:
                            style "pilih_kasus_tombol"
                            action Return(kasus_id)
                            xfill True

                            frame:
                                style "pilih_kasus_tombol_isi"

                                fixed:
                                    xfill True
                                    ysize int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                    text judul_kasus:
                                        style "pilih_kasus_tombol_judul"
                                        xalign 0.0
                                        yalign 0.5

                                    text ("%d / %d ending" % (ending_tercapai, total_ending)):
                                        style "pilih_kasus_tombol_hitung"
                                        xalign 1.0
                                        yalign 0.5

                hbox:
                    xalign 1.0

                    textbutton _("Kembali ke Menu"):
                        style "pilih_kasus_kembali"
                        action Return(None)


## Kartu lembar arsip dua lapis (luar paper-border, dalam paper).
style pilih_kasus_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xalign 0.5
    yalign 0.5

style pilih_kasus_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))
    xsize 900

style pilih_kasus_eyebrow is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label menu utama; belum ada token tracking.
    kerning 2.0

style pilih_kasus_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style pilih_kasus_petunjuk is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Tombol pilihan kasus: kartu kertas berbingkai paper-border, hover garis
## amber700. Isi selalu paper_elevated supaya teks tetap tinta di atas kertas.
style pilih_kasus_tombol is button:
    xfill True
    padding (2, 2, 2, 2)
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)

style pilih_kasus_tombol_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True

style pilih_kasus_tombol_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style pilih_kasus_tombol_hitung is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Tombol kembali: tombol sekunder di atas kertas (pola kronologi_button).
style pilih_kasus_kembali is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)

style pilih_kasus_kembali_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_PRIMITIVE_COLOR_PAPER__50
