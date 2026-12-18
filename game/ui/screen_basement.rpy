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
## Protokol Return (tidak berubah):
##   ruang_bawah_denah   -> id pintu yang dipilih, atau None bila keluar.
##   ruang_bawah_listrik -> list urutan panel, atau None bila keluar.
##
## Visual dirapikan 2026-12-18 mengikuti layar kronologi (arah "kertas arsip"):
## lembar kertas `paper` berbingkai `paper-border` di atas latar `background`
## (Paper-over-Ink, DESIGN.md), panel/kartu `paper_elevated`, bingkai
## paper-border, amber700 hanya untuk aksen (pintu tersinari, panel terpakai,
## nomor urut, tombol utama). Tanpa aset, shadow, gradien. Font dossier + UI.

## ---------------------------------------------------------------------------
## Layar 1: senter + cocokkan denah
## ---------------------------------------------------------------------------
screen ruang_bawah_denah(pintu, denah_resmi, judul="Basement — cari ruang listrik"):

    modal True

    ## Kandidat = pintu yang sedang disinari senter (satu saja, seperti berkas
    ## cahaya sungguhan). Variabel layar, tidak masuk save.
    default kandidat = None

    frame:
        style "bawah_latar"

        frame:
            style "bawah_lembar_garis"

            frame:
                style "bawah_lembar"

                vbox:
                    xfill True
                    yalign 0.5
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    ## Header: judul kiri, penghitung ruang denah kanan.
                    fixed:
                        xfill True
                        ysize 140

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text _("AREA 4 — BASEMENT"):
                                style "bawah_eyebrow"

                            text _(judul):
                                style "bawah_judul"

                            text _("Gelap. Sinari tiap pintu, lalu cocokkan dengan denah resmi. Pilih pintu yang TIDAK tercatat di denah."):
                                style "bawah_petunjuk"

                        frame:
                            style "bawah_hitung_garis"
                            xalign 1.0
                            yalign 0.5

                            frame:
                                style "bawah_hitung"

                                text ("%d ruang" % len(denah_resmi)):
                                    style "bawah_hitung_text"

                    ## Panel denah resmi: ruang yang sah menurut denah hotel.
                    frame:
                        style "bawah_denah_garis"

                        frame:
                            style "bawah_denah_panel"

                            vbox:
                                xfill True
                                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                text _("DENAH RESMI — RUANG TERCATAT"):
                                    style "bawah_denah_label"

                                hbox:
                                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                    for nama in denah_resmi:
                                        text ("• %s" % nama) substitute False:
                                            style "bawah_denah_isi"

                    ## Lorong pintu gelap: senter menyinari satu pintu (kandidat).
                    ## Keadaan dibawa garis tepi (pola kartu kronologi): diam
                    ## paper-border, kena kursor / tersinari amber700.
                    hbox:
                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                        xalign 0.5

                        for p in pintu:
                            button:
                                style "bawah_pintu"
                                selected (kandidat == p["id"])
                                action SetScreenVariable("kandidat", p["id"])

                                frame:
                                    style "bawah_pintu_isi"

                                    vbox:
                                        xalign 0.5
                                        yalign 0.5
                                        spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])

                                        text ("PINTU %d" % p["nomor"]):
                                            style "bawah_pintu_label"
                                            xalign 0.5

                                        if kandidat == p["id"]:
                                            ## Tersinari senter: nama ruang terlihat.
                                            text p["nama"] substitute False:
                                                style "bawah_pintu_nama"
                                        else:
                                            ## Masih gelap: nama ruang belum terbaca.
                                            text _("Gelap"):
                                                style "bawah_pintu_gelap"
                                                xalign 0.5

                    ## Footer: aksi sekunder kiri, aksi utama kanan.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        textbutton _("Keluar"):
                            style "bawah_button"
                            xalign 0.0
                            yalign 0.5
                            action Return(None)

                        if kandidat is not None:
                            textbutton _("Periksa pintu"):
                                style "bawah_primary"
                                xalign 1.0
                                yalign 0.5
                                action Return(kandidat)
                        else:
                            text _("Sinari satu pintu dulu."):
                                style "bawah_petunjuk_periksa"
                                xalign 1.0
                                yalign 0.5


