## Layar basement/area4 (M9.6). Tampilan saja (R3): semua evaluasi di
## core/basement.rpy, konten (pintu, panel, kunci, narasi) di
## cases/case01/b4_basement.rpy. Tanpa `threading`; target sentuh >= 48px;
## hanya token generated; tanpa aset, shadow, gradien.
##
## Dua layar untuk tiga interaksi yang disetujui pemilik (2026-12-07):
##   1) ruang_bawah_denah   -> senter/gelap + cocokkan denah. Ruang basement
##      gelap; senter hanya menyinari SATU pintu pada satu waktu (kandidat),
##      jadi pemain memindahkan berkas cahaya untuk membaca nama ruang lalu
##      memilih pintu yang TIDAK ada di denah resmi. Berbeda dari hotspot lobi
##      yang selalu terlihat.
##   2) ruang_bawah_listrik -> matikan aliran listrik. Pemain menyusun urutan
##      memutus panel agar ruang listrik aman dimasuki; salah urutan = gangguan
##      (konten menaikkan ketakutan via API meteran) lalu retry.
##
## Protokol Return:
##   ruang_bawah_denah   -> id pintu yang dipilih, atau None bila keluar.
##   ruang_bawah_listrik -> list urutan panel, atau None bila keluar.

## ---------------------------------------------------------------------------
## Layar 1: senter + cocokkan denah
## ---------------------------------------------------------------------------
screen ruang_bawah_denah(pintu, denah_resmi, judul="Basement — cari ruang listrik"):

    modal True

    ## Kandidat = pintu yang sedang disinari senter (satu saja, seperti berkas
    ## cahaya sungguhan). Variabel layar, tidak masuk save.
    default kandidat = None

    frame:
        style "bawah_frame"

        vbox:
            spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
            xfill True
            yfill True

            text _(judul):
                style "bawah_judul"
                xalign 0.5

            text _("Gelap. Sinari tiap pintu, lalu cocokkan dengan denah resmi. Pilih pintu yang TIDAK tercatat di denah."):
                style "bawah_petunjuk"
                xalign 0.5

            ## Panel denah resmi: ruang yang sah menurut denah hotel.
            frame:
                style "bawah_denah_panel"
                xfill True

                vbox:
                    spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                    text _("DENAH RESMI — ruang tercatat"):
                        style "bawah_denah_judul"

                    hbox:
                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                        for nama in denah_resmi:
                            text "• [nama]" substitute False:
                                style "bawah_denah_isi"

            ## Lorong pintu gelap: senter menyinari satu pintu (kandidat).
            hbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
                xalign 0.5

                for p in pintu:
                    button:
                        style "bawah_pintu"
                        selected (kandidat == p["id"])
                        action SetScreenVariable("kandidat", p["id"])

                        vbox:
                            xalign 0.5
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            if kandidat == p["id"]:
                                ## Tersinari senter: nama ruang terlihat.
                                text p["nama"] substitute False:
                                    style "bawah_pintu_nama"
                                    text_align 0.5
                            else:
                                ## Masih gelap: hanya nomor pintu.
                                text _("Pintu [p['nomor']]"):
                                    style "bawah_pintu_gelap"
                                    text_align 0.5

            hbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
                xalign 0.5

                textbutton _("Periksa pintu"):
                    style "survei_tombol"
                    sensitive (kandidat is not None)
                    action Return(kandidat)

                textbutton _("Keluar"):
                    style "survei_tombol"
                    action Return(None)


