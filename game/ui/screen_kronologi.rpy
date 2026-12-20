## Layar urutan kronologi (M9.5). Displayable only (R3): pemain mengklik kartu
## untuk menyusunnya; evaluasi ada di `core/kronologi.rpy`, konten kasus.
## `Return(list(urutan))` bila lengkap + Periksa; `Return(None)` bila keluar.
## Tidak ada `threading`. Target sentuh >=48px.
##
## Kontrak mekanik TIDAK berubah: items (`id`/`judul`/`teks`), state global
## `kronologi_urutan` lewat `SetVariable`, kartu mati bila id sudah dipakai
## (`sensitive`), `Periksa` memanggil `Return(list(kronologi_urutan))`,
## `Keluar` memanggil `Return(None)`, `Reset` mengosongkan urutan.
##
## Visual (disetujui pemilik 2026-12-07, arah "kertas arsip"; dirapikan ulang
## 2026-12-18): lembar kertas `paper` berbingkai `paper-border` di atas latar
## `background` (Paper-over-Ink, DESIGN.md), kartu `paper_elevated`, bingkai
## paper-border, amber700 hanya untuk aksen (kartu kena kursor, nomor urut,
## tombol Periksa). Tanpa aset, shadow, gradien. Font dossier + UI saja.
##
## Tata letak 1920x1080: sheet penuh dengan padding halaman, header (judul +
## penghitung `terisi / total`), kartu kejadian, panel "URUTAN KAMU" berisi
## slot bernomor, lalu footer (Reset/Keluar kiri, Periksa kanan).
## Jumlah item menentukan kisi supaya tidak overflow horizontal: <=3 item
## memakai satu baris kartu 568x320 (kasus 1, 3 item); >3 item memakai kisi
## 4 kolom x 2 baris kartu 426x200 + slot 426x72 (kasus 2, 8 item). Lebar isi
## lembar 1752px: 3*568+2*24 = 1752 dan 4*426+3*16 = 1752.
## Semua warna dan ukuran dari token generated; angka tanpa padanan token
## ditandai di komentarnya (pola M1.5).

