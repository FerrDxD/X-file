# Layar peringatan konten (FR-01, task M1.3).
#
# Rancangan: peringatan.html (warna & struktur) + peringatan.jpg (tampilan penuh).
# Catatan: peringatan.html TIDAK lengkap - berhenti di tengah baris ke-69 - jadi
# teks lengkap dan tampilan tombol diambil dari peringatan.jpg.
#
# Semua warna dan ukuran di berkas ini dibaca dari game/ui/tokens.rpy — hasil
# tools/gen_tokens.py dari design-token.json. Tidak ada nilai warna/ukuran yang
# ditulis langsung (aturan M1.5 di MILESTONES.md). Angka yang TIDAK punya padanan
# token ditandai di komentar masing-masing, bukan dirahasiakan.
#
# Peringatan ini tidak boleh dihapus atau dilemahkan (AGENTS.md bagian 7.2,
# PRD bagian 10). Interaksi pemain di layar ini sekaligus menjadi interaksi
# pertama yang membuat audio bisa berbunyi di build web (ARCHITECT bagian 3).
# Pola pemanggilan: ARCHITECT bagian 7.9.
#
# Catatan teknis: token berbentuk string ("48px") sementara sebagian properti
# Ren'Py butuh angka, jadi dipakai int(TOKEN_...[:-2]). Ekspresi ini dievaluasi
# saat layar/gaya dipakai, bukan saat berkas ini di-init — itu penting karena
# berkas ini diurutkan sebelum tokens.rpy pada prioritas init yang sama.
#
# API yang dipakai di sini sudah diverifikasi ke dokumentasi Ren'Py 8.5.3:
# Frame(displayable, Borders(left, top, right, bottom)) untuk bidang berwarna
# rata; properti teks italic/bold/kerning/line_leading; textalign (float).

## Nilai yang diukur dari peringatan.jpg dan tidak punya padanan token:
## lebar kartu (1240), ketebalan garis tepi dalam (2px, rancangan 1.5px), tinggi
## tab (memakai token), dan lebar dua tombol. Ditandai di sini supaya saat token
## geometri diputuskan (M1.5), daftar yang perlu diganti jelas.
define PERINGATAN_LEBAR_KARTU = 1240
define PERINGATAN_GARIS_TEPI = 2
define PERINGATAN_LEBAR_TOMBOL_KELUAR = 470
define PERINGATAN_LEBAR_TOMBOL_LANJUT = 646

screen peringatan_konten():

    frame:
        background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
        xfill True
        yfill True

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 0

            ## Tab arsip: berkas yang "menonjol" di atas kartu. Lebarnya
            ## menyempit 48px per sisi, mengikuti left-6/right-6 pada HTML.
            frame:
                style "peringatan_tab"

            ## Kartu. Lapis luar memakai warna garis tepi, lapis dalam kertas,
            ## sehingga terbentuk garis tipis di sekeliling kartu — cara Ren'Py
            ## membuat bingkai tanpa aset gambar (Frame + Borders, terverifikasi
            ## ke dokumentasi).
            frame:
                style "peringatan_kartu_garis"

                frame:
                    style "peringatan_kartu_kertas"

                    vbox:
                        xfill True
                        spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                        ## Kepala kartu: label lembaga + judul di kiri, lencana
                        ## 17+ di kanan.
                        hbox:
                            xfill True
                            yalign 0.0
                            spacing int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

                            vbox:
                                xalign 0.0
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                                text "INVESTIGASI HAL MISTIS (IHM)":
                                    style "peringatan_label"

                                text "PERINGATAN KONTEN — KLASIFIKASI 17+":
                                    style "peringatan_judul"

                            frame:
                                style "peringatan_lencana"
                                yalign 0.0

                                text "17+":
                                    style "peringatan_lencana_teks"

                        ## Isi peringatan.
                        text "Berkas kasus dalam permainan ini memuat tema dewasa yang bersifat sensitif, meliputi:":
                            style "peringatan_isi"

                        vbox:
                            xalign 0.0
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                            text "•  Horor psikologis dan gangguan supranormal.":
                                style "peringatan_isi"

                            text "•  Kematian, pembunuhan, serta kekerasan seksual yang disiratkan dalam narasi dan arsip penyelidikan.":
                                style "peringatan_isi"

                            text "•  Efek visual (lampu berkedip, getar layar) dan suara mendadak.":
                                style "peringatan_isi"

                        text "Seluruh tokoh, lokasi, dan kejadian adalah fiksi. Disarankan menggunakan penyuara telinga (earphone/headphone) untuk pengalaman terbaik.":
                            style "peringatan_catatan"

                        ## Tombol: Keluar (gelap) di kiri, Lanjutkan (amber) di
                        ## kanan — urutan dan warna mengikuti peringatan.jpg.
                        hbox:
                            xfill True
                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
                            yalign 1.0

                            textbutton _("Keluar"):
                                action MainMenu()
                                style "peringatan_tombol_keluar"
                                xsize PERINGATAN_LEBAR_TOMBOL_KELUAR

                                # Keluar = kembali ke menu utama, bukan menghentikan
                                # proses. Di build web Quit() bisa tidak berfungsi
                                # (ARCHITECT bagian 3), sementara PRD bagian 10 hanya
                                # meminta "pilihan untuk keluar".

                            textbutton _("Saya Mengerti & Lanjutkan"):
                                action Return()
                                style "peringatan_tombol_lanjut"
                                xsize PERINGATAN_LEBAR_TOMBOL_LANJUT


