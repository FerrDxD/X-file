## Papan navigasi utama (diminta pemilik 2026-12-02; SPEC-papan-navigasi.md).
## Layar ini hanya tampilan: protokol kawat, biaya pindah, dan pembukaan
## Berkas/Analisis ada di core/navigation.rpy. Lokasi berasal dari registry
## LOKASI milik data kasus, bukan literal di sini.
##
## Gaya mengikuti DESIGN.md: kertas di atas ink, tanpa bayangan, aksen amber,
## font proyek. Mockup HTML hanya acuan tata letak.

screen papan(kasus):

    modal True

    fixed:
        add Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)

        ## Papan kertas: bingkai tipis, lalu permukaan. Tanpa bayangan.
        add Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER):
            xpos 150
            ypos 110
            xysize (1620, 860)
        add Solid(TOKEN_SEMANTIC_COLOR_PAPER):
            xpos 160
            ypos 120
            xysize (1600, 840)

        text _("PAPAN INVESTIGASI"):
            style "papan_judul"
            xpos 208
            ypos 168

        text _("Kasus 01 — Hotel Jakarta Barat"):
            style "papan_subjudul"
            xpos 208
            ypos 236

        text _("Pilih lokasi untuk mulai menyelidiki."):
            style "papan_petunjuk"
            xpos 208
            ypos 292

        ## Kartu lokasi dari data kasus.
        for l in daftar_lokasi():

            button:
                style "papan_lokasi"
                xpos l["posisi"][0]
                ypos l["posisi"][1]
                action Return(l["id"])

                vbox:
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                    hbox:
                        spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])

                        add Solid(TOKEN_SEMANTIC_COLOR_STAMP):
                            xysize (14, 14)
                            yoffset 10

                        text l["nama"]:
                            style "papan_lokasi_nama"

                    text _("Buka lokasi"):
                        style "papan_lokasi_status"

        ## Jumlah bukti: hanya membaca state, tidak menghitung apa pun.
        $ jumlah_bukti = len(bukti_ditemukan)

        text _("Bukti ditemukan: [jumlah_bukti]"):
            style "papan_petunjuk"
            xpos 208
            ypos 884

        ## Bar aksi bawah.
        hbox:
            xalign 0.5
            yalign 1.0
            yoffset -24
            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

            textbutton _("Berkas Kasus"):
                style "papan_tombol"
                action Return(PAPAN_BERKAS)

            textbutton _("Analisis Bukti"):
                style "papan_tombol"
                sensitive (kasus in ANALISIS)
                action Return(PAPAN_ANALISIS)

            textbutton _("Menu"):
                style "papan_tombol"
                action Return(PAPAN_KELUAR)

        ## Tombol kembali (mockup: panah di kiri atas).
        textbutton _("‹ Kembali"):
            style "survei_tombol"
            xpos 40
            ypos 30
            action Return(PAPAN_KELUAR)


style papan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style papan_subjudul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style papan_petunjuk is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Kartu lokasi memakai sticky-note amber: catatan tempel di papan.
style papan_lokasi is button:
    background Solid(TOKEN_COMPONENT_STICKY_NOTE_BG)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xsize 360
    ysize 160
    padding (int(TOKEN_COMPONENT_STICKY_NOTE_PADDING[:-2]),
             int(TOKEN_COMPONENT_STICKY_NOTE_PADDING[:-2]))

style papan_lokasi_nama is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_COMPONENT_STICKY_NOTE_FG

style papan_lokasi_status is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_CRIMSON__700

## Tombol navigasi memakai token tombol primer (DESIGN.md: Navigation).
style papan_tombol is button:
    background Solid(TOKEN_COMPONENT_BUTTON_BG)
    hover_background Solid(TOKEN_COMPONENT_BUTTON_HOVER_BG)
    insensitive_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    ysize int(TOKEN_COMPONENT_BUTTON_MIN_HEIGHT[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])

style papan_tombol_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG
    insensitive_color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND
