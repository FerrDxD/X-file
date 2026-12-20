## Papan navigasi utama (diminta pemilik 2026-12-02; SPEC-papan-navigasi.md).
## Layar ini hanya tampilan: protokol kawat, biaya pindah, dan pembukaan
## Berkas/Analisis/Pesan ada di core/navigation.rpy. Lokasi berasal dari
## registry LOKASI milik data kasus, bukan literal di sini.
##
## Kontrak mekanik TIDAK berubah: `call screen papan(kasus)` mengembalikan id
## lokasi dari `daftar_lokasi(kasus)` — lokasi milik kasus lain tidak pernah
## tampil, dan lokasi bersyarat yang belum terbuka disembunyikan registry, jadi
## area Y baru muncul setelah syarat area X terpenuhi — atau PAPAN_BERKAS /
## PAPAN_ANALISIS / PAPAN_PESAN / PAPAN_KELUAR. Area aktif (`lokasi_aktif`)
## ditandai "Selesaikan dulu" supaya pemain tahu urutan yang harus dituntaskan.
## Tombol Analisis tetap mati selama `kasus` belum terdaftar di ANALISIS.
## `posisi` di registry LOKASI (kontrak ARCHITECT 7.10) tidak diubah; layar
## menata kartu dalam kisi 2 kolom supaya lokasi yang terbuka selalu rapi tanpa
## tumpang tindih (4 lokasi kasus 1 mengisi penuh kisi 2x2).
##
## Visual dirapikan 2026-12-18 mengikuti layar kronologi/berkas (arah "kertas
## arsip"): lembar `paper` berbingkai `paper-border` di atas latar `background`
## (Paper-over-Ink, DESIGN.md), kartu dan panel `paper_elevated` berbingkai,
## catatan tugas sticky note, stempel progres crimson, amber700 hanya untuk
## aksen (eyebrow, nama lokasi, aksi, judul tindakan, hover). Tanpa aset,
## shadow, gradien. Font dossier + UI saja.
##
## Tata letak 1920x1080: sheet penuh dengan padding halaman, header 140px
## (eyebrow kasus, judul, petunjuk, stempel progres di kanan), isi 660px dua
## kolom (kiri 1160: kisi 2x2 kartu lokasi 568x300; kanan 568: panel tindakan
## dan catatan tugas), footer 48px (‹ Kembali di kiri). Angka tanpa padanan
## token ditandai di komentarnya (pola M1.5).

## Rotasi kecil untuk stempel. Stempel bukan tombol, jadi area sentuh tidak
## terpengaruh; hanya isi visualnya yang diputar.
transform papan_miring(sudut=0.0):
    rotate sudut