## ---------------------------------------------------------------------------
## Layar 2: matikan aliran listrik (susun urutan panel)
## ---------------------------------------------------------------------------
screen ruang_bawah_listrik(panel, judul="Matikan aliran listrik"):

    modal True

    ## Urutan panel yang sudah dipilih pemain (list). Variabel layar.
    default urutan = []

    frame:
        style "bawah_frame"

        vbox:
            spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
            xfill True
            yfill True

            text _(judul):
                style "bawah_judul"
                xalign 0.5

            text _("Dengung makin keras di balik pintu. Putus arus sebelum masuk — pilih panel dari yang pertama kamu putus."):
                style "bawah_petunjuk"
                xalign 0.5

            ## Slot urutan putus yang sudah dipilih.
            hbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                xalign 0.5

                for i in range(len(panel)):
                    ## Garis tepi (perbaikan 2026-12-07): bidang SURFACE #14161A
                    ## di atas latar layar BACKGROUND #0B0C0E hanya 1.08:1, jadi
                    ## slot urutan tidak terbaca sebagai bidang - padahal
                    ## jumlah slot inilah yang memberi tahu berapa panel harus
                    ## disusun sebelum "Periksa urutan" hidup. Pola
                    ## lapis-luar-garis yang sama dengan dialog_garis
                    ## (screens.rpy): lapis luar = warna garis, lapis dalam =
                    ## warna isi.
                    frame:
                        style "bawah_slot_garis"
                        xsize 360
                        ysize 56

                        frame:
                            style "bawah_slot"

                            if i < len(urutan):
                                $ nama = [b["nama"] for b in panel if b["id"] == urutan[i]][0]
                                text ("%d. %s" % (i + 1, nama)) substitute False:
                                    style "bawah_slot_isi"
                                    xalign 0.5
                                    yalign 0.5
                            else:
                                text ("%d. —" % (i + 1)):
                                    style "bawah_slot_kosong"
                                    xalign 0.5
                                    yalign 0.5

            ## Panel listrik: klik untuk menambah ke urutan putus.
            hbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
                xalign 0.5

                for b in panel:
                    ## Garis tepi (perbaikan 2026-12-07): bidang SURFACE di atas
                    ## latar BACKGROUND hanya 1.08:1, dan hover lamanya
                    ## SURFACE_ELEVATED cuma 1.12:1 di atas bidang diam - jadi
                    ## "panel ini bisa diklik" praktis tidak punya umpan balik,
                    ## padahal satu klik langsung menambah panel ke urutan
                    ## putus. Keadaan dibawa garis: diam INK__600 (2.14:1),
                    ## kena kursor INK__400 (5.81:1). Isi tetap SURFACE supaya
                    ## teks #D1D5DE tidak pernah duduk di atas warna terang.
                    button:
                        style "bawah_panel_tombol"
                        tooltip b["petunjuk"]
                        action SetScreenVariable("urutan", urutan + [b["id"]])

                        frame:
                            style "bawah_panel_isi"

                            text b["nama"] substitute False:
                                style "bawah_panel_tombol_text"

            hbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
                xalign 0.5

                textbutton _("Periksa urutan"):
                    style "survei_tombol"
                    sensitive (len(urutan) == len(panel))
                    action Return(list(urutan))

                textbutton _("Reset"):
                    style "survei_tombol"
                    action SetScreenVariable("urutan", [])

                textbutton _("Keluar"):
                    style "survei_tombol"
                    action Return(None)


## ---------------------------------------------------------------------------
## Gaya (kertas-dossier di ruang gelap; token saja).
## ---------------------------------------------------------------------------
style bawah_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style bawah_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style bawah_petunjuk is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style bawah_denah_panel is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

style bawah_denah_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style bawah_denah_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

## Pintu gelap: bidang surface; saat tersinari (selected) jadi paper terang.
style bawah_pintu is button:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    selected_background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    xsize 240
    ysize 300

style bawah_pintu_nama is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    xsize 200
    text_align 0.5

style bawah_pintu_gelap is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    text_align 0.5

## Garis tepi slot urutan: lapis luar bergaris (pola dialog_garis).
## 2px, INK__600 #434856 - 2.14:1 lawan latar #0B0C0E, cukup untuk membuat
## bidang slot terbaca tanpa bersaing dengan garis slot analisis.
style bawah_slot_garis is frame:
    background TOKEN_PRIMITIVE_COLOR_INK__600
    padding (2, 2, 2, 2)

style bawah_slot is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
    xfill True
    yfill True

style bawah_slot_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
    text_align 0.5

style bawah_slot_kosong is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    text_align 0.5

## Perbaikan 2026-12-07: keadaan dibawa garis - diam INK__600 #434856
## (2.14:1 lawan latar), kena kursor INK__400 #8B92A3 (5.81:1). Isi pindah ke
## `bawah_panel_isi` supaya teks #D1D5DE tidak pernah duduk di atas warna
## terang saat disorot.
##
## `yminimum` (bukan `ysize`) dan padding vertikal 12px (bukan 8px): isi tombol
## satu baris harus lebih tinggi dari target sentuh 48px. Kalau isinya lebih
## pendek dari tombolnya, lapis garis menyisakan pita warna garis di bawah -
## cacat yang sama sudah ditambal di `analisis_bukti_isi`.
style bawah_panel_tombol is button:
    background TOKEN_PRIMITIVE_COLOR_INK__600
    hover_background TOKEN_PRIMITIVE_COLOR_INK__400
    padding (2, 2, 2, 2)
    xsize 360
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

style bawah_panel_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True

style bawah_panel_tombol_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
