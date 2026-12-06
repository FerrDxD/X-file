## Papan navigasi utama (diminta pemilik 2026-12-02; SPEC-papan-navigasi.md).
## Layar ini hanya tampilan: protokol kawat, biaya pindah, dan pembukaan
## Berkas/Analisis/Pesan ada di core/navigation.rpy. Lokasi berasal dari
## registry LOKASI milik data kasus, bukan literal di sini.
##
## V2 (2026-12-02): papan menjadi meja investigasi. Polaroid lokasi, buku dua
## halaman (analisis + status simpulan), perkamen berkas, ponsel pesan, stempel
## progres, catatan tugas, dan denah hotel sebagai latar. Semua bentuk dari
## Solid/frame; tanpa aset dan tanpa bayangan (DESIGN.md). "Kedalaman" memakai
## lembar kertas yang digeser, bukan drop shadow.

## Rotasi kecil untuk kertas yang ditempel. Tombol tetap persegi (area sentuh
## tidak ikut miring); hanya isi visualnya yang diputar.
transform papan_miring(sudut=0.0):
    rotate sudut

screen papan(kasus):

    modal True

    $ jumlah_bukti = len(bukti_ditemukan)
    $ jumlah_pesan = len(riwayat_pesan)
    $ hasil_simpulan = hasil_analisis.get(kasus, "")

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

        ## Denah hotel samar: garis lipatan di atas kertas, bukan gambar.
        ## Digambar sebelum objek supaya polaroid dan buku menutupinya.
        for denah in (
                (720, 190, 980, 2), (720, 928, 980, 2),
                (720, 190, 2, 740), (1698, 190, 2, 740),
                (1180, 190, 2, 740), (720, 560, 980, 2),
                (950, 190, 2, 370), (1460, 190, 2, 370),
                (950, 560, 2, 370), (1460, 560, 2, 370),
                (1180, 780, 520, 2), (1180, 780, 2, 150)):

            add Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER):
                xpos denah[0]
                ypos denah[1]
                xysize (denah[2], denah[3])
                alpha 0.35

        ## Judul dossier.
        text _("PAPAN INVESTIGASI"):
            style "papan_judul"
            xpos 208
            ypos 168

        text _("Kasus 01 — Hotel Jakarta Barat"):
            style "papan_subjudul"
            xpos 208
            ypos 236

        text _("Pilih polaroid untuk masuk ke lokasi."):
            style "papan_petunjuk"
            xpos 208
            ypos 292

        ## Catatan tugas: pengingat mekanik, bukan teks cerita.
        add Solid(TOKEN_COMPONENT_STICKY_NOTE_BG):
            xpos 208
            ypos 330
            xysize (420, 116)

        add Solid(TOKEN_SEMANTIC_COLOR_STAMP):
            xpos 372
            ypos 322
            xysize (84, 14)

        fixed:
            xpos 228
            ypos 346
            xysize (380, 86)

            vbox:
                spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                text _("CATATAN TUGAS"):
                    style "papan_catatan_judul"

                text _("Kumpulkan bukti di tiap lokasi, lalu buka buku untuk menyimpulkan."):
                    style "papan_catatan_isi"

        ## Stempel progres: jumlah bukti yang sudah masuk berkas.
        fixed:
            xpos 1450
            ypos 168
            xysize (250, 110)
            at papan_miring(-6.0)

            add Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED):
                xpos 3
                ypos 3
                xysize (244, 104)

            add Solid(TOKEN_SEMANTIC_COLOR_STAMP):
                xysize (250, 3)
            add Solid(TOKEN_SEMANTIC_COLOR_STAMP):
                ypos 107
                xysize (250, 3)
            add Solid(TOKEN_SEMANTIC_COLOR_STAMP):
                xysize (3, 110)
            add Solid(TOKEN_SEMANTIC_COLOR_STAMP):
                xpos 247
                xysize (3, 110)

            vbox:
                xalign 0.5
                yalign 0.5
                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                text _("C01"):
                    style "papan_stempel_judul"

                text _("[jumlah_bukti] BUKTI"):
                    style "papan_stempel_kecil"

        ## Polaroid lokasi: kertas foto yang ditempel di denah.
        for l in daftar_lokasi():

            button:
                style "papan_polaroid"
                xpos l["posisi"][0]
                ypos l["posisi"][1]
                action Return(l["id"])

                fixed:
                    xysize (360, 300)
                    at papan_miring(-2.0)

                    ## Lembar di belakang: tumpukan kertas, bukan bayangan.
                    add Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER):
                        xpos 10
                        ypos 10
                        xysize (350, 290)

                    add Solid(TOKEN_SEMANTIC_COLOR_PAPER):
                        xysize (350, 290)

                    ## "Foto": bidang ink dengan nama lokasi, karena belum ada aset.
                    add Solid(TOKEN_SEMANTIC_COLOR_SURFACE):
                        xpos 12
                        ypos 12
                        xysize (326, 196)

                    add Solid(TOKEN_COMPONENT_STICKY_NOTE_BG):
                        xpos 145
                        ypos -8
                        xysize (60, 16)

                    fixed:
                        xpos 12
                        ypos 12
                        xysize (326, 196)

                        text l["nama"] substitute False:
                            style "papan_polaroid_nama"
                            xalign 0.5
                            yalign 0.5
                            xsize 290
                            text_align 0.5

                    text _("Klik untuk masuk"):
                        style "papan_polaroid_keterangan"
                        xpos 20
                        ypos 222
                        xsize 310
                        text_align 0.5

        ## Polaroid terkunci: hanya lokasi yang benar-benar terdaftar dengan
        ## syarat tertutup. Tidak bisa diklik dan tidak pernah jadi nilai Return.
        for l in daftar_lokasi_terkunci():

            fixed:
                xpos l["posisi"][0]
                ypos l["posisi"][1]
                xysize (360, 300)
                at papan_miring(1.5)

                add Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER):
                    xpos 10
                    ypos 10
                    xysize (350, 290)

                add Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED):
                    xysize (350, 290)

                add Solid(TOKEN_SEMANTIC_COLOR_BORDER):
                    xpos 12
                    ypos 12
                    xysize (326, 196)

                fixed:
                    xpos 12
                    ypos 12
                    xysize (326, 196)

                    text l["nama"] substitute False:
                        style "papan_polaroid_nama_terkunci"
                        xalign 0.5
                        yalign 0.5
                        xsize 290
                        text_align 0.5

                text _("TERKUNCI"):
                    style "papan_polaroid_status_terkunci"
                    xpos 20
                    ypos 222
                    xsize 310
                    text_align 0.5

        ## Buku: sampul kertas, dua halaman. Halaman kiri membuka analisis;
        ## halaman kanan hanya membaca status simpulan (mekaniknya di layar
        ## analisis, bukan di sini).
        add Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER):
            xpos 196
            ypos 458
            xysize (492, 340)

        button:
            style "papan_buku_halaman"
            xpos 208
            ypos 470
            xsize 228
            ysize 308
            sensitive (kasus in ANALISIS)
            action Return(PAPAN_ANALISIS)

            vbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                text _("ANALISIS BUKTI"):
                    style "papan_buku_judul"

                text _("Pilih bukti, isi slot, lalu simpulkan."):
                    style "papan_buku_isi"

                if kasus in ANALISIS:
                    text _("Buka halaman →"):
                        style "papan_buku_aksi"
                else:
                    text _("Belum tersedia."):
                        style "papan_buku_isi"

        add Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER):
            xpos 440
            ypos 470
            xysize (4, 308)

        frame:
            style "papan_buku_halaman_stat"
            xpos 448
            ypos 470
            xsize 228
            ysize 308

            vbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                text _("SIMPULAN"):
                    style "papan_buku_judul"

                if hasil_simpulan == "":
                    text _("Belum ada simpulan."):
                        style "papan_buku_isi"
                elif hasil_simpulan == "benar":
                    text _("Benar"):
                        style "papan_buku_simpulan"
                elif hasil_simpulan == "sebagian":
                    text _("Sebagian"):
                        style "papan_buku_simpulan"
                else:
                    text _("Salah"):
                        style "papan_buku_simpulan"

                text _("Simpulan dibuat lewat halaman analisis."):
                    style "papan_buku_isi"

        ## Perkamen berkas: bukti fisik dan kesaksian yang sudah ditemukan.
        add Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER):
            xpos 788
            ypos 820
            xysize (440, 118)

        button:
            style "papan_perkamen"
            xpos 780
            ypos 812
            xsize 440
            ysize 118
            action Return(PAPAN_BERKAS)

            vbox:
                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                text _("BERKAS KASUS"):
                    style "papan_perkamen_judul"

                text _("Bukti ditemukan: [jumlah_bukti]"):
                    style "papan_perkamen_isi"

                text _("Buka berkas →"):
                    style "papan_perkamen_aksi"

        ## Ponsel: pintu masuk riwayat pesan koordinator.
        button:
            style "papan_ponsel"
            xpos 1570
            ypos 640
            xsize 160
            ysize 270
            action Return(PAPAN_PESAN)

            fixed:
                xysize (160, 270)

                add Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED):
                    xysize (160, 270)

                add Solid(TOKEN_SEMANTIC_COLOR_BORDER):
                    xpos 56
                    ypos 10
                    xysize (48, 4)

                add Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND):
                    xpos 12
                    ypos 24
                    xysize (136, 180)

                add Solid(TOKEN_SEMANTIC_COLOR_BORDER):
                    xpos 56
                    ypos 250
                    xysize (48, 4)

                vbox:
                    xpos 22
                    ypos 40
                    xsize 116
                    spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                    text _("PESAN"):
                        style "papan_ponsel_judul"

                    text _("[jumlah_pesan] catatan"):
                        style "papan_ponsel_isi"

                    text _("Buka →"):
                        style "papan_ponsel_aksi"

                if jumlah_pesan > 0:
                    add Solid(TOKEN_SEMANTIC_COLOR_PRIMARY):
                        xpos 128
                        ypos 34
                        xysize (12, 12)

        ## Tombol kembali (mockup: di kanan meter kiri, lihat D-68).
        textbutton _("‹ Kembali"):
            style "survei_tombol"
            xpos 480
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

