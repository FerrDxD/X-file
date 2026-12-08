## Layar pesan (FR-17, M6.1; ARCHITECT 7.8). Menampilkan riwayat_pesan sebagai
## gelembung chat. Nyaman di layar kecil: viewport bisa digulir lewat mouse,
## sentuhan, dan keyboard; tombol tutup berukuran sentuh (pola M3, 64px).
##
## Sejak 2026-12-08 layar ini TIDAK lagi dibuka dari papan: ponsel membuka
## konfirmasi menyerah (`screen_konfirmasi_menyerah.rpy`) lalu jalur
## `c01_b8_menyerah`. Layar dipertahankan karena `riwayat_pesan` masih dipakai
## prolog dan indikator panggilan; tidak ada pemanggil lain.

##
## Semua teks yang berasal dari data konten (pengirim, isi pesan) tampil dengan
## substitute False lewat nama_tampil() — tanpa interpolasi aktif (temuan
## tinjauan M6; konsisten dengan pola bukti M3).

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

                            text label_percakapan(jenis, pengirim) substitute False:
                                style "pesan_pengirim"

                            text teks substitute False:
                                style "pesan_isi"

            textbutton _("Tutup"):
                style "survei_tombol"
                action Return()


## Indikator selama panggilan: hanya teks, tanpa sprite koordinator (AGENTS 7.1).
screen panggilan(pengirim="koordinator"):
    zorder 100

    ## Garis tepi (perbaikan 2026-12-07): isi #1E2128 sama dengan latar adegan
    ## b2/b3/b6 yang memakai INK__800 = #1E2128 (1.00:1), jadi indikator ini
    ## hilang di adegan-adegan itu. Pola sama dengan dialog_garis di screens.rpy.
    frame:
        style "panggilan_garis"

        frame:
            style "panggilan_frame"

            text label_percakapan("telepon", pengirim) substitute False:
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

style panggilan_garis is frame:
    background TOKEN_PRIMITIVE_COLOR_INK__400
    padding (1, 1, 1, 1)
    xalign 0.5
    yalign 0.0
    yoffset 64

style panggilan_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

style panggilan_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