## ---------------------------------------------------------------------------
## Layar 2: matikan aliran listrik (susun urutan panel)
## ---------------------------------------------------------------------------
screen ruang_bawah_listrik(panel, judul="Matikan aliran listrik"):

    modal True

    ## Urutan panel yang sudah dipilih pemain (list). Variabel layar.
    default urutan = []

    frame:
        style "bawah_latar"

        frame:
            style "bawah_lembar_garis"

            frame:
                style "bawah_lembar"

                vbox:
                    xfill True
                    yalign 0.5
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    ## Header: judul kiri, penghitung urutan kanan.
                    fixed:
                        xfill True
                        ysize 140

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text _("AREA 4 — BASEMENT"):
                                style "bawah_eyebrow"

                            text _(judul):
                                style "bawah_judul"

                            text _("Dengung makin keras di balik pintu. Putus arus sebelum masuk — pilih panel dari yang pertama kamu putus."):
                                style "bawah_petunjuk"

                        frame:
                            style "bawah_hitung_garis"
                            xalign 1.0
                            yalign 0.5

                            frame:
                                style "bawah_hitung"

                                text ("%d / %d" % (len(urutan), len(panel))):
                                    style "bawah_hitung_text"

                    ## Panel listrik: klik untuk menambah ke urutan putus. Kartu
                    ## mati bila panel sudah dipakai (pola kartu kronologi):
                    ## bingkai paper-border, isi menyatu lembar.
                    hbox:
                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                        xalign 0.5

                        for b in panel:
                            button:
                                style "bawah_panel_tombol"
                                tooltip b["petunjuk"]
                                sensitive b["id"] not in urutan
                                action SetScreenVariable("urutan", urutan + [b["id"]])

                                if b["id"] in urutan:
                                    frame:
                                        style "bawah_panel_kertas_terpakai"

                                        vbox:
                                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                            xalign 0.5
                                            yalign 0.5

                                            frame:
                                                style "bawah_badge"

                                                text ("%d" % (urutan.index(b["id"]) + 1)):
                                                    style "bawah_badge_angka"

                                            text b["nama"] substitute False:
                                                style "bawah_panel_title"

                                            text b["petunjuk"] substitute False:
                                                style "bawah_panel_body"
                                else:
                                    frame:
                                        style "bawah_panel_kertas"

                                        vbox:
                                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                            xalign 0.5
                                            yalign 0.5
                                            ## Tinggi pengganti badge supaya
                                            ## judul kartu yang belum dipakai
                                            ## sejajar dengan kartu terpakai.
                                            null height int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                                            text b["nama"] substitute False:
                                                style "bawah_panel_title"

                                            text b["petunjuk"] substitute False:
                                                style "bawah_panel_body"

                    ## Urutan putus: panel kertas terangkat; slot kosong bergaris
                    ## redup, slot terisi bergaris amber dengan lencana nomor.
                    frame:
                        style "bawah_urutan_garis"

                        frame:
                            style "bawah_urutan_panel"

                            vbox:
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                xfill True

                                fixed:
                                    xfill True
                                    ysize int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])

                                    text _("URUTAN PUTUS"):
                                        style "bawah_urutan_label"
                                        xalign 0.0
                                        yalign 0.5

                                    text ("%d dari %d terisi" % (
                                        len(urutan), len(panel))):
                                        style "bawah_urutan_hitung"
                                        xalign 1.0
                                        yalign 0.5

                                hbox:
                                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                                    xalign 0.5

                                    for i in range(len(panel)):
                                        if i < len(urutan):
                                            frame:
                                                style "bawah_slot_terisi"

                                                frame:
                                                    style "bawah_slot_isi"

                                                    hbox:
                                                        spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])
                                                        yalign 0.5

                                                        frame:
                                                            style "bawah_slot_nomor_terisi"

                                                            text ("%d" % (i + 1)):
                                                                style "bawah_slot_nomor_terisi_angka"

                                                        text ("%s" % (
                                                            [c["nama"] for c in panel if c["id"] == urutan[i]][0])) substitute False:
                                                            style "bawah_slot_filled"
                                        else:
                                            frame:
                                                style "bawah_slot_kosong"

                                                frame:
                                                    style "bawah_slot_isi"

                                                    hbox:
                                                        spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])
                                                        yalign 0.5

                                                        frame:
                                                            style "bawah_slot_nomor_kosong"

                                                            text ("%d" % (i + 1)):
                                                                style "bawah_slot_nomor_kosong_angka"

                                                        text _("Belum dipilih"):
                                                            style "bawah_slot_empty"

                    ## Footer: aksi sekunder kiri, aksi utama kanan.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        hbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                            textbutton _("Reset"):
                                style "bawah_button"
                                action SetScreenVariable("urutan", [])

                            textbutton _("Keluar"):
                                style "bawah_button"
                                action Return(None)

                        if len(urutan) == len(panel):
                            textbutton _("Periksa urutan"):
                                style "bawah_primary"
                                xalign 1.0
                                yalign 0.5
                                action Return(list(urutan))
                        else:
                            text _("Susun semua panel untuk memeriksa."):
                                style "bawah_petunjuk_periksa"
                                xalign 1.0
                                yalign 0.5


