## Layar analisis (FR-10, M7.1-M7.3; ARCHITECT 7.7). Tampilan saja (R3): slot
## kesimpulan, pilihan bukti dari berkas pemain, dan hasil. Semua logika di
## core/deduction.rpy. Dibuka konten kasus dengan `call screen analisis("c01")`
## dan kembali dengan salah satu:
##   "benar"/"sebagian"/"salah" — hasil evaluasi (Return dari tombol Simpulkan),
##   "berkas"                    — pemain ingin membuka layar berkas dulu,
##   None                        — pemain keluar tanpa menyimpulkan.
## Nilai kawat "berkas" memakai konstanta SURVEI_BERKAS (pemilik tunggal
## protokol kawat: core/investigation.rpy, laporan arsitektur 2026-12-01).
## Kontrak siklus hidup (ARCHITECT 7.7): setelah simpulan diklik, proses_analisis()
## menutup sesi — pilihan DAN slot aktif dikosongkan — untuk semua hasil
## (benar/sebagian/salah). Memasuki layar analisis lagi memulai dari nol,
## jadi "coba lagi" memakai keputusan baru, bukan simpulan lama.
##
## Visual dirapikan 2026-12-18 mengikuti layar kronologi (arah "kertas arsip"):
## lembar kertas `paper` berbingkai `paper-border` di atas latar `background`
## (Paper-over-Ink, DESIGN.md), isi panel `paper_elevated`, bingkai
## paper-border, amber700 hanya untuk aksen (slot aktif, kena kursor, tombol
## Simpulkan). Tanpa aset, shadow, gradien. Font dossier + UI saja.
##
## Tata letak 1920x1080: sheet penuh dengan padding halaman, header (judul +
## penghitung `terisi / total`), 2 slot kesimpulan sejajar, panel "BUKTI
## MILIKMU" berisi daftar bukti yang bisa digulir, lalu footer (Berkas/Keluar
## kiri, Simpulkan kanan). Angka tanpa padanan token ditandai di komentarnya.

screen analisis(kasus):

    modal True

    $ mulai_analisis(kasus)
    $ jumlah_slot = len(ANALISIS[kasus]["slots"])
    $ slot_terisi = sum(
        1 for nama_cek, _wajib_daftar in ANALISIS[kasus]["slots"]
        if bukti_slot(nama_cek) is not None)

    frame:
        style "analisis_latar"

        frame:
            style "analisis_lembar_garis"

            frame:
                style "analisis_lembar"

                vbox:
                    xfill True
                    yalign 0.5
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    ## Header: judul kiri, penghitung slot terisi kanan.
                    fixed:
                        xfill True
                        ysize 140

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text _("MEJA ANALISIS — BERKAS KASUS"):
                                style "analisis_eyebrow"

                            text _("Analisis Kasus"):
                                style "analisis_title"

                            text _("Klik slot untuk mengaktifkannya, lalu pilih bukti dari berkasmu."):
                                style "analisis_help"

                        frame:
                            style "analisis_hitung_garis"
                            xalign 1.0
                            yalign 0.5

                            frame:
                                style "analisis_hitung"

                                text ("%d / %d" % (slot_terisi, jumlah_slot)):
                                    style "analisis_hitung_text"

                    ## Slot kesimpulan: entitas dan jangkar (ARCHITECT 7.7).
                    ## Keadaan dibawa garis tepi (pola yang sama dengan kartu
                    ## kronologi): diam paper-border, kena kursor / aktif
                    ## amber700, aktif + kursor amber500. Isi selalu
                    ## paper_elevated supaya teks tidak berganti latar.
                    hbox:
                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                        xalign 0.5

                        for nama_slot, _wajib in ANALISIS[kasus]["slots"]:
                            $ terpilih = bukti_slot(nama_slot)
                            button:
                                style "analisis_slot_tombol"
                                selected (analisis_slot_aktif == nama_slot)
                                action PilihSlot(nama_slot)

                                frame:
                                    style "analisis_slot_isi"

                                    vbox:
                                        spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                        text _(nama_slot):
                                            style "analisis_slot_nama"

                                        if terpilih is not None:
                                            text BUKTI[terpilih]["judul"] substitute False:
                                                style "analisis_pilihan_slot"
                                        else:
                                            text _("(belum dipilih)"):
                                                style "analisis_slot_kosong"

                    ## Pilihan bukti: hanya bukti milik pemain (daftar_berkas,
                    ## M3). Aktif hanya bila ada slot aktif. Panel tetap satu
                    ## tinggi supaya tata letak tidak melompat saat daftar
                    ## bukti berubah.
                    frame:
                        style "analisis_daftar_garis"
                        ysize 380

                        frame:
                            style "analisis_daftar_panel"

                            vbox:
                                xfill True
                                yfill True
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                fixed:
                                    xfill True
                                    ysize int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])

                                    text _("BUKTI MILIKMU"):
                                        style "analisis_daftar_label"
                                        xalign 0.0
                                        yalign 0.5

                                    if analisis_slot_aktif is not None:
                                        text _("Klik bukti untuk mengisi slot aktif."):
                                            style "analisis_daftar_hitung"
                                            xalign 1.0
                                            yalign 0.5
                                    else:
                                        text _("Pilih slot dulu di atas."):
                                            style "analisis_daftar_hitung"
                                            xalign 1.0
                                            yalign 0.5

                                viewport:
                                    yfill True
                                    scrollbars "vertical"
                                    mousewheel True
                                    draggable True
                                    arrowkeys True

                                    vbox:
                                        xfill True
                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                        for bid, bukti in daftar_berkas():
                                            ## Keadaan dibawa garis tepi: diam
                                            ## paper-border, kena kursor
                                            ## amber700, mati paper-border
                                            ## dengan isi yang menyatu dengan
                                            ## lembar dan teks redup. Isi
                                            ## tombol tetap paper_elevated
                                            ## supaya judul tidak pernah duduk
                                            ## di atas warna terang.
                                            button:
                                                style "analisis_bukti_tombol"
                                                tooltip bukti["deskripsi"]
                                                sensitive (analisis_slot_aktif is not None)
                                                action SetSlotBukti(analisis_slot_aktif, bid)

                                                frame:
                                                    style "analisis_bukti_isi"

                                                    text bukti["judul"] substitute False:
                                                        style "analisis_bukti_tombol_text"

                    ## Footer: aksi sekunder kiri, aksi utama kanan. `Simpulkan`
                    ## hanya muncul saat semua slot terisi (pola sama dengan
                    ## `Periksa` di kronologi); selama belum, teks redup
                    ## menjelaskan syaratnya.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        hbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                            textbutton _("Berkas"):
                                style "analisis_button"
                                action Return(SURVEI_BERKAS)

                            textbutton _("Keluar"):
                                style "analisis_button"
                                action Return(None)

                        if pilihan_lengkap():
                            textbutton _("Simpulkan"):
                                style "analisis_primary"
                                xalign 1.0
                                yalign 0.5
                                ## SimpulkanAnalisis menunda evaluasi sampai
                                ## tombol diklik (jangan pakai `Return(proses_
                                ## analisis())`: argumen aksi dievaluasi tiap
                                ## restart_interaction, bukan saat klik).
                                action SimpulkanAnalisis()
                        else:
                            text _("Isi semua slot untuk menyimpulkan."):
                                style "analisis_petunjuk_periksa"
                                xalign 1.0
                                yalign 0.5