## Gaya #######################################################################

## Wadah kartu. Margin/padding hanya boleh properti gaya, jadi ukuran kartu dan
## garis tepi diletakkan di sini, bukan pada pernyataan layar.
style peringatan_tab is frame:
    background TOKEN_PRIMITIVE_COLOR_PAPER__200
    xsize (PERINGATAN_LEBAR_KARTU - int(TOKEN_PRIMITIVE_SPACING__12[:-2]) * 2)
    ysize int(TOKEN_PRIMITIVE_SPACING__8[:-2])

## Lapis luar kartu: warnanya garis tepi kertas, ketebalannya
## PERINGATAN_GARIS_TEPI (2px; rancangan HTML memakai 1.5px).
## CATATAN PENTING (pelajaran dari dua blocker boot sebelumnya): properti gaya
## `padding` HANYA menerima tuple 2 atau 4 item, bukan integer. Untuk nilai
## tunggal pakai xpadding/ypadding.
style peringatan_kartu_garis is frame:
    background TOKEN_COMPONENT_DOSSIER_CARD_BORDER
    padding (PERINGATAN_GARIS_TEPI, PERINGATAN_GARIS_TEPI, PERINGATAN_GARIS_TEPI, PERINGATAN_GARIS_TEPI)
    xsize PERINGATAN_LEBAR_KARTU

## Lapis dalam kartu: kertas berkas kasus.
style peringatan_kartu_kertas is frame:
    background TOKEN_COMPONENT_DOSSIER_CARD_BG
    padding (int(TOKEN_SEMANTIC_SPACING_SECTION[:-2]), int(TOKEN_SEMANTIC_SPACING_PAGE[:-2]))

style peringatan_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    kerning 2.0

## Judul memakai Merriweather: font serif proyek, pengganti Roboto Slab pada
## rancangan (font proyek yang tersedia; menambah font baru = keputusan pemilik).
style peringatan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    bold True
    color TOKEN_COMPONENT_DOSSIER_CARD_FG
    kerning 1.0

style peringatan_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG
    textalign 0.0
    line_leading 6

## Catatan miring di bawah daftar (italic; sifat font, bukan aset).
style peringatan_catatan is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG
    italic True
    textalign 0.0
    line_leading 6

## Lencana 17+: latar merah, teks putih, sudut membulat tidak tersedia tanpa
## aset (ditandai).
style peringatan_lencana is frame:
    background TOKEN_SEMANTIC_COLOR_DANGER
    padding (int(TOKEN_PRIMITIVE_SPACING__2[:-2]), int(TOKEN_PRIMITIVE_SPACING__4[:-2]))
    xsize int(TOKEN_PRIMITIVE_SPACING__16[:-2])
    ysize int(TOKEN_PRIMITIVE_SPACING__16[:-2])

style peringatan_lencana_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    textalign 0.5

## Tombol Keluar: permukaan gelap, teks terang.
style peringatan_tombol_keluar is button:
    background TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED
    hover_background TOKEN_PRIMITIVE_COLOR_INK__600
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xpadding int(TOKEN_PRIMITIVE_SPACING__6[:-2])

style peringatan_tombol_keluar_teks is button_text:
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_FOREGROUND
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])

## Tombol Lanjutkan: amber aksen, teks gelap. Tinggi mengikuti target sentuh
## minimum 48px (PRD bagian 9): font 24px + padding 12px = 48px.
style peringatan_tombol_lanjut is button:
    background TOKEN_COMPONENT_BUTTON_BG
    hover_background TOKEN_COMPONENT_BUTTON_HOVER_BG
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xpadding int(TOKEN_PRIMITIVE_SPACING__6[:-2])

style peringatan_tombol_lanjut_teks is button_text:
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])