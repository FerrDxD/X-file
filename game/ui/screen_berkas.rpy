## Layar berkas kasus (FR-06, M3.3). Menampilkan bukti yang sudah ditemukan saja,
## lewat daftar_berkas() dari core/evidence.rpy. Kesaksian ikut sebagai bukti.
## Kontrak mekanik TIDAK berubah: `call screen berkas`, `Tutup` memanggil
## `Return()`.
##
## Visual dirapikan 2026-12-18 mengikuti layar kronologi (arah "kertas arsip"):
## lembar kertas `paper` berbingkai `paper-border` di atas latar `background`
## (Paper-over-Ink, DESIGN.md), panel `paper_elevated` berbingkai, kartu bukti
## `paper` berbingkai, amber700 hanya untuk aksen (eyebrow, penghitung, judul
## bukti, tombol Tutup). Tanpa aset, shadow, gradien. Font dossier + UI saja.
##
## Tata letak 1920x1080: sheet penuh dengan padding halaman, header (judul +
## penghitung jumlah bukti), panel "DAFTAR BUKTI" berisi daftar bukti yang bisa
## digulir, lalu footer (Tutup kanan). Angka tanpa padanan token ditandai di
## komentarnya (pola M1.5).

screen berkas():

    modal True

    $ daftar = daftar_berkas()

    frame:
        style "berkas_latar"

        frame:
            style "berkas_lembar_garis"

            frame:
                style "berkas_lembar"

                vbox:
                    xfill True
                    yalign 0.5
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    ## Header: judul kiri, penghitung bukti kanan.
                    fixed:
                        xfill True
                        ysize 140

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text _("RUANG ARSIP — BERKAS KASUS"):
                                style "berkas_eyebrow"

                            text _("Berkas Kasus"):
                                style "berkas_title"

                            text _("Semua bukti yang sudah kamu temukan, tersimpan di satu berkas."):
                                style "berkas_help"

                        frame:
                            style "berkas_hitung_garis"
                            xalign 1.0
                            yalign 0.5

                            frame:
                                style "berkas_hitung"

                                text ("%d bukti" % len(daftar)):
                                    style "berkas_hitung_text"

                    ## Panel daftar bukti: garis luar paper-border + isi
                    ## paper-elevated. Tinggi 660 = 912 isi lembar - 140 header
                    ## - 32 jarak - 32 jarak - 48 footer.
                    frame:
                        style "berkas_daftar_garis"
                        ysize 660

                        frame:
                            style "berkas_daftar_panel"

                            vbox:
                                xfill True
                                yfill True
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                fixed:
                                    xfill True
                                    ysize int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])

                                    text _("DAFTAR BUKTI"):
                                        style "berkas_daftar_label"
                                        xalign 0.0
                                        yalign 0.5

                                    if daftar:
                                        text _("Gulir untuk membaca semua bukti."):
                                            style "berkas_daftar_hitung"
                                            xalign 1.0
                                            yalign 0.5

                                if not daftar:
                                    vbox:
                                        xalign 0.5
                                        yalign 0.5
                                        spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                        text _("Belum ada bukti yang ditemukan."):
                                            style "berkas_kosong_judul"
                                            xalign 0.5

                                        text _("Temukan bukti di lokasi, lalu buka berkas ini lagi."):
                                            style "berkas_kosong_isi"
                                            xalign 0.5
                                else:
                                    viewport:
                                        yfill True
                                        xfill True
                                        scrollbars "vertical"
                                        mousewheel True
                                        draggable True
                                        arrowkeys True

                                        vbox:
                                            xfill True
                                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                            for nomor, (bid, bukti) in enumerate(daftar, 1):
                                                ## Kartu bukti: garis luar
                                                ## paper-border, isi paper
                                                ## (menyatu dengan lembar, bukan
                                                ## panel). Nomor 36px hanya
                                                ## penanda, bukan target sentuh.
                                                frame:
                                                    style "berkas_bukti_garis"

                                                    frame:
                                                        style "berkas_bukti_isi"

                                                        hbox:
                                                            spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])

                                                            frame:
                                                                style "berkas_bukti_nomor"

                                                                text ("%d" % nomor):
                                                                    style "berkas_bukti_nomor_angka"

                                                            vbox:
                                                                xfill True
                                                                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                                                text bukti["judul"] substitute False:
                                                                    style "berkas_judul_bukti"

                                                                text bukti["deskripsi"] substitute False:
                                                                    style "berkas_isi"

                    ## Footer: aksi utama di kanan.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        textbutton _("Tutup"):
                            style "berkas_primary"
                            xalign 1.0
                            yalign 0.5
                            action Return()


## Latar penuh: tinta `background` dengan padding halaman, lembar kertas di
## dalamnya. Lembar memakai dua lapis (luar paper-border, dalam paper) supaya
## tepinya terbaca tanpa shadow.
style berkas_latar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style berkas_lembar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xfill True
    yfill True

style berkas_lembar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))
    xfill True
    yfill True

style berkas_eyebrow is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label menu utama; belum ada token tracking.
    kerning 2.0

style berkas_title is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style berkas_help is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Penghitung jumlah bukti: angka mono 34px di kotak kertas terangkat.
style berkas_hitung_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)

style berkas_hitung is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])

style berkas_hitung_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

## Panel "DAFTAR BUKTI": garis luar paper-border + isi paper-elevated.
style berkas_daftar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style berkas_daftar_panel is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True
    yfill True

style berkas_daftar_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style berkas_daftar_hitung is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Kartu bukti: garis luar paper-border, isi paper (menyatu dengan lembar).
style berkas_bukti_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style berkas_bukti_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True

## Nomor kartu: kotak 36px (di bawah target sentuh karena hanya penanda).
## Bidang paper-border dengan angka tinta; bukan aksen amber.
style berkas_bukti_nomor is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    xminimum 36
    yminimum 36

style berkas_bukti_nomor_angka is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    xalign 0.5
    yalign 0.5

style berkas_judul_bukti is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style berkas_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    ## Jarak baris 4px; belum ada token line-height yang dipakai di sini.
    line_spacing 4

## Keadaan kosong di tengah panel.
style berkas_kosong_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    text_align 0.5

style berkas_kosong_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    text_align 0.5

## Tombol utama `Tutup`: amber700 dengan teks putih (7.0:1), hover amber500
## dengan teks ink950 - satu-satunya bidang amber besar di layar.
style berkas_primary is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)

style berkas_primary_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_FOREGROUND
