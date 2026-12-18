## Layar laporan kasus (FR-12, M8.2; ARCHITECT 7.10). Tampilan saja (R3):
## membaca laporan_terakhir yang disiapkan selesaikan_kasus(). Tidak ada
## perhitungan ending di sini. Konten memanggilnya setelah penyelesaian:
##     call screen laporan
## lalu mengirim pesan penutup koordinator lewat `$ telepon(...)`.
##
## Kontrak mekanik TIDAK berubah: `call screen laporan`, `Tutup` memanggil
## `Return()`. Layar tidak mengubah state dan tidak menghitung ulang ending.
##
## Semua teks dari data konten (judul ending, teks laporan, temuan) tampil
## dengan substitute False — tanpa interpolasi aktif (pola M3/M6).
## Viewport temuan dan hasil bisa digulir mouse/sentuh/keyboard untuk laporan
## panjang.
##
## Visual dirapikan 2026-12-18 mengikuti arah "kertas arsip" (layar kronologi,
## berkas, papan): lembar `paper` berbingkai `paper-border` di atas latar
## `background` (Paper-over-Ink, DESIGN.md), panel `paper_elevated` berbingkai,
## kartu temuan `paper` berbingkai, amber700 hanya untuk aksen (eyebrow,
## penghitung, nomor/judul temuan, judul hasil, tombol Tutup). Tanpa aset,
## shadow, gradien. Font dossier + UI saja.
##
## Tata letak 1920x1080: sheet penuh dengan padding halaman, header 140px
## (judul + penghitung temuan), isi 660px dua kolom (kiri 1160: panel "TEMUAN"
## berisi kartu bernomor yang bisa digulir; kanan 568: panel "KEPUTUSAN &
## HASIL" berisi keputusan, judul ending, teks laporan, dan alasan), footer 48px
## (Tutup di kanan). Angka tanpa padanan token ditandai di komentarnya (pola
## M1.5).

screen laporan():
    modal True

    $ jumlah_temuan = len(laporan_terakhir["temuan"]) if laporan_terakhir is not None else 0

    frame:
        style "laporan_latar"

        frame:
            style "laporan_lembar_garis"

            frame:
                style "laporan_lembar"

                vbox:
                    xfill True
                    yalign 0.5
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    ## Header: judul kiri, penghitung temuan kanan.
                    fixed:
                        xfill True
                        ysize 140

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text _("RUANG ARSIP — LAPORAN KASUS"):
                                style "laporan_eyebrow"

                            text _("Laporan Kasus"):
                                style "laporan_judul"

                            text _("Ringkasan temuan, keputusan, dan hasil penyelesaian kasus."):
                                style "laporan_petunjuk"

                        frame:
                            style "laporan_hitung_garis"
                            xalign 1.0
                            yalign 0.5

                            frame:
                                style "laporan_hitung"

                                text ("%d temuan" % jumlah_temuan):
                                    style "laporan_hitung_text"

                    ## Isi 660px = 912 isi lembar - 140 header - 32 jarak -
                    ## 32 jarak - 48 footer.
                    if laporan_terakhir is None:
                        frame:
                            style "laporan_panel_garis"
                            ysize 660

                            frame:
                                style "laporan_panel_isi"

                                vbox:
                                    xalign 0.5
                                    yalign 0.5
                                    spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                    text _("Belum ada laporan kasus."):
                                        style "laporan_kosong_judul"
                                        xalign 0.5

                                    text _("Selesaikan kasus untuk membuka laporan."):
                                        style "laporan_kosong_isi"
                                        xalign 0.5
                    else:
                        hbox:
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                            xfill True
                            yfill True

                            ## Kolom kiri: temuan, kartu bernomor yang bisa
                            ## digulir (pola kartu bukti di layar berkas).
                            frame:
                                style "laporan_panel_garis"
                                xsize 1160
                                ysize 660

                                frame:
                                    style "laporan_panel_isi"

                                    vbox:
                                        xfill True
                                        yfill True
                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                        fixed:
                                            xfill True
                                            ysize int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])

                                            text _("TEMUAN"):
                                                style "laporan_panel_label"
                                                xalign 0.0
                                                yalign 0.5

                                            if laporan_terakhir["temuan"]:
                                                text _("Gulir untuk membaca semua temuan."):
                                                    style "laporan_panel_ket"
                                                    xalign 1.0
                                                    yalign 0.5

                                        if not laporan_terakhir["temuan"]:
                                            vbox:
                                                xalign 0.5
                                                yalign 0.5
                                                spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                text _("Tidak ada temuan tercatat."):
                                                    style "laporan_kosong_judul"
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

                                                    for nomor, judul_temuan in enumerate(laporan_terakhir["temuan"], 1):
                                                        ## Kartu temuan: garis luar
                                                        ## paper-border, isi paper
                                                        ## (menyatu dengan lembar).
                                                        frame:
                                                            style "laporan_temuan_garis"

                                                            frame:
                                                                style "laporan_temuan_isi"

                                                                hbox:
                                                                    spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])
                                                                    yalign 0.5

                                                                    ## Nomor 36px (bukan
                                                                    ## target sentuh; hanya
                                                                    ## penanda).
                                                                    frame:
                                                                        style "laporan_temuan_nomor"

                                                                        text ("%02d" % nomor):
                                                                            style "laporan_temuan_nomor_angka"

                                                                    text judul_temuan substitute False:
                                                                        style "laporan_temuan_judul"
                                                                        yalign 0.5

                            ## Kolom kanan: keputusan dan hasil. Isi bisa panjang,
                            ## jadi ditaruh di viewport yang bisa digulir.
                            frame:
                                style "laporan_panel_garis"
                                xsize 568
                                ysize 660

                                frame:
                                    style "laporan_panel_isi"

                                    vbox:
                                        xfill True
                                        yfill True
                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                        fixed:
                                            xfill True
                                            ysize int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])

                                            text _("KEPUTUSAN & HASIL"):
                                                style "laporan_panel_label"
                                                xalign 0.0
                                                yalign 0.5

                                        viewport:
                                            yfill True
                                            xfill True
                                            scrollbars "vertical"
                                            mousewheel True
                                            draggable True
                                            arrowkeys True

                                            vbox:
                                                xfill True
                                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                                vbox:
                                                    xfill True
                                                    spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                    text _("KEPUTUSAN"):
                                                        style "laporan_panel_label"

                                                    text laporan_terakhir["label_cara"] substitute False:
                                                        style "laporan_keputusan"

                                                vbox:
                                                    xfill True
                                                    spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                    text _("HASIL"):
                                                        style "laporan_panel_label"

                                                    text laporan_terakhir["judul"] substitute False:
                                                        style "laporan_judul_akhir"

                                                    text laporan_terakhir["teks_laporan"] substitute False:
                                                        style "laporan_teks"

                                                    if laporan_terakhir.get("teks_alasan"):
                                                        ## Alasan dipisah sebagai
                                                        ## catatan berkotak supaya
                                                        ## beda dari teks laporan.
                                                        frame:
                                                            style "laporan_alasan_garis"

                                                            frame:
                                                                style "laporan_alasan_isi"

                                                                text laporan_terakhir["teks_alasan"] substitute False:
                                                                    style "laporan_alasan_teks"

                    ## Footer: aksi utama di kanan.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        textbutton _("Tutup"):
                            style "laporan_primary"
                            xalign 1.0
                            yalign 0.5
                            action Return()


