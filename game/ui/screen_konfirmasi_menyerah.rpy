## Konfirmasi menghentikan kasus dari ponsel di papan (permintaan pemilik
## 2026-12-08). Ponsel adalah tombol besar di layar sentuh; tanpa konfirmasi
## satu salah tekan langsung mengakhiri permainan. Layar ini hanya tampilan:
## Return(True) = lanjut ke label menyerah kasus, Return(False) = batal.
##
## Tanpa aset, bayangan, atau gradien. Bingkai memakai pola tanpa aset yang
## sudah dipakai proyek: lapis luar = warna garis + padding, lapis dalam =
## warna isi. Tombol memakai token sentuh 48px.

screen konfirmasi_menyerah():
    modal True

    add Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)

    frame:
        style "konfirmasi_menyerah_garis"

        frame:
            style "konfirmasi_menyerah_isi"

            vbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
                xsize 640

                text _("Hentikan kasus?"):
                    style "konfirmasi_menyerah_judul"

                text _("Zayn dan Lily akan melapor ke Koordinator bahwa mereka tidak bisa menangani kasus ini. Kasus berakhir tanpa penyelesaian, dan tidak ada pencairan bayaran."):
                    style "konfirmasi_menyerah_teks"

                hbox:
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
                    xalign 1.0

                    ## Batal harus terbaca sebagai tombol di dalam panel:
                    ## bidang BORDER #2C303A (1.37:1 lawan SURFACE) dengan
                    ## teks FOREGROUND (8.87:1). SURFACE di atas SURFACE akan
                    ## menyisakan teks telanjang (1.00:1).
                    textbutton _("Batal"):
                        style "konfirmasi_menyerah_batal"
                        action Return(False)
                        yalign 0.5

                    textbutton _("Laporkan"):
                        style "konfirmasi_menyerah_tombol"
                        action Return(True)
                        yalign 0.5


style konfirmasi_menyerah_garis is frame:
    background TOKEN_PRIMITIVE_COLOR_INK__400
    padding (2, 2, 2, 2)
    xalign 0.5
    yalign 0.5

style konfirmasi_menyerah_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    padding (int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2]),
             int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2]))

style konfirmasi_menyerah_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND

style konfirmasi_menyerah_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND

## Batal: bidang BORDER #2C303A (1.37:1 lawan SURFACE, terbaca sebagai
## tombol) dengan teks FOREGROUND #D1D5DE (8.87:1); hover INK__600 #434856
## (teks tetap 6.21:1). Warna isi sengaja gelap, bukan merah seperti
## "Laporkan": aksi berbahaya harus jadi satu-satunya sorotan.
style konfirmasi_menyerah_batal is button:
    background Solid(TOKEN_SEMANTIC_COLOR_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)
    ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_PRIMITIVE_SPACING__6[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])

style konfirmasi_menyerah_batal_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_FOREGROUND

## Tombol berbahaya: merah STAMP dengan teks putih (kontras 4.83:1); hover
## lebih gelap (CRIMSON__700) supaya tetap terbaca dan terasa berbeda.
style konfirmasi_menyerah_tombol is button:
    background Solid(TOKEN_SEMANTIC_COLOR_STAMP)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_CRIMSON__700)
    ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_PRIMITIVE_SPACING__6[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])

style konfirmasi_menyerah_tombol_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
