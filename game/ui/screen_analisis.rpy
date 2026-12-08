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
## Desain ulang (2026-12-08): dari "kotak gelap + daftar vertikal" menjadi lembar
## arsip dossier (kertas di atas meja tinta, aturan Paper-over-Ink). Slot
## kesimpulan jadi kartu besar di kiri, daftar bukti jadi kolom sempit di kanan,
## sehingga relasi "pilih bukti lalu isi slot" terbaca tanpa penjelasan. Aksi,
## protokol Return, dan kepekaan (sensitive) persis seperti sebelumnya. Semua
## warna/ukuran dari game/ui/tokens.rpy (M1.5); tanpa aset, bayangan, gradien.
##
## Keadaan slot dan bukti tetap dibawa garis tepi (perbaikan 2026-12-07): bidang
## SURFACE #14161A di atas latar BACKGROUND #0B0C0E hanya 1.08:1, jadi status
## aktif/mati harus datang dari garis, bukan dari warna isi.

## Lebar lembar dan tinggi konten. Geometri tanpa padanan token hari ini —
## ditandai, mengikuti pola PERINGATAN_LEBAR_KARTU (screen_peringatan.rpy).
define ANALISIS_LEBAR_LEMBAR = 1600
define ANALISIS_GARIS_TEPI = 2
define ANALISIS_LEBAR_TAB = ANALISIS_LEBAR_LEMBAR - 96
define ANALISIS_TINGGI_LEMBAR = 800
## Lebar kolom bukti di kanan lembar.
define ANALISIS_LEBAR_BUKTI = 456

screen analisis(kasus):

    modal True

    $ mulai_analisis(kasus)

    frame:
        style "analisis_meja"

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 0

            ## Tab arsip yang "menonjol" di atas lembar.
            frame:
                style "analisis_tab_garis"

                frame:
                    style "analisis_tab_kertas"

            ## Lembar: lapis luar bergaris kertas, lapis dalam kertas.
            frame:
                style "analisis_lembar_garis"

                frame:
                    style "analisis_lembar_kertas"

                    vbox:
                        xfill True
                        yfill True
                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                        ## Kepala lembar.
                        vbox:
                            xfill True
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                            text "INVESTIGASI HAL MISTIS (IHM)":
                                style "analisis_label_lembaga"

                            text _("Analisis Kasus"):
                                style "analisis_judul"

                        ## Dua kolom: slot kesimpulan (kiri, dominan) dan daftar
                        ## bukti milik pemain (kanan, sempit).
                        hbox:
                            xfill True
                            yfill True
                            spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                            ## Kolom slot kesimpulan. Klik slot untuk menjadikan
                            ## aktif; bukti berikutnya yang dipilih masuk ke sini.
                            vbox:
                                xfill True
                                yfill True
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                                label _("SIMPULAN — klik slot, lalu pilih bukti"):
                                    style "analisis_label_kolom"

                                for nama, _wajib in ANALISIS[kasus]["slots"]:
                                    $ terpilih = bukti_slot(nama)
                                    button:
                                        style "analisis_slot_tombol"
                                        selected (analisis_slot_aktif == nama)
                                        action PilihSlot(nama)

                                        frame:
                                            style "analisis_slot_isi"

                                            vbox:
                                                xfill True
                                                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                                text _(nama):
                                                    style "analisis_slot_nama"

                                                if terpilih is not None:
                                                    text BUKTI[terpilih]["judul"] substitute False:
                                                        style "analisis_pilihan_slot"
                                                else:
                                                    text _("(belum dipilih)"):
                                                        style "analisis_slot_kosong"

                            ## Pemisah kolom: garis lipatan kertas, bukan ruang kosong.
                            frame:
                                style "analisis_pemisah"

                            ## Kolom bukti: hanya bukti milik pemain
                            ## (daftar_berkas, M3). Aktif hanya bila ada slot aktif.
                            vbox:
                                xsize ANALISIS_LEBAR_BUKTI
                                yfill True
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                label _("BUKTI KAMU"):
                                    style "analisis_label_kolom"

                                viewport:
                                    yfill True
                                    scrollbars "vertical"
                                    mousewheel True
                                    draggable True
                                    arrowkeys True

                                    vbox:
                                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                        for bid, bukti in daftar_berkas():
                                            button:
                                                style "analisis_bukti_tombol"
                                                tooltip bukti["deskripsi"]
                                                sensitive (analisis_slot_aktif is not None)
                                                action SetSlotBukti(analisis_slot_aktif, bid)

                                                frame:
                                                    style "analisis_bukti_isi"

                                                    text bukti["judul"] substitute False:
                                                        style "analisis_bukti_tombol_text"

                        ## Baris aksi: Simpulkan (aksen amber) didahulukan;
                        ## Berkas dan Keluar sebagai aksi sekunder.
                        hbox:
                            xfill True
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                            textbutton _("Simpulkan"):
                                style "analisis_tombol_utama"
                                sensitive pilihan_lengkap()
                                ## Return hasil agar konten menerima "benar"/
                                ## "sebagian"/"salah" dan bisa melanjutkan ke
                                ## penyelesaian. proses_analisis() juga menyimpan
                                ## hasil ke hasil_analisis (M8.1).
                                ## SimpulkanAnalisis menunda evaluasi sampai
                                ## tombol diklik (jangan pakai
                                ## `Return(proses_analisis())`: argumen aksi
                                ## dievaluasi tiap restart_interaction, bukan
                                ## saat klik).
                                action SimpulkanAnalisis()

                            textbutton _("Berkas"):
                                style "analisis_tombol_sekunder"
                                action Return(SURVEI_BERKAS)

                            textbutton _("Keluar"):
                                style "analisis_tombol_sekunder"
                                action Return(None)