## ---------------------------------------------------------------------------
## Gaya (lembar kertas arsip di atas latar tinta; token saja).
## ---------------------------------------------------------------------------
style bawah_latar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style bawah_lembar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xfill True
    yfill True

style bawah_lembar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))
    xfill True
    yfill True

style bawah_eyebrow is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label menu utama; belum ada token tracking.
    kerning 2.0

style bawah_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style bawah_petunjuk is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Penghitung kanan header: angka mono 34px di kotak kertas terangkat.
style bawah_hitung_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)

style bawah_hitung is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])

style bawah_hitung_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

## Panel denah resmi: garis luar paper-border + isi paper-elevated.
style bawah_denah_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style bawah_denah_panel is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True

style bawah_denah_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style bawah_denah_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

## Pintu: kartu 420x300 (4 pintu + 3 jarak 24 = 1752, lebar isi lembar).
## Garis tepi membawa keadaan: diam paper-border, kena kursor / tersinari
## amber700, tersinari + kursor amber500. Isi selalu paper_elevated.
style bawah_pintu is button:
    xsize 420
    ysize 300
    padding (4, 4, 4, 4)
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    selected_idle_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    selected_hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)

style bawah_pintu_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True
    yfill True

style bawah_pintu_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style bawah_pintu_nama is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    xalign 0.5
    text_align 0.5
    ## Jarak baris 4px; belum ada token line-height yang dipakai di sini.
    line_spacing 4

style bawah_pintu_gelap is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Kartu panel listrik 568x300: 3 kartu + 2 jarak 24 = 1752.
style bawah_panel_tombol is button:
    xsize 568
    ysize 300
    padding (4, 4, 4, 4)
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    insensitive_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)

style bawah_panel_kertas is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True
    yfill True

style bawah_panel_kertas_terpakai is bawah_panel_kertas:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)

style bawah_panel_title is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    xalign 0.5
    text_align 0.5

style bawah_panel_body is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    xalign 0.5
    text_align 0.5
    line_spacing 4

## Lencana nomor urut di kartu terpakai: kotak amber700, angka putih.
## Tinggi 32px disamakan dengan pengganti `null height 32`.
style bawah_badge is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    xalign 0.5

style bawah_badge_angka is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    xalign 0.5
    yalign 0.5

## Panel urutan putus: garis luar paper-border + isi paper-elevated.
style bawah_urutan_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style bawah_urutan_panel is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True

style bawah_urutan_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style bawah_urutan_hitung is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Slot 568x64 (sama lebar dengan kartu): garis luar amber saat terisi,
## paper-border saat kosong; isi selalu paper-elevated.
style bawah_slot is frame:
    xsize 568
    ysize 64
    padding (2, 2, 2, 2)

style bawah_slot_terisi is bawah_slot:
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)

style bawah_slot_kosong is bawah_slot:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)

style bawah_slot_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
    xfill True
    yfill True

## Nomor slot: kotak 36px (di bawah target sentuh karena tidak bisa diklik;
## hanya penanda). Terisi amber700 dengan angka putih, kosong paper-border
## dengan angka tinta.
style bawah_slot_nomor_terisi is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    xminimum 36
    yminimum 36

style bawah_slot_nomor_kosong is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    xminimum 36
    yminimum 36

style bawah_slot_nomor_terisi_angka is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    xalign 0.5
    yalign 0.5

style bawah_slot_nomor_kosong_angka is bawah_slot_nomor_terisi_angka:
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style bawah_slot_filled is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style bawah_slot_empty is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style bawah_petunjuk_periksa is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Tombol sekunder di atas kertas: bidang paper-border, hover tinta ink600
## dengan teks paper-50 (kontras tetap tinggi).
style bawah_button is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)

style bawah_button_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_PRIMITIVE_COLOR_PAPER__50

## Tombol utama: amber700 dengan teks putih (7.0:1), hover amber500 dengan
## teks ink950 - satu-satunya bidang amber besar di layar.
style bawah_primary is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)

style bawah_primary_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_FOREGROUND
