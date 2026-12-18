## Layar pesan (FR-17, M6.1; ARCHITECT 7.8). Menampilkan riwayat_pesan sebagai
## daftar catatan arsip. Nyaman di layar kecil: viewport bisa digulir lewat
## mouse, sentuhan, dan keyboard; tombol tutup berukuran sentuh (48px).
##
## Sejak 2026-12-08 layar ini TIDAK lagi dibuka dari papan: ponsel membuka
## konfirmasi menyerah (`screen_konfirmasi_menyerah.rpy`) lalu jalur
## `c01_b8_menyerah`. Layar dipertahankan karena `riwayat_pesan` masih dipakai
## prolog dan indikator panggilan; tidak ada pemanggil lain.
##
## Kontrak mekanik TIDAK berubah: `call screen pesan` dan `Tutup` memanggil
## `Return()`. Indikator `screen panggilan` tetap tampil selama panggilan,
## hanya teks tanpa sprite koordinator (AGENTS 7.1), dengan protokol sama.
##
## Semua teks yang berasal dari data konten (pengirim, isi pesan) tampil dengan
## substitute False lewat nama_tampil() — tanpa interpolasi aktif (temuan
## tinjauan M6; konsisten dengan pola bukti M3).
##
## Visual dirapikan 2026-12-18 mengikuti layar kronologi/berkas (arah "kertas
## arsip"): lembar `paper` berbingkai `paper-border` di atas latar `background`
## (Paper-over-Ink, DESIGN.md), panel `paper_elevated` berbingkai, catatan
## `paper` berbingkai, amber700 hanya untuk aksen (eyebrow, penghitung, label
## pengirim, tombol Tutup). Tanpa aset, shadow, gradien. Font dossier + UI saja.
##
## Tata letak 1920x1080: sheet penuh dengan padding halaman, header 140px
## (judul + penghitung catatan), panel "RIWAYAT PESAN" 660px berisi daftar yang
## bisa digulir, lalu footer 48px (Tutup di kanan). Angka tanpa padanan token
## ditandai di komentarnya (pola M1.5).

screen pesan():
    modal True

    $ daftar_pesan = riwayat_terbalik()
    $ jumlah_catatan = len(daftar_pesan)

    frame:
        style "pesan_latar"

        frame:
            style "pesan_lembar_garis"

            frame:
                style "pesan_lembar"

                vbox:
                    xfill True
                    yalign 0.5
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    ## Header: judul kiri, penghitung catatan kanan.
                    fixed:
                        xfill True
                        ysize 140

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text _("RIWAYAT KOMUNIKASI — BERKAS KASUS"):
                                style "pesan_eyebrow"

                            text _("Pesan"):
                                style "pesan_judul"

                            text _("Semua pesan dan panggilan yang tercatat selama investigasi."):
                                style "pesan_petunjuk"

                        frame:
                            style "pesan_hitung_garis"
                            xalign 1.0
                            yalign 0.5

                            frame:
                                style "pesan_hitung"

                                text ("%d catatan" % jumlah_catatan):
                                    style "pesan_hitung_text"

                    ## Panel riwayat: garis luar paper-border + isi paper-elevated.
                    ## Tinggi 660 = 912 isi lembar - 140 header - 32 jarak - 32
                    ## jarak - 48 footer.
                    frame:
                        style "pesan_daftar_garis"
                        ysize 660

                        frame:
                            style "pesan_daftar_panel"

                            vbox:
                                xfill True
                                yfill True
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                fixed:
                                    xfill True
                                    ysize int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])

                                    text _("RIWAYAT PESAN"):
                                        style "pesan_daftar_label"
                                        xalign 0.0
                                        yalign 0.5

                                    if daftar_pesan:
                                        text _("Terbaru di atas."):
                                            style "pesan_daftar_ket"
                                            xalign 1.0
                                            yalign 0.5

                                if not daftar_pesan:
                                    vbox:
                                        xalign 0.5
                                        yalign 0.5
                                        spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                        text _("Belum ada pesan."):
                                            style "pesan_kosong_judul"
                                            xalign 0.5

                                        text _("Pesan dan panggilan yang tercatat akan muncul di sini."):
                                            style "pesan_kosong_isi"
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

                                            for jenis, pengirim, teks in daftar_pesan:
                                                ## Satu catatan: garis luar paper-border,
                                                ## isi paper (menyatu dengan lembar, bukan
                                                ## panel). Label pengirim amber700, isi
                                                ## pesan tinta redup.
                                                frame:
                                                    style "pesan_catatan_garis"

                                                    frame:
                                                        style "pesan_catatan_isi"

                                                        vbox:
                                                            xfill True
                                                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                                            text label_percakapan(jenis, pengirim) substitute False:
                                                                style "pesan_pengirim"

                                                            text teks substitute False:
                                                                style "pesan_isi"

                    ## Footer: aksi utama di kanan.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        textbutton _("Tutup"):
                            style "pesan_primary"
                            xalign 1.0
                            yalign 0.5
                            action Return()


## Indikator selama panggilan: hanya teks, tanpa sprite koordinator (AGENTS 7.1).
## Dibuat sebagai slip kertas (paper-border + paper-elevated) supaya senada
## dengan layar lain; titik merah STAMP menandai panggilan yang sedang aktif.
screen panggilan(pengirim="koordinator"):
    zorder 100

    frame:
        style "panggilan_garis"

        frame:
            style "panggilan_frame"

            hbox:
                spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])
                yalign 0.5

                add Solid(TOKEN_SEMANTIC_COLOR_STAMP):
                    xysize (10, 10)
                    yalign 0.5

                text label_percakapan("telepon", pengirim) substitute False:
                    style "panggilan_teks"


## Latar penuh: tinta `background` dengan padding halaman, lembar kertas di
## dalamnya. Lembar memakai dua lapis (luar paper-border, dalam paper) supaya
## tepinya terbaca tanpa shadow.
style pesan_latar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style pesan_lembar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xfill True
    yfill True

style pesan_lembar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))
    xfill True
    yfill True

style pesan_eyebrow is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label menu utama; belum ada token tracking.
    kerning 2.0

style pesan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style pesan_petunjuk is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Penghitung jumlah catatan: angka mono 34px di kotak kertas terangkat.
style pesan_hitung_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)

style pesan_hitung is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])

style pesan_hitung_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

## Panel "RIWAYAT PESAN": garis luar paper-border + isi paper-elevated.
style pesan_daftar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style pesan_daftar_panel is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True
    yfill True

style pesan_daftar_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style pesan_daftar_ket is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Keadaan kosong di tengah panel.
style pesan_kosong_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    text_align 0.5

style pesan_kosong_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    text_align 0.5

## Kartu catatan: garis luar paper-border, isi paper (menyatu dengan lembar).
style pesan_catatan_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style pesan_catatan_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True

style pesan_pengirim is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style pesan_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    ## Jarak baris 4px; belum ada token line-height yang dipakai di sini.
    line_spacing 4

## Tombol utama `Tutup`: amber700 dengan teks putih (7.0:1), hover amber500
## dengan teks ink950 - satu-satunya bidang amber besar di layar.
style pesan_primary is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)

style pesan_primary_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_FOREGROUND

## Indikator panggilan: slip kertas di tengah atas, garis luar paper-border,
## isi paper-elevated, teks dossier tinta.
style panggilan_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xalign 0.5
    yalign 0.0
    yoffset 64

style panggilan_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

style panggilan_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
