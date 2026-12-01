## Layar pesan (FR-17, M6.1; ARCHITECT 7.8). Menampilkan riwayat_pesan sebagai
## gelembung chat. Nyaman di layar kecil: viewport bisa digulir lewat mouse,
## sentuhan, dan keyboard; tombol tutup berukuran sentuh (M3 pola hotspot 64px).
## Tanpa gelembung berwarna khusus pengirim — pengirim ditulis sebagai label
## teks biasa dengan warna token.

screen pesan():
    modal True

    frame:
        style "pesan_frame"

        vbox:
            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
            xfill True
            yfill True

            text _("Pesan"):
                style "pesan_judul"

            if not riwayat_pesan:
                text _("Belum ada pesan."):
                    style "pesan_isi"

            viewport:
                yfill True
                scrollbars "vertical"
                mousewheel True
                draggable True
                arrowkeys True

                vbox:
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                    for jenis, pengirim, teks in riwayat_terbalik():

                        vbox:
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])
                            xfill True

                            hbox:
                                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])
                                if jenis == "telepon":
                                    text _("[pengirim!c] (panggilan)") substitute True:
                                        style "pesan_pengirim"
                                else:
                                    text _("[pengirim!c]") substitute True:
                                        style "pesan_pengirim"

                            text teks substitute False:
                                style "pesan_isi"

            textbutton _("Tutup"):
                style "survei_tombol"
                action Return()


## Indikator selama panggilan: hanya teks, tanpa sprite koordinator (AGENTS 7.1).
screen panggilan(pengirim="Koordinator"):
    zorder 100

    frame:
        style "panggilan_frame"
        text _("Panggilan — [pengirim!c]") substitute True:
            style "panggilan_teks"


style pesan_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style pesan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG

style pesan_pengirim is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PRIMARY

style pesan_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND

style panggilan_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    xalign 0.5
    yalign 0.0
    yoffset 64
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

style panggilan_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
