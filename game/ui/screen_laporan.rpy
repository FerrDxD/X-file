## Layar laporan kasus (FR-12, M8.2; ARCHITECT 7.10). Tampilan saja (R3):
## membaca laporan_terakhir yang disiapkan selesaikan_kasus(). Tidak ada
## perhitungan ending di sini. Konten memanggilnya setelah penyelesaian:
##     call screen laporan
## lalu mengirim pesan penutup koordinator lewat `$ telepon(...)`.
##
## Desain ulang (2026-12-08): dari "kotak gelap + daftar teks" menjadi lembar
## arsip resmi IHM — kertas di atas meja tinta (aturan Paper-over-Ink), tab
## lembaga, dan tiap bagian (Temuan / Keputusan / Hasil) diberi kepala bagian
## sendiri sehingga laporan terbaca seperti dokumen, bukan tumpukan baris.
## Sumber data (laporan_terakhir), substitute False, dan protokol Return()
## persis seperti sebelumnya. Semua warna/ukuran dari game/ui/tokens.rpy (M1.5);
## tanpa aset, bayangan, gradien.
##
## Semua teks dari data konten (judul ending, teks laporan, temuan) tampil
## dengan substitute False — tanpa interpolasi aktif (pola M3/M6).
## Viewport bisa digulir mouse/sentuh/keyboard untuk laporan panjang.

## Lebar lembar dan tab arsip. Geometri tanpa padanan token hari ini — ditandai,
## mengikuti pola PERINGATAN_LEBAR_KARTU (screen_peringatan.rpy).
define LAPORAN_LEBAR_LEMBAR = 1600
define LAPORAN_GARIS_TEPI = 2
define LAPORAN_LEBAR_TAB = LAPORAN_LEBAR_LEMBAR - 96
define LAPORAN_TINGGI_LEMBAR = 800

screen laporan():
    modal True

    frame:
        style "laporan_meja"

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 0

            ## Tab arsip yang "menonjol" di atas lembar.
            frame:
                style "laporan_tab_garis"

                frame:
                    style "laporan_tab_kertas"

            ## Lembar: lapis luar bergaris kertas, lapis dalam kertas.
            frame:
                style "laporan_lembar_garis"

                frame:
                    style "laporan_lembar_kertas"

                    vbox:
                        xfill True
                        yfill True
                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                        ## Kepala lembar.
                        vbox:
                            xfill True
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                            text "INVESTIGASI HAL MISTIS (IHM)":
                                style "laporan_label_lembaga"

                            text _("Laporan Kasus"):
                                style "laporan_judul"

                        if laporan_terakhir is None:

                            frame:
                                style "laporan_kosong"

                                text _("Belum ada laporan kasus."):
                                    style "laporan_kosong_isi"

                        else:

                            ## Judul ending (hasil penyelidikan) sebagai subjudul.
                            text laporan_terakhir["judul"] substitute False:
                                style "laporan_subjudul"

                            viewport:
                                yfill True
                                scrollbars "vertical"
                                mousewheel True
                                draggable True
                                arrowkeys True

                                vbox:
                                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
                                    xfill True

                                    ## Bagian Temuan: daftar butir atau keterangan
                                    ## kosong.
                                    vbox:
                                        xfill True
                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                                        label _("TEMUAN"):
                                            style "laporan_label"

                                        if laporan_terakhir["temuan"]:
                                            for judul in laporan_terakhir["temuan"]:
                                                text ("• " + judul) substitute False:
                                                    style "laporan_isi"
                                        else:
                                            text _("Tidak ada temuan tercatat."):
                                                style "laporan_isi"

                                    ## Bagian Keputusan.
                                    vbox:
                                        xfill True
                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                                        label _("KEPUTUSAN"):
                                            style "laporan_label"

                                        text laporan_terakhir["label_cara"] substitute False:
                                            style "laporan_isi"

                                    ## Bagian Hasil.
                                    vbox:
                                        xfill True
                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                                        label _("HASIL"):
                                            style "laporan_label"

                                        text laporan_terakhir["teks_laporan"] substitute False:
                                            style "laporan_isi"

                                        if laporan_terakhir.get("teks_alasan"):
                                            text laporan_terakhir["teks_alasan"] substitute False:
                                                style "laporan_isi"

            ## Tutup: aksen amber, satu-satunya jalan keluar dari lembar.
            textbutton _("Tutup Laporan"):
                style "laporan_tutup"
                action Return()


## Gaya #######################################################################

## Meja tinta di belakang lembar.
style laporan_meja is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

## Tab arsip: lapis luar bergaris paper-border, lapis dalam kertas.
style laporan_tab_garis is frame:
    background TOKEN_COMPONENT_DOSSIER_CARD_BORDER
    padding (LAPORAN_GARIS_TEPI, LAPORAN_GARIS_TEPI, LAPORAN_GARIS_TEPI, LAPORAN_GARIS_TEPI)
    xsize LAPORAN_LEBAR_TAB

style laporan_tab_kertas is frame:
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BG)
    xfill True
    yfill True

## Lapis luar lembar: warna garis tepi kertas.
style laporan_lembar_garis is frame:
    background TOKEN_COMPONENT_DOSSIER_CARD_BORDER
    padding (LAPORAN_GARIS_TEPI, LAPORAN_GARIS_TEPI, LAPORAN_GARIS_TEPI, LAPORAN_GARIS_TEPI)
    xsize LAPORAN_LEBAR_LEMBAR
    ysize LAPORAN_TINGGI_LEMBAR

## Lapis dalam lembar: kertas berkas kasus.
style laporan_lembar_kertas is frame:
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BG)
    xpadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    xfill True
    yfill True

style laporan_label_lembaga is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    ## Cetak tinta di kertas (ink-900), bukan amber (kontras teks kecil).
    color TOKEN_PRIMITIVE_COLOR_PAPER__900
    kerning 2.0

style laporan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG

## Judul ending: amber-700 di kertas (6.40:1, lolos ambang) sebagai satu aksen.
style laporan_subjudul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

## Kepala bagian (TEMUAN / KEPUTUSAN / HASIL).
style laporan_label is gui_label:
    xfill True

style laporan_label_text is gui_label_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 1.0

style laporan_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG
    line_leading 6

## Panel kosong.
style laporan_kosong is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    xfill True

style laporan_kosong_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Tombol tutup: aksen amber, tinggi target sentuh 48px.
style laporan_tutup is button:
    background Solid(TOKEN_COMPONENT_BUTTON_BG)
    hover_background Solid(TOKEN_COMPONENT_BUTTON_HOVER_BG)
    yminimum int(TOKEN_COMPONENT_BUTTON_MIN_HEIGHT[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xalign 1.0

style laporan_tutup_text is button_text:
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
