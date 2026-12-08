## Layar berkas kasus (FR-06, M3.3). Menampilkan bukti yang sudah ditemukan saja,
## lewat daftar_berkas() dari core/evidence.rpy. Kesaksian ikut sebagai bukti.
##
## Desain ulang (2026-12-08): dari "kotak gelap + daftar teks" menjadi lembar
## arsip dossier yang sudah dipakai screen_peringatan dan screen_papan — kertas
## di atas meja tinta (aturan Paper-over-Ink, DESIGN.md), tab lembaga di atas
## lembar, dan tiap bukti sebagai kartu arsip dalam grid dua kolom. Hanya tata
## letak dan komposisi yang berubah; sumber data (daftar_berkas) dan protokol
## Return() persis seperti sebelumnya. Semua warna/ukuran dari game/ui/tokens.rpy
## (aturan M1.5); tanpa aset, bayangan, dan gradien (DESIGN.md).
##
## Tab arsip: lapis luar bergaris (paper-border), lapis dalam kertas — pola
## bingkai tanpa aset yang sama dengan dialog_garis (screens.rpy). Lebar tab
## menyempit 48px per sisi dari lembar, mengikuti left-6/right-6 pada
## peringatan.html.
define BERKAS_LEBAR_LEMBAR = 1600
define BERKAS_GARIS_TEPI = 2
define BERKAS_LEBAR_TAB = BERKAS_LEBAR_LEMBAR - 96

screen berkas():

    modal True

    frame:
        style "berkas_meja"

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 0

            ## Tab arsip yang "menonjol" di atas lembar: lapis luar bergaris,
            ## lapis dalam kertas (pola bingkai tanpa aset).
            frame:
                style "berkas_tab_garis"

                frame:
                    style "berkas_tab_kertas"

            ## Lembar: lapis luar bergaris kertas, lapis dalam kertas.
            frame:
                style "berkas_lembar_garis"

                frame:
                    style "berkas_lembar_kertas"

                    vbox:
                        xfill True
                        yfill True
                        spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                        ## Kepala lembar: label lembaga + judul + jumlah bukti.
                        vbox:
                            xfill True
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                            text "INVESTIGASI HAL MISTIS (IHM)":
                                style "berkas_label_lembaga"

                            text _("Berkas Kasus"):
                                style "berkas_judul"

                        ## Kepala lembar menampilkan jumlah bukti yang sudah
                        ## masuk, supaya layar kosong tidak tampak seperti
                        ## layar rusak (pola stempel progres di papan).
                        $ jumlah_bukti = len(daftar_berkas())

                        text _("[jumlah_bukti] butir tercatat"):
                            style "berkas_subjudul"

                        if not daftar_berkas():

                            ## Lembar kosong: kartu arsip kosong, bukan teks
                            ## telanjang. Tetap menjelaskan apa langkah berikut.
                            frame:
                                style "berkas_kosong"

                                text _("Belum ada bukti yang ditemukan. Selidiki tiap lokasi, lalu bukti yang kamu temukan akan tercatat di sini."):
                                    style "berkas_kosong_isi"

                        else:

                            ## Grid dua kolom kartu bukti; bisa digulir mouse,
                            ## sentuhan, dan papan tik.
                            vpgrid:
                                cols 2
                                yfill True
                                scrollbars "vertical"
                                mousewheel True
                                draggable True
                                arrowkeys True
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                                for bid, bukti in daftar_berkas():

                                    button:
                                        style "berkas_kartu"
                                        tooltip bukti["deskripsi"]

                                        frame:
                                            style "berkas_kartu_isi"

                                            vbox:
                                                xfill True
                                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                                text bukti["judul"] substitute False:
                                                    style "berkas_kartu_judul"

                                                text bukti["deskripsi"] substitute False:
                                                    style "berkas_kartu_isi_teks"

                        ## Tutup = satu-satunya aksi; memakai tombol aksen amber
                        ## agar jelas itu jalan keluar dari lembar.
                        textbutton _("Tutup Berkas"):
                            style "berkas_tutup"
                            action Return()