## Saat rasionalitas rendah (M7.3), opsi bertanda "~" disembunyikan; layar ini
## tidak menampilkan daftar opsi bertanda karena pilihan analisis datang dari
## bukti pemain, bukan daftar opsi terpisah. Konten kasus memakai opsi_analisis()
## di syarat tombol dialognya sendiri.


## Gaya #######################################################################

## Meja tinta di belakang lembar.
style analisis_meja is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

## Tab arsip: lapis luar bergaris paper-border, lapis dalam kertas.
style analisis_tab_garis is frame:
    background TOKEN_COMPONENT_DOSSIER_CARD_BORDER
    padding (ANALISIS_GARIS_TEPI, ANALISIS_GARIS_TEPI, ANALISIS_GARIS_TEPI, ANALISIS_GARIS_TEPI)
    xsize ANALISIS_LEBAR_TAB

style analisis_tab_kertas is frame:
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BG)
    xfill True
    yfill True

## Lapis luar lembar: warna garis tepi kertas.
style analisis_lembar_garis is frame:
    background TOKEN_COMPONENT_DOSSIER_CARD_BORDER
    padding (ANALISIS_GARIS_TEPI, ANALISIS_GARIS_TEPI, ANALISIS_GARIS_TEPI, ANALISIS_GARIS_TEPI)
    xsize ANALISIS_LEBAR_LEMBAR
    ysize ANALISIS_TINGGI_LEMBAR

## Lapis dalam lembar: kertas berkas kasus.
style analisis_lembar_kertas is frame:
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BG)
    xpadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    xfill True
    yfill True

style analisis_label_lembaga is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    ## Cetak tinta di kertas (ink-900), bukan amber (kontras teks kecil).
    color TOKEN_PRIMITIVE_COLOR_PAPER__900
    kerning 2.0

style analisis_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG

## Judul kolom kecil di atas slot dan bukti.
style analisis_label_kolom is gui_label:
    xfill True

style analisis_label_kolom_text is gui_label_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 1.0

## Pemisah kolom: garis lipatan kertas setinggi konten.
style analisis_pemisah is frame:
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BORDER)
    xsize ANALISIS_GARIS_TEPI
    yfill True

## Slot kesimpulan: keadaan dibawa garis (perbaikan 2026-12-07). Diam INK__600
## (2.14:1 lawan latar), aktif INK__400 (5.81:1) lewat selected_idle_background.
## Isi pindah ke lapis dalam `analisis_slot_isi` — pola bingkai tanpa aset.
style analisis_slot_tombol is button:
    background TOKEN_PRIMITIVE_COLOR_INK__600
    selected_idle_background TOKEN_PRIMITIVE_COLOR_INK__400
    padding (2, 2, 2, 2)
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_COMFORTABLE[:-2])

## Isi slot. `yminimum`, bukan `ysize`: isi slot selalu dua baris (nama slot
## 24px + judul bukti atau "(belum dipilih)" 24px, jarak 4px) dan harus tumbuh
## mengikuti isinya tanpa melimpah.
style analisis_slot_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True
    yfill True

style analisis_slot_nama is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PRIMARY

style analisis_pilihan_slot is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND

style analisis_slot_kosong is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    ## Redup tetapi tetap terbaca di atas isi slot (5.81:1 lawan SURFACE).
    color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND

## Tombol bukti di kolom kanan. Keadaan dibawa garis (perbaikan 2026-12-07):
## diam INK__600 (2.14:1), kena kursor INK__400 (5.81:1), mati INK__700 (1.48:1)
## + teks redup. Isi tetap SURFACE supaya teks #D1D5DE tidak pernah duduk di
## atas warna terang.
##
## `yminimum`, bukan `ysize`: judul terpanjang membungkus dua baris dan harus
## tumbuh mengikuti isinya.
style analisis_bukti_tombol is button:
    background TOKEN_PRIMITIVE_COLOR_INK__600
    hover_background TOKEN_PRIMITIVE_COLOR_INK__400
    insensitive_background TOKEN_PRIMITIVE_COLOR_INK__700
    padding (2, 2, 2, 2)
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

## Isi tombol bukti: tetap SURFACE di semua keadaan. Padding vertikal 12px agar
## isi satu baris tetap mencapai target sentuh tanpa menyisakan pita garis.
style analisis_bukti_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xfill True

style analisis_bukti_tombol_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_FOREGROUND
    ## Redup saat mati, tetapi tetap 5.81:1 lawan isi kotak - keterangan
    ## "pilih slot dulu" tidak boleh jadi teks yang tak terbaca.
    insensitive_color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND

## Tombol aksi utama (Simpulkan): aksen amber, tinggi target sentuh 48px.
style analisis_tombol_utama is button:
    background Solid(TOKEN_COMPONENT_BUTTON_BG)
    hover_background Solid(TOKEN_COMPONENT_BUTTON_HOVER_BG)
    insensitive_background None
    yminimum int(TOKEN_COMPONENT_BUTTON_MIN_HEIGHT[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])

style analisis_tombol_utama_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG
    ## Mati (slot belum lengkap) tetap terbaca sebagai label, bukan hilang.
    insensitive_color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND

## Tombol sekunder (Berkas, Keluar): kertas di lembar, garis lipatan sebagai
## bidang; kena kursor jadi kertas terangkat.
style analisis_tombol_sekunder is button:
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BORDER)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    yminimum int(TOKEN_COMPONENT_BUTTON_MIN_HEIGHT[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])

style analisis_tombol_sekunder_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG
    hover_color TOKEN_COMPONENT_DOSSIER_CARD_FG