screen papan(kasus):

    modal True

    $ lokasi = daftar_lokasi(kasus)
    $ aktif = lokasi_aktif(kasus)
    $ ada_terkunci = len(lokasi_kasus(kasus)) > len(lokasi)
    $ jumlah_bukti = len(bukti_ditemukan)
    $ hasil_simpulan = hasil_analisis.get(kasus, "")
    $ analisis_tersedia = kasus in ANALISIS
    ## Satu sumber untuk judul eyebrow dan kode stempel supaya keduanya
    ## selalu sinkron. Kode diambil dari entri yang sama, bukan dihitung
    ## terpisah dari id kasus.
    $ judul_kasus_papan, kode_kasus_papan = {
        "c01": (_("KASUS 01 — HOTEL JAKARTA BARAT"), "C01"),
        "c02": (_("KASUS 02 — KUYANG DI KAMPUNG BANTEN"), "C02"),
    }.get(kasus, (_("KASUS — BERKAS PENYELIDIKAN"), (kasus or "").upper()))

    frame:
        style "papan_latar"

        frame:
            style "papan_lembar_garis"

            frame:
                style "papan_lembar"

                vbox:
                    xfill True
                    yalign 0.5
                    spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                    ## Header: judul kiri, stempel progres kanan.
                    fixed:
                        xfill True
                        ysize 140

                        ## Lebar teks dibatasi 1460px (1752 lembar - 220
                        ## stempel - 24 jarak - 48 sisa) supaya judul kasus
                        ## yang lebih panjang tidak menabrak stempel. Judul c01
                        ## (30 karakter) dan c02 (35 karakter) tetap satu baris
                        ## pada ukuran eyebrow 16px + kerning 2px.
                        vbox:
                            xalign 0.0
                            yalign 0.5
                            xmaximum 1460
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text judul_kasus_papan:
                                style "papan_eyebrow"
                                xmaximum 1460

                            text _("Papan Investigasi"):
                                style "papan_judul"

                            text _("Pilih lokasi untuk masuk dan menyelidiki — klik atau tekan Enter."):
                                style "papan_petunjuk"
                                xmaximum 1460

                        ## Stempel progres: blok merah solid (STAMP) dengan teks
                        ## putih, sesuai S02 papan(kasus): jumlah bukti yang
                        ## sudah masuk berkas.
                        fixed:
                            xalign 1.0
                            yalign 0.5
                            xysize (220, 112)
                            at papan_miring(-5.0)

                            add Solid(TOKEN_SEMANTIC_COLOR_STAMP):
                                xysize (220, 112)

                            vbox:
                                xalign 0.5
                                yalign 0.5
                                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                text kode_kasus_papan:
                                    style "papan_stempel_judul"

                                text ("%d BUKTI" % jumlah_bukti):
                                    style "papan_stempel_kecil"

                    ## Isi 660px = 912 isi lembar - 140 header - 32 jarak -
                    ## 32 jarak - 48 footer.
                    fixed:
                        xfill True
                        ysize 660

                        hbox:
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                            xfill True
                            yfill True

                            ## Kolom kiri: kisi lokasi (2 kolom, kartu 568x300;
                            ## 2 baris + 1 jarak 24 = 624).
                            vbox:
                                xsize 1160
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                fixed:
                                    xfill True
                                    ysize int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                    text _("LOKASI PENYELIDIKAN"):
                                        style "papan_bagian_label"
                                        xalign 0.0
                                        yalign 0.5

                                    if aktif is not None:
                                        text _("Selesaikan area yang ditandai dulu."):
                                            style "papan_bagian_petunjuk"
                                            xalign 1.0
                                            yalign 0.5
                                    elif ada_terkunci:
                                        text _("Kumpulkan bukti area sebelumnya untuk membuka area berikutnya."):
                                            style "papan_bagian_petunjuk"
                                            xalign 1.0
                                            yalign 0.5
                                    elif kasus in DEBRIEF:
                                        text _("Buka buku Analisis untuk menyimpulkan dan masuk ke debrief."):
                                            style "papan_bagian_petunjuk"
                                            xalign 1.0
                                            yalign 0.5
                                    else:
                                        text _("Semua area sudah tuntas."):
                                            style "papan_bagian_petunjuk"
                                            xalign 1.0
                                            yalign 0.5

                                if not lokasi:
                                    frame:
                                        style "papan_kosong_garis"
                                        ysize 624

                                        frame:
                                            style "papan_kosong_panel"

                                            vbox:
                                                xalign 0.5
                                                yalign 0.5
                                                spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                text _("Belum ada lokasi yang terbuka."):
                                                    style "papan_kosong_judul"
                                                    xalign 0.5

                                                text _("Selesaikan area sebelumnya untuk membuka lokasi berikutnya."):
                                                    style "papan_kosong_isi"
                                                    xalign 0.5
                                else:
                                    vbox:
                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                                        xfill True

                                        for baris in range(0, len(lokasi), 2):
                                            hbox:
                                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                                for kolom in range(2):
                                                    $ indeks = baris + kolom
                                                    if indeks < len(lokasi):
                                                        $ lok = lokasi[indeks]
                                                        $ aktif_ini = aktif is not None and lok["id"] == aktif["id"]
                                                        $ tuntas = lokasi_selesai(lok["id"])
                                                        ## Kartu lokasi: garis luar
                                                        ## paper-border, hover amber700;
                                                        ## isi selalu paper_elevated
                                                        ## supaya teks tidak berganti
                                                        ## latar saat disorot.
                                                        button:
                                                            style "papan_lokasi"
                                                            action Return(lok["id"])

                                                            frame:
                                                                style "papan_lokasi_isi"

                                                                fixed:
                                                                    xfill True
                                                                    yfill True

                                                                    ## Nomor indeks 56px
                                                                    ## (bukan target sentuh;
                                                                    ## hanya penanda).
                                                                    frame:
                                                                        style "papan_lokasi_nomor"
                                                                        xpos 0
                                                                        ypos 0

                                                                        text ("%02d" % (indeks + 1)):
                                                                            style "papan_lokasi_nomor_angka"

                                                                    if aktif_ini:
                                                                        text _("SELESAIKAN DULU"):
                                                                            style "papan_lokasi_status_aktif"
                                                                            xpos 68
                                                                            ypos 16
                                                                    elif tuntas:
                                                                        text _("SELESAI"):
                                                                            style "papan_lokasi_status_tuntas"
                                                                            xpos 68
                                                                            ypos 16
                                                                    else:
                                                                        text _("LOKASI PENYELIDIKAN"):
                                                                            style "papan_lokasi_label"
                                                                            xpos 68
                                                                            ypos 16

                                                                    vbox:
                                                                        xsize 512
                                                                        xalign 0.0
                                                                        yalign 0.5
                                                                        spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                                        text lok["nama"] substitute False:
                                                                            style "papan_lokasi_nama"

                                                                        if aktif_ini:
                                                                            text _("Selesaikan dulu area ini sebelum area berikutnya terbuka."):
                                                                                style "papan_lokasi_ket"
                                                                        elif tuntas:
                                                                            text _("Area ini sudah tuntas. Klik untuk meninjau ulang."):
                                                                                style "papan_lokasi_ket"
                                                                        else:
                                                                            text _("Klik untuk masuk dan menyelidiki area ini."):
                                                                                style "papan_lokasi_ket"

                                                                    if aktif_ini:
                                                                        text _("Masuk ke area ini →"):
                                                                            style "papan_lokasi_aksi"
                                                                            xpos 0
                                                                            yalign 1.0
                                                                    else:
                                                                        text _("Tinjau ulang →"):
                                                                            style "papan_lokasi_aksi"
                                                                            xpos 0
                                                                            yalign 1.0

                            ## Kolom kanan: panel tindakan + catatan tugas.
                            ## 568 = 1752 lebar isi lembar - 1160 kiri - 24 jarak.
                            vbox:
                                xsize 568
                                yfill True
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                vbox:
                                    xfill True
                                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                    fixed:
                                        xfill True
                                        ysize int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                        text _("TINDAKAN"):
                                            style "papan_bagian_label"
                                            xalign 0.0
                                            yalign 0.5

                                        text _("Berkas, analisis, telepon."):
                                            style "papan_bagian_petunjuk"
                                            xalign 1.0
                                            yalign 0.5

                                    ## Panel tindakan: garis luar paper-border +
                                    ## isi paper-elevated. Tiga baris aksi setinggi
                                    ## tetap 120px supaya tata letak tidak melompat
                                    ## saat status simpulan berubah.
                                    frame:
                                        style "papan_tindakan_garis"

                                        frame:
                                            style "papan_tindakan_panel"

                                            vbox:
                                                xfill True
                                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                                ## Analisis: halaman buku lama.
                                                ## Tetap mati selama kasus belum
                                                ## terdaftar di ANALISIS.
                                                button:
                                                    style "papan_aksi"
                                                    sensitive analisis_tersedia
                                                    action Return(PAPAN_ANALISIS)

                                                    frame:
                                                        style "papan_aksi_isi"

                                                        fixed:
                                                            xfill True
                                                            yfill True

                                                            vbox:
                                                                xalign 0.0
                                                                yalign 0.5
                                                                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                                                text _("ANALISIS BUKTI"):
                                                                    style "papan_aksi_judul"

                                                                if hasil_simpulan == "":
                                                                    text _("Simpulan: belum ada."):
                                                                        style "papan_aksi_ket"
                                                                elif hasil_simpulan == "benar":
                                                                    text _("Simpulan: Benar"):
                                                                        style "papan_aksi_ket"
                                                                elif hasil_simpulan == "sebagian":
                                                                    text _("Simpulan: Sebagian"):
                                                                        style "papan_aksi_ket"
                                                                else:
                                                                    text _("Simpulan: Salah"):
                                                                        style "papan_aksi_ket"

                                                            if analisis_tersedia:
                                                                text _("Buka halaman →"):
                                                                    style "papan_aksi_buka"
                                                                    xalign 1.0
                                                                    yalign 0.5
                                                            else:
                                                                text _("Belum tersedia."):
                                                                    style "papan_aksi_mati"
                                                                    xalign 1.0
                                                                    yalign 0.5

                                                ## Berkas kasus: bukti fisik dan
                                                ## kesaksian yang sudah ditemukan.
                                                button:
                                                    style "papan_aksi"
                                                    action Return(PAPAN_BERKAS)

                                                    frame:
                                                        style "papan_aksi_isi"

                                                        fixed:
                                                            xfill True
                                                            yfill True

                                                            vbox:
                                                                xalign 0.0
                                                                yalign 0.5
                                                                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                                                text _("BERKAS KASUS"):
                                                                    style "papan_aksi_judul"

                                                                text ("Bukti ditemukan: %d" % jumlah_bukti):
                                                                    style "papan_aksi_ket"

                                                            text _("Buka berkas →"):
                                                                style "papan_aksi_buka"
                                                                xalign 1.0
                                                                yalign 0.5

                                                ## Telepon: jalur menghentikan kasus
                                                ## (permintaan pemilik 2026-12-08).
                                                ## Nilai kawat PAPAN_PESAN
                                                ## dipertahankan; isinya bukan
                                                ## riwayat pesan.
                                                button:
                                                    style "papan_aksi"
                                                    action Return(PAPAN_PESAN)

                                                    frame:
                                                        style "papan_aksi_isi"

                                                        fixed:
                                                            xfill True
                                                            yfill True

                                                            vbox:
                                                                xalign 0.0
                                                                yalign 0.5
                                                                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                                                text _("TELEPON"):
                                                                    style "papan_aksi_judul"

                                                                text _("Koordinator"):
                                                                    style "papan_aksi_ket"

                                                            text _("Lapor →"):
                                                                style "papan_aksi_buka"
                                                                xalign 1.0
                                                                yalign 0.5

                                ## Catatan tugas: pengingat mekanik, bukan teks
                                ## cerita. Selotip paper-border di tepi atas.
                                frame:
                                    style "papan_catatan"
                                    yfill True

                                    fixed:
                                        xfill True
                                        yfill True

                                        add Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER):
                                            xalign 0.5
                                            ypos 0
                                            xysize (96, 12)

                                        vbox:
                                            xpos 24
                                            yalign 0.5
                                            xsize 520
                                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                            text _("CATATAN TUGAS"):
                                                style "papan_catatan_judul"

                                            text _("Selesaikan area yang ditandai dulu, kumpulkan buktinya, lalu buka buku untuk menyimpulkan."):
                                                style "papan_catatan_isi"

                    ## Footer: tombol kembali di kiri.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        textbutton _("‹ Kembali"):
                            style "papan_button"
                            xalign 0.0
                            yalign 0.5
                            action Return(PAPAN_KELUAR)