## Gaya #######################################################################

## Meja tinta di belakang lembar; kertas selalu di atas tinta (DESIGN.md).
style berkas_meja is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

## Tab arsip: lapis luar bergaris paper-border, lapis dalam kertas — pola
## bingkai tanpa aset yang sama dengan dialog_garis (screens.rpy).
## Tinggi lembar (800) adalah nilai geometri tanpa padanan token hari ini —
## ditandai, mengikuti pola PERINGATAN_LEBAR_KARTU (screen_peringatan.rpy).
define BERKAS_TINGGI_LEMBAR = 800

style berkas_tab_garis is frame:
    background TOKEN_COMPONENT_DOSSIER_CARD_BORDER
    padding (BERKAS_GARIS_TEPI, BERKAS_GARIS_TEPI, BERKAS_GARIS_TEPI, BERKAS_GARIS_TEPI)
    xsize BERKAS_LEBAR_TAB

style berkas_tab_kertas is frame:
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BG)
    xfill True
    yfill True

## Lapis luar lembar: warna garis tepi kertas (ketebalan BERKAS_GARIS_TEPI).
style berkas_lembar_garis is frame:
    background TOKEN_COMPONENT_DOSSIER_CARD_BORDER
    padding (BERKAS_GARIS_TEPI, BERKAS_GARIS_TEPI, BERKAS_GARIS_TEPI, BERKAS_GARIS_TEPI)
    xsize BERKAS_LEBAR_LEMBAR
    ysize BERKAS_TINGGI_LEMBAR

## Lapis dalam lembar: kertas berkas kasus. Padding section/page agar isi tidak
## menempel ke garis lipatan.
style berkas_lembar_kertas is frame:
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BG)
    xpadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    xfill True
    yfill True

style berkas_label_lembaga is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    ## Cetak tinta di kertas (ink-900, ~16:1), bukan amber-700 (~4.3:1 di bawah
    ## ambang teks kecil). Peran aksen amber diserahkan ke garis hover kartu
    ## (One Accent Rule, DESIGN.md).
    color TOKEN_PRIMITIVE_COLOR_PAPER__900
    kerning 2.0

style berkas_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG

style berkas_subjudul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Kartu bukti: lembar kertas terangkat di atas lembar induk (tanpa bayangan,
## kedalaman dari lapisan warna). Keadaan dibawa garis tepi: diam paper-border,
## kena kursor amber-700 — konsisten dengan kronologi_card.
style berkas_kartu is button:
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    padding (BERKAS_GARIS_TEPI, BERKAS_GARIS_TEPI, BERKAS_GARIS_TEPI, BERKAS_GARIS_TEPI)
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_COMFORTABLE[:-2])

## Isi kartu tetap paper-elevated di semua keadaan supaya teks tidak pernah
## duduk di atas warna terang saat disorot (pelajaran kronologi_card_kertas).
style berkas_kartu_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True
    yfill True

style berkas_kartu_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    bold True
    color TOKEN_COMPONENT_DOSSIER_CARD_FG

style berkas_kartu_isi_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    line_leading 4

## Lembar kosong: kertas terangkat dengan teks penjelasan, bukan teks telanjang.
style berkas_kosong is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    xfill True

style berkas_kosong_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    line_leading 6

## Tombol tutup: aksen amber (component.button), tinggi target sentuh 48px.
style berkas_tutup is button:
    background Solid(TOKEN_COMPONENT_BUTTON_BG)
    hover_background Solid(TOKEN_COMPONENT_BUTTON_HOVER_BG)
    yminimum int(TOKEN_COMPONENT_BUTTON_MIN_HEIGHT[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xalign 1.0

style berkas_tutup_text is button_text:
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
