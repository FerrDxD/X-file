## Konfirmasi menghentikan kasus dari ponsel di papan (permintaan pemilik
## 2026-12-08). Ponsel adalah tombol besar di layar sentuh; tanpa konfirmasi
## satu salah tekan langsung mengakhiri permainan. Layar ini hanya tampilan:
## Return(True) = lanjut ke label menyerah kasus, Return(False) = batal.
##
## Kontrak mekanik TIDAK berubah: `call screen konfirmasi_menyerah`, `Batal`
## memanggil `Return(False)`, `Laporkan` memanggil `Return(True)`. Tidak ada
## state yang diubah dan tidak ada teks baru.
##
## Visual dirapikan 2026-12-18 mengikuti arah "kertas arsip" (layar kronologi,
## berkas, papan): kartu dossier kertas `paper` berbingkai `paper-border` di
## atas latar `background` (Paper-over-Ink, DESIGN.md), amber700 hanya untuk
## eyebrow, tombol berbahaya tetap merah STAMP dengan teks putih. Tanpa aset,
## shadow, gradien. Font dossier + UI saja.

screen konfirmasi_menyerah():
    modal True

    add Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)

    frame:
        style "konfirmasi_menyerah_garis"

        frame:
            style "konfirmasi_menyerah_isi"

            vbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                xsize 760

                vbox:
                    spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])
                    xfill True

                    text _("KONFIRMASI — HENTIKAN KASUS"):
                        style "konfirmasi_menyerah_eyebrow"

                    text _("Hentikan kasus?"):
                        style "konfirmasi_menyerah_judul"

                text _("Zayn dan Lily akan melapor ke Koordinator bahwa mereka tidak bisa menangani kasus ini. Kasus berakhir tanpa penyelesaian, dan tidak ada pencairan bayaran."):
                    style "konfirmasi_menyerah_teks"

                hbox:
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
                    xalign 1.0

                    textbutton _("Batal"):
                        style "konfirmasi_menyerah_batal"
                        action Return(False)
                        yalign 0.5

                    textbutton _("Laporkan"):
                        style "konfirmasi_menyerah_tombol"
                        action Return(True)
                        yalign 0.5


## Kartu dossier dua lapis: luar paper-border, dalam paper. 760 lebar isi
## (teks 3 baris nyaman); total kartu 832.
style konfirmasi_menyerah_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xalign 0.5
    yalign 0.5

style konfirmasi_menyerah_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))

style konfirmasi_menyerah_eyebrow is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label menu utama; belum ada token tracking.
    kerning 2.0

style konfirmasi_menyerah_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style konfirmasi_menyerah_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    ## Jarak baris 4px; belum ada token line-height yang dipakai di sini.
    line_spacing 4

## Batal: tombol sekunder di atas kertas (pola kronologi_button): bidang
## paper-border, hover tinta ink600 dengan teks paper-50. Sengaja tidak merah
## supaya aksi berbahaya jadi satu-satunya sorotan.
style konfirmasi_menyerah_batal is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)

style konfirmasi_menyerah_batal_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_PRIMITIVE_COLOR_PAPER__50

## Tombol berbahaya: merah STAMP dengan teks putih (kontras 4.83:1); hover
## lebih gelap (CRIMSON__700) supaya tetap terbaca dan terasa berbeda.
style konfirmasi_menyerah_tombol is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_STAMP)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_CRIMSON__700)

style konfirmasi_menyerah_tombol_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