## Latar penuh: tinta `background` dengan padding halaman, lembar kertas di
## dalamnya. Lembar memakai dua lapis (luar paper-border, dalam paper) supaya
## tepinya terbaca tanpa shadow.
style papan_latar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style papan_lembar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xfill True
    yfill True

style papan_lembar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]),
             int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]))
    xfill True
    yfill True

style papan_eyebrow is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Kerning 2px mengikuti label menu utama; belum ada token tracking.
    kerning 2.0

style papan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style papan_petunjuk is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Label bagian di atas kolom (LOKASI PENYELIDIKAN / TINDAKAN).
style papan_bagian_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style papan_bagian_petunjuk is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Stempel progres: blok STAMP dengan teks putih.
style papan_stempel_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_PRIMITIVE_FONTSIZE_LG[:-2])
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    text_align 0.5

style papan_stempel_kecil is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_PRIMITIVE_FONTSIZE_XS[:-2])
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    text_align 0.5

## Kartu lokasi 568x300: 2 kolom + 1 jarak 24 = 1160, lebar isi kolom kiri.
style papan_lokasi is button:
    xsize 568
    ysize 300
    padding (4, 4, 4, 4)
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)

style papan_lokasi_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    xfill True
    yfill True

## Nomor lokasi: kotak 56px (bukan target sentuh; hanya penanda). Bidang
## paper-border dengan angka tinta; bukan aksen amber.
style papan_lokasi_nomor is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    xminimum 56
    yminimum 56
    padding (0, 0, 0, 0)