screen kronologi(items, judul="Susun kronologi"):

    modal True

    $ banyak_item = len(items) > 3
    $ jumlah_kolom = 4 if banyak_item else max(1, len(items))
    $ jarak_kartu = (int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
                     if banyak_item
                     else int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2]))
    $ lebar_kartu = 426 if banyak_item else 568
    $ tinggi_kartu = 200 if banyak_item else 320
    $ tinggi_slot = 72 if banyak_item else 64

    frame:
        style "kronologi_latar"

        frame:
            style "kronologi_lembar_garis"

            frame:
                style "kronologi_lembar"

                vbox:
                    xfill True
                    yalign 0.5
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    ## Header: judul kiri, penghitung urutan kanan. `fixed` supaya
                    ## penghitung bisa menempel kanan tanpa menggeser judul.
                    fixed:
                        xfill True
                        ysize 140

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text _("RUANG ARSIP — BERKAS KASUS"):
                                style "kronologi_eyebrow"

                            text judul:
                                style "kronologi_title"

                            if kronologi_urutan:
                                text _("Klik kartu menurut kejadian paling awal. Nomor pada kartu menunjukkan urutan pilihanmu."):
                                    style "kronologi_help"
                            else:
                                text _("Klik kartu menurut kejadian paling awal dulu."):
                                    style "kronologi_help"

                        frame:
                            style "kronologi_hitung_garis"
                            xalign 1.0
                            yalign 0.5

                            frame:
                                style "kronologi_hitung"

                                text ("%d / %d" % (len(kronologi_urutan), len(items))):
                                    style "kronologi_hitung_text"

                    ## Kartu kejadian. Bingkai membawa keadaan (pola lapis-luar-garis
                    ## yang sudah dipakai: dialog_garis, analisis_slot_tombol):
                    ##   bisa dipakai  PAPER_BORDER - isi PAPER_ELEVATED (terangkat)
                    ##   kena kursor   AMBER__700   - isi PAPER_ELEVATED
                    ##   sudah dipakai PAPER_BORDER - isi PAPER (menyatu dengan lembar)
                    ## Isi kartu tidak ikut berubah warna saat disorot supaya
                    ## keterbacaan judul/isi tidak bergantung pada keadaan.
                    vbox:
                        spacing jarak_kartu
                        xalign 0.5

                        for baris in range(0, len(items), jumlah_kolom):
                            hbox:
                                spacing jarak_kartu
                                xalign 0.5

                                for kolom in range(jumlah_kolom):
                                    $ indeks = baris + kolom
                                    if indeks < len(items):
                                        $ item = items[indeks]
                                        button:
                                            style "kronologi_card"
                                            xsize lebar_kartu
                                            ysize tinggi_kartu
                                            action SetVariable(
                                                "kronologi_urutan", kronologi_urutan + [item["id"]])
                                            sensitive item["id"] not in kronologi_urutan

                                            if item["id"] in kronologi_urutan:
                                                frame:
                                                    style "kronologi_card_kertas_terpakai"

                                                    vbox:
                                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                                        xalign 0.5
                                                        yalign 0.5

                                                        frame:
                                                            style "kronologi_badge"

                                                            text ("%d" % (kronologi_urutan.index(item["id"]) + 1)):
                                                                style "kronologi_badge_angka"

                                                        text item["judul"] substitute False:
                                                            style "kronologi_card_title"

                                                        if item["teks"] is not None:
                                                            text item["teks"] substitute False:
                                                                style "kronologi_card_body"
                                            else:
                                                frame:
                                                    style "kronologi_card_kertas"

                                                    vbox:
                                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                                        xalign 0.5
                                                        yalign 0.5
                                                        ## Tinggi pengganti badge supaya judul
                                                        ## kartu yang belum dipakai sejajar
                                                        ## dengan judul kartu yang sudah dipakai.
                                                        null height int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                                                        text item["judul"] substitute False:
                                                            style "kronologi_card_title"

                                                        if item["teks"] is not None:
                                                            text item["teks"] substitute False:
                                                                style "kronologi_card_body"

                    ## Urutan yang disusun sejauh ini: panel kertas terangkat dengan
                    ## garis lipatan luar; slot kosong bergaris redup, slot terisi
                    ## bergaris amber dengan lencana nomor.
                    frame:
                        style "kronologi_urutan_garis"

                        frame:
                            style "kronologi_urutan_panel"

                            vbox:
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                xfill True

                                fixed:
                                    xfill True
                                    ysize int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])

                                    text _("URUTAN KAMU"):
                                        style "kronologi_slot_label"
                                        xalign 0.0
                                        yalign 0.5

                                    text ("%d dari %d terisi" % (
                                        len(kronologi_urutan), len(items))):
                                        style "kronologi_slot_hitung"
                                        xalign 1.0
                                        yalign 0.5

                                vbox:
                                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                    xfill True

                                    for baris in range(0, len(items), jumlah_kolom):
                                        hbox:
                                            spacing jarak_kartu
                                            xalign 0.5

                                            for kolom in range(jumlah_kolom):
                                                $ i = baris + kolom
                                                if i < len(items):
                                                    if i < len(kronologi_urutan):
                                                        frame:
                                                            style "kronologi_slot_terisi"
                                                            xsize lebar_kartu
                                                            ysize tinggi_slot

                                                            frame:
                                                                style "kronologi_slot_isi"

                                                                hbox:
                                                                    spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])
                                                                    yalign 0.5

                                                                    frame:
                                                                        style "kronologi_slot_nomor_terisi"

                                                                        text ("%d" % (i + 1)):
                                                                            style "kronologi_slot_nomor_terisi_angka"

                                                                    text ("%s" % (
                                                                        [c["judul"] for c in items if c["id"] == kronologi_urutan[i]][0])) substitute False:
                                                                        style "kronologi_slot_filled"
                                                    else:
                                                        frame:
                                                            style "kronologi_slot_kosong"
                                                            xsize lebar_kartu
                                                            ysize tinggi_slot

                                                            frame:
                                                                style "kronologi_slot_isi"

                                                                hbox:
                                                                    spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])
                                                                    yalign 0.5

                                                                    frame:
                                                                        style "kronologi_slot_nomor_kosong"

                                                                        text ("%d" % (i + 1)):
                                                                            style "kronologi_slot_nomor_kosong_angka"

                                                                    text _("Belum diisi"):
                                                                        style "kronologi_slot_empty"

                    ## Footer: aksi sekunder kiri, aksi utama kanan. `Periksa` hanya
                    ## muncul saat semua kartu sudah dipakai (kontrak lama); selama
                    ## belum, teks redup menjelaskan syaratnya.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        hbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                            textbutton _("Reset"):
                                style "kronologi_button"
                                action SetVariable("kronologi_urutan", [])

                            textbutton _("Keluar"):
                                style "kronologi_button"
                                action Return(None)

                        if len(kronologi_urutan) == len(items):
                            textbutton _("Periksa"):
                                style "kronologi_primary"
                                xalign 1.0
                                yalign 0.5
                                action Return(list(kronologi_urutan))
                        else:
                            text _("Susun semua kartu untuk memeriksa."):
                                style "kronologi_petunjuk_periksa"
                                xalign 1.0
                                yalign 0.5


