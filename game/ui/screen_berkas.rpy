## Layar berkas kasus (FR-06, M3.3). Menampilkan bukti yang sudah ditemukan saja,
## lewat daftar_berkas() dari core/evidence.rpy. Kesaksian ikut sebagai bukti.

screen berkas():

    modal True

    frame:
        style "berkas_frame"

        vbox:
            spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
            xfill True
            yfill True

            text _("Berkas Kasus"):
                style "berkas_judul"

            if not daftar_berkas():

                text _("Belum ada bukti yang ditemukan."):
                    style "berkas_isi"

            viewport:
                yfill True
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    for bid, bukti in daftar_berkas():

                        vbox:
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                            text bukti["judul"] substitute False:
                                style "berkas_judul_bukti"

                            text bukti["deskripsi"] substitute False:
                                style "berkas_isi"

            textbutton _("Tutup"):
                style "survei_tombol"
                action Return()


style berkas_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style berkas_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG

style berkas_judul_bukti is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PRIMARY

style berkas_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