style papan_lokasi_nomor_angka is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_CODE
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    xalign 0.5
    yalign 0.5

style papan_lokasi_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

## Status kartu: area aktif memakai aksen amber, area tuntas redup.
style papan_lokasi_status_aktif is papan_lokasi_label:
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style papan_lokasi_status_tuntas is papan_lokasi_label:
    color TOKEN_PRIMITIVE_COLOR_INK__600

style papan_lokasi_nama is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    ## Jarak baris 4px; belum ada token line-height yang dipakai di sini.
    line_spacing 4

style papan_lokasi_ket is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    line_spacing 4

style papan_lokasi_aksi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

## Keadaan kosong di dalam kolom lokasi.
style papan_kosong_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style papan_kosong_panel is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    padding (0, 0, 0, 0)
    xfill True
    yfill True

style papan_kosong_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    text_align 0.5

style papan_kosong_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    text_align 0.5

## Panel tindakan: garis luar paper-border + isi paper-elevated.
style papan_tindakan_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style papan_tindakan_panel is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True

## Baris aksi setinggi 120px (di atas target sentuh 48px). Garis tepi membawa
## keadaan: diam paper-border, kena kursor amber700, mati paper-border dengan
## teks redup. Isi selalu paper_elevated supaya teks tidak duduk di bidang
## terang.
style papan_aksi is button:
    xfill True
    ysize 120
    padding (2, 2, 2, 2)
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    insensitive_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)

style papan_aksi_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True
    yfill True

style papan_aksi_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    insensitive_color TOKEN_PRIMITIVE_COLOR_INK__600

style papan_aksi_ket is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style papan_aksi_buka is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style papan_aksi_mati is papan_aksi_buka:
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Catatan tugas: sticky note kuning (token sticky note), sudut tegas, tanpa
## bayangan; selotip paper-border di tepi atas menjadi "perekat" visual.
style papan_catatan is frame:
    background Solid(TOKEN_COMPONENT_STICKY_NOTE_BG)
    padding (0, 0, 0, 0)
    xfill True
    yfill True

style papan_catatan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    kerning 2.0

style papan_catatan_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    line_spacing 4

## Tombol sekunder di atas kertas: bidang paper-border, hover tinta ink600
## dengan teks paper-50 (kontras tetap tinggi).
style papan_button is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)

style papan_button_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_PRIMITIVE_COLOR_PAPER__50
