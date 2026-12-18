## Layar peringatan konten (FR-01, task M1.3).
##
## Semua warna dan ukuran di berkas ini dibaca dari game/ui/tokens.rpy — hasil
## tools/gen_tokens.py dari design-token.json. Tidak ada nilai warna/ukuran yang
## ditulis langsung (aturan M1.5 di MILESTONES.md). Angka yang TIDAK punya padanan
## token ditandai di komentar masing-masing, bukan dirahasiakan.
##
## Peringatan ini tidak boleh dihapus atau dilemahkan (AGENTS.md bagian 7.2,
## PRD bagian 10). Semua teks peringatan dan kedua aksi tombol TIDAK berubah:
## `Keluar` memanggil MainMenu() (bukan Quit(); di build web Quit() bisa tidak
## berfungsi, ARCHITECT bagian 3), `Saya Mengerti & Lanjutkan` memanggil
## Return(). Interaksi pemain di layar ini sekaligus menjadi interaksi pertama
## yang membuat audio bisa berbunyi di build web (ARCHITECT bagian 3).
## Pola pemanggilan: ARCHITECT bagian 7.9.
##
## Visual dirapikan 2026-12-18 mengikuti arah "kertas arsip" (layar kronologi,
## berkas, papan, laporan): lembar `paper` berbingkai `paper-border` di atas
## latar `background` (Paper-over-Ink, DESIGN.md), header 140px (label lembaga,
## judul, dan lencana 17+ crimson STAMP di kanan), panel isi `paper_elevated`
## berbingkai 2px berisi tiga butir peringatan sebagai kartu `paper`
## berbingkai, lalu footer 48px (`Keluar` sekunder di kiri, `Saya Mengerti &
## Lanjutkan` amber di kanan). Tanpa aset, shadow, gradien. Font dossier + UI.
##
## Catatan teknis: token berbentuk string ("48px") sementara sebagian properti
## Ren'Py butuh angka, jadi dipakai int(TOKEN_...[:-2]). Ekspresi ini dievaluasi
## saat layar/gaya dipakai, bukan saat berkas ini di-init — itu penting karena
## berkas ini diurutkan sebelum tokens.rpy pada prioritas init yang sama.
##
## Tata letak 1920x1080: sheet penuh dengan padding halaman, header 140px,
## panel isi 660px = 912 isi lembar - 140 header - 32 jarak - 32 jarak - 48
## footer, lalu footer 48px.

screen peringatan_konten():

    frame:
        style "peringatan_latar"

        frame:
            style "peringatan_lembar_garis"

            frame:
                style "peringatan_lembar"

                vbox:
                    xfill True
                    yalign 0.5
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    ## Header: label lembaga + judul di kiri, lencana 17+ di
                    ## kanan.
                    fixed:
                        xfill True
                        ysize 140

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text "INVESTIGASI HAL MISTIS (IHM)":
                                style "peringatan_label"

                            text "PERINGATAN KONTEN — KLASIFIKASI 17+":
                                style "peringatan_judul"

                        ## Lencana 17+: stempel crimson STAMP dengan teks putih.
                        frame:
                            style "peringatan_lencana"
                            xalign 1.0
                            yalign 0.5

                            text "17+":
                                style "peringatan_lencana_teks"

                    ## Panel isi: garis luar paper-border + isi paper-elevated.
                    ## Isi diletakkan di tengah vertikal panel 660px.
                    frame:
                        style "peringatan_panel_garis"
                        ysize 660

                        frame:
                            style "peringatan_panel_isi"

                            vbox:
                                xfill True
                                yalign 0.5
                                spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                                ## Isi peringatan (teks tidak berubah).
                                text "Berkas kasus dalam permainan ini memuat tema dewasa yang bersifat sensitif, meliputi:":
                                    style "peringatan_isi"

                                ## Tiga butir peringatan sebagai kartu kertas
                                ## berbingkai (pola kartu bukti/temuan).
                                vbox:
                                    xfill True
                                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                                    frame:
                                        style "peringatan_butir_garis"

                                        frame:
                                            style "peringatan_butir_isi"

                                            text "•  Horor psikologis dan gangguan supranormal.":
                                                style "peringatan_isi"

                                    frame:
                                        style "peringatan_butir_garis"

                                        frame:
                                            style "peringatan_butir_isi"

                                            text "•  Kematian, pembunuhan, serta kekerasan seksual yang disiratkan dalam narasi dan arsip penyelidikan.":
                                                style "peringatan_isi"

                                    frame:
                                        style "peringatan_butir_garis"

                                        frame:
                                            style "peringatan_butir_isi"

                                            text "•  Efek visual (lampu berkedip, getar layar) dan suara mendadak.":
                                                style "peringatan_isi"

                                text "Seluruh tokoh, lokasi, dan kejadian adalah fiksi. Disarankan menggunakan penyuara telinga (earphone/headphone) untuk pengalaman terbaik.":
                                    style "peringatan_catatan"

                    ## Footer: Keluar (sekunder kertas) di kiri, Lanjutkan
                    ## (utama amber) di kanan.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        textbutton _("Keluar"):
                            action MainMenu()
                            style "peringatan_tombol_keluar"
                            xalign 0.0
                            yalign 0.5

                            # Keluar = kembali ke menu utama, bukan menghentikan
                            # proses. Di build web Quit() bisa tidak berfungsi
                            # (ARCHITECT bagian 3), sementara PRD bagian 10 hanya
                            # meminta "pilihan untuk keluar".

                        textbutton _("Saya Mengerti & Lanjutkan"):
                            action Return()
                            style "peringatan_tombol_lanjut"
                            xalign 1.0
                            yalign 0.5


## Gaya #######################################################################

## Latar penuh: tinta `background` dengan padding halaman, lembar kertas di
## dalamnya. Lembar memakai dua lapis (luar paper-border, dalam paper) supaya
## tepinya terbaca tanpa shadow.
style peringatan_latar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style peringatan_lembar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xfill True
    yfill True

style peringatan_lembar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))
    xfill True
    yfill True

style peringatan_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label layar kertas arsip lain; belum ada token
    ## tracking.
    kerning 2.0

style peringatan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

## Lencana 17+: blok STAMP crimson dengan teks putih. Ukuran mengikuti isi +
## padding; bukan target sentuh (hanya penanda).
style peringatan_lencana is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_STAMP)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])

style peringatan_lencana_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    text_align 0.5

## Panel isi: garis luar paper-border + isi paper-elevated.
style peringatan_panel_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style peringatan_panel_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    xfill True
    yfill True

## Kartu butir peringatan: garis luar paper-border, isi paper (menyatu dengan
## lembar).
style peringatan_butir_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style peringatan_butir_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True

style peringatan_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    text_align 0.0
    line_leading 6

## Catatan miring di bawah daftar (italic; sifat font, bukan aset).
style peringatan_catatan is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    italic True
    text_align 0.0
    line_leading 6

## Tombol sekunder `Keluar` di atas kertas: bidang paper-border, hover tinta
## ink600 dengan teks paper-50 (pola tombol sekunder layar lain).
style peringatan_tombol_keluar is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)

style peringatan_tombol_keluar_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_PRIMITIVE_COLOR_PAPER__50

## Tombol utama `Saya Mengerti & Lanjutkan`: amber700 dengan teks putih (7.0:1),
## hover amber500 dengan teks ink950 - satu-satunya bidang amber besar di layar.
style peringatan_tombol_lanjut is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)

style peringatan_tombol_lanjut_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_FOREGROUND