style papan_catatan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style papan_catatan_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style papan_stempel_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_PRIMITIVE_FONTSIZE_LG[:-2])
    color TOKEN_SEMANTIC_COLOR_STAMP
    text_align 0.5

style papan_stempel_kecil is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_PRIMITIVE_FONTSIZE_XS[:-2])
    color TOKEN_SEMANTIC_COLOR_STAMP
    text_align 0.5

## Polaroid memakai paper, bukan sticky note: foto adalah benda, bukan catatan.
style papan_polaroid is button:
    background None
    xsize 360
    ysize 300

style papan_polaroid_nama is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER
    text_align 0.5

style papan_polaroid_nama_terkunci is papan_polaroid_nama:
    color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND

style papan_polaroid_keterangan is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_PRIMITIVE_COLOR_AMBER__700
    text_align 0.5

style papan_polaroid_status_terkunci is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP
    text_align 0.5

style papan_buku_halaman is button:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    insensitive_background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2]),
             int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2]))

style papan_buku_halaman_stat is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    padding (int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2]),
             int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2]))

style papan_buku_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    insensitive_color TOKEN_PRIMITIVE_COLOR_INK__600

style papan_buku_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    insensitive_color TOKEN_PRIMITIVE_COLOR_INK__600

style papan_buku_aksi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style papan_buku_simpulan is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_PRIMITIVE_FONTSIZE_XL[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style papan_perkamen is button:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    padding (int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2]),
             int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2]))

style papan_perkamen_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style papan_perkamen_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style papan_perkamen_aksi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style papan_ponsel is button:
    background None
    xsize 160
    ysize 270

style papan_ponsel_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_PRIMITIVE_FONTSIZE_LG[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_HOVER

style papan_ponsel_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND

style papan_ponsel_aksi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PRIMARY
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_HOVER