## Latar penuh: tinta `background` dengan padding halaman, lembar kertas di
## dalamnya. Lembar memakai dua lapis (luar paper-border, dalam paper) supaya
## tepinya terbaca tanpa shadow.
style laporan_latar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style laporan_lembar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xfill True
    yfill True

style laporan_lembar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))
    xfill True
    yfill True

style laporan_eyebrow is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label menu utama; belum ada token tracking.
    kerning 2.0

style laporan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style laporan_petunjuk is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Penghitung jumlah temuan: angka mono 34px di kotak kertas terangkat.
style laporan_hitung_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)

style laporan_hitung is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])

style laporan_hitung_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

## Panel bersama (temuan, keputusan & hasil, keadaan kosong): garis luar
## paper-border + isi paper-elevated.
style laporan_panel_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style laporan_panel_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True
    yfill True

style laporan_panel_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style laporan_panel_ket is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Kartu temuan: garis luar paper-border, isi paper (menyatu dengan lembar).
style laporan_temuan_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style laporan_temuan_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True

## Nomor temuan: kotak 36px (bukan target sentuh; hanya penanda). Bidang
## paper-border dengan angka tinta; bukan aksen amber.
style laporan_temuan_nomor is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    xminimum 36
    yminimum 36

style laporan_temuan_nomor_angka is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    xalign 0.5
    yalign 0.5

style laporan_temuan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

## Keadaan kosong di tengah panel.
style laporan_kosong_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    text_align 0.5

style laporan_kosong_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    text_align 0.5

## Panel keputusan & hasil.
style laporan_keputusan is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style laporan_judul_akhir is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style laporan_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    ## Jarak baris 4px; belum ada token line-height yang dipakai di sini.
    line_spacing 4

## Catatan alasan: garis luar paper-border, isi paper.
style laporan_alasan_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style laporan_alasan_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True

style laporan_alasan_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    line_spacing 4

## Tombol utama `Tutup`: amber700 dengan teks putih (7.0:1), hover amber500
## dengan teks ink950 - satu-satunya bidang amber besar di layar.
style laporan_primary is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)

style laporan_primary_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_FOREGROUND