## Latar penuh: tinta `background` dengan padding halaman, lembar kertas di
## dalamnya. Lembar memakai dua lapis (luar paper-border, dalam paper) supaya
## tepinya terbaca tanpa shadow.
style kronologi_latar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

## Lembar dua lapis: luar paper-border (garis lipatan), dalam paper (isi).
style kronologi_lembar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xfill True
    yfill True

style kronologi_lembar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))
    xfill True
    yfill True

style kronologi_eyebrow is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label menu utama; belum ada token tracking.
    kerning 2.0

style kronologi_title is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style kronologi_help is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Penghitung `terisi / total`: angka mono 34px di dalam kotak kertas terangkat.
style kronologi_hitung_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)

style kronologi_hitung is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])

style kronologi_hitung_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

## Kartu 568x320: 3 kartu + 2 jarak 24 = 1752, sama dengan lebar isi lembar
## (1920 - 2*48 padding halaman - 2*4 bingkai - 2*32 padding lembar).
style kronologi_card is button:
    xsize 568
    ysize 320
    padding (4, 4, 4, 4)
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    insensitive_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)

style kronologi_card_kertas is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True
    yfill True

style kronologi_card_kertas_terpakai is kronologi_card_kertas:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)

style kronologi_card_title is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    xalign 0.5
    text_align 0.5

style kronologi_card_body is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    xalign 0.5
    text_align 0.5
    ## Jarak baris 4px; belum ada token line-height yang dipakai di sini.
    line_spacing 4

## Lencana nomor urut di kartu terpakai: kotak amber700, angka putih.
## Tinggi 32px disamakan dengan pengganti `null height 32` di kartu yang
## belum dipakai, supaya judul semua kartu duduk di garis yang sama.
style kronologi_badge is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    xalign 0.5

style kronologi_badge_angka is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    xalign 0.5
    yalign 0.5

## Panel urutan: garis luar paper-border + isi paper-elevated.
style kronologi_urutan_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style kronologi_urutan_panel is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True

style kronologi_slot_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style kronologi_slot_hitung is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Slot 568x64 (sama lebar dengan kartu): garis luar amber saat terisi,
## paper-border saat kosong; isi selalu paper-elevated.
style kronologi_slot is frame:
    xsize 568
    ysize 64
    padding (2, 2, 2, 2)

style kronologi_slot_terisi is kronologi_slot:
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)

style kronologi_slot_kosong is kronologi_slot:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)

style kronologi_slot_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
    xfill True
    yfill True

## Nomor slot: kotak 36px (di bawah target sentuh karena tidak bisa diklik;
## hanya penanda). Terisi amber700 dengan angka putih, kosong paper-border
## dengan angka tinta.
style kronologi_slot_nomor_terisi is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    xminimum 36
    yminimum 36

style kronologi_slot_nomor_kosong is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    xminimum 36
    yminimum 36

style kronologi_slot_nomor_terisi_angka is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    xalign 0.5
    yalign 0.5

style kronologi_slot_nomor_kosong_angka is kronologi_slot_nomor_terisi_angka:
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style kronologi_slot_filled is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style kronologi_slot_empty is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style kronologi_petunjuk_periksa is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Tombol sekunder di atas kertas: bidang paper-border, hover tinta ink600
## dengan teks paper-50 (kontras tetap tinggi).
style kronologi_button is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)

style kronologi_button_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_PRIMITIVE_COLOR_PAPER__50

## Tombol utama `Periksa`: amber700 dengan teks putih (7.0:1), hover amber500
## dengan teks ink950 - satu-satunya bidang amber besar di layar.
style kronologi_primary is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)

style kronologi_primary_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_FOREGROUND