## Saat rasionalitas rendah (M7.3), opsi bertanda "~" disembunyikan; layar ini
## tidak menampilkan daftar opsi bertanda karena pilihan analisis datang dari
## bukti pemain, bukan daftar opsi terpisah. Konten kasus memakai opsi_analisis()
## di syarat tombol dialognya sendiri.


## Latar penuh: tinta `background` dengan padding halaman, lembar kertas di
## dalamnya. Lembar memakai dua lapis (luar paper-border, dalam paper) supaya
## tepinya terbaca tanpa shadow.
style analisis_latar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style analisis_lembar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xfill True
    yfill True

style analisis_lembar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))
    xfill True
    yfill True

style analisis_eyebrow is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label menu utama; belum ada token tracking.
    kerning 2.0

style analisis_title is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style analisis_help is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Penghitung `terisi / total`: angka mono 34px di kotak kertas terangkat.
style analisis_hitung_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)

style analisis_hitung is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])

style analisis_hitung_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

## Slot kesimpulan: 568 lebar (sama dengan kartu kronologi). Garis tepi luar
## membawa keadaan; isi di lapis dalam tetap paper_elevated.
style analisis_slot_tombol is button:
    xsize 568
    padding (4, 4, 4, 4)
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    selected_idle_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    selected_hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)

style analisis_slot_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True
    yfill True

style analisis_slot_nama is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style analisis_pilihan_slot is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    ## Jarak baris 4px; belum ada token line-height yang dipakai di sini.
    line_spacing 4

style analisis_slot_kosong is analisis_pilihan_slot:
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Panel "BUKTI MILIKMU": garis luar paper-border + isi paper-elevated.
style analisis_daftar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style analisis_daftar_panel is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True
    yfill True

style analisis_daftar_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style analisis_daftar_hitung is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Tombol bukti di daftar. Keadaan dibawa garis tepi (pola kartu kronologi):
##   diam        paper-border
##   kena kursor amber700
##   mati        paper-border, isi menyatu lembar, teks redup
## `yminimum` dan padding vertikal 12px: isi satu baris tetap di atas target
## sentuh 48px dan tidak menyisakan pita warna garis di bawah isi.
style analisis_bukti_tombol is button:
    xfill True
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    padding (2, 2, 2, 2)
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    insensitive_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)

style analisis_bukti_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True

style analisis_bukti_tombol_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    ## Redup saat mati, tetap 7:1 lawan isi kotak: keterangan "pilih slot
    ## dulu" tidak boleh jadi teks yang tak terbaca.
    insensitive_color TOKEN_PRIMITIVE_COLOR_INK__600

style analisis_petunjuk_periksa is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Tombol sekunder di atas kertas: bidang paper-border, hover tinta ink600
## dengan teks paper-50 (kontras tetap tinggi).
style analisis_button is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)

style analisis_button_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_PRIMITIVE_COLOR_PAPER__50

## Tombol utama `Simpulkan`: amber700 dengan teks putih (7.0:1), hover amber500
## dengan teks ink950 - satu-satunya bidang amber besar di layar.
style analisis_primary is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)
    insensitive_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)

style analisis_primary_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_FOREGROUND
    insensitive_color TOKEN_PRIMITIVE_COLOR_INK__600
