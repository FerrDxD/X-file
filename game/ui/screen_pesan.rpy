## Layar pesan (FR-17, M6.1; ARCHITECT 7.8). Menampilkan riwayat_pesan sebagai
## gelembung chat. Nyaman di layar kecil: viewport bisa digulir lewat mouse,
## sentuhan, dan keyboard; tombol tutup berukuran sentuh (pola M3, 48px).
##
## Sejak 2026-12-08 layar ini TIDAK lagi dibuka dari papan: ponsel membuka
## konfirmasi menyerah (`screen_konfirmasi_menyerah.rpy`) lalu jalur
## `c01_b8_menyerah`. Layar dipertahankan karena `riwayat_pesan` masih dipakai
## prolog dan indikator panggilan; tidak ada pemanggil lain.
##
## Desain ulang (2026-12-08): dari "daftar teks datar" menjadi riwayat percakapan
## yang terstruktur — tiap pesan sebagai gelembung permukaan terangkat di atas
## latar tinta, label pengirim di atas gelembungnya. Pesan telepon diberi penanda
## panggilan. Sumber data (riwayat_terbalik, label_percakapan), substitute False,
## dan protokol Return() persis seperti sebelumnya. Semua warna/ukuran dari
## game/ui/tokens.rpy (M1.5); tanpa aset, bayangan, gradien.
##
## Semua teks yang berasal dari data konten (pengirim, isi pesan) tampil dengan
## substitute False lewat label_percakapan() — tanpa interpolasi aktif (temuan
## tinjauan M6; konsisten dengan pola bukti M3).

screen pesan():
    modal True

    frame:
        style "pesan_frame"

        vbox:
            xfill True
            yfill True
            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

            ## Kepala riwayat: judul + garis pemisah tinta.
            vbox:
                xfill True
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                text _("Pesan"):
                    style "pesan_judul"

                frame:
                    style "pesan_pemisah"

            if not riwayat_pesan:

                ## Kosong: panel, bukan teks telanjang.
                frame:
                    style "pesan_kosong"

                    text _("Belum ada pesan."):
                        style "pesan_kosong_isi"

            else:

                viewport:
                    yfill True
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    arrowkeys True

                    vbox:
                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                        for jenis, pengirim, teks in riwayat_terbalik():

                            vbox:
                                xfill True
                                spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                ## Label pengirim di atas gelembung: "Panggilan —
                                ## Nama" untuk telepon, hanya nama untuk pesan.
                                text label_percakapan(jenis, pengirim) substitute False:
                                    style "pesan_pengirim"

                                frame:
                                    style "pesan_gelembung"

                                    text teks substitute False:
                                        style "pesan_isi"

            ## Tutup = satu-satunya aksi; aksen amber agar jelas jalan keluar.
            textbutton _("Tutup"):
                style "pesan_tutup"
                action Return()


## Indikator selama panggilan: hanya teks, tanpa sprite koordinator (AGENTS 7.1).
screen panggilan(pengirim="koordinator"):
    zorder 100

    ## Garis tepi (perbaikan 2026-12-07): isi #1E2128 sama dengan latar adegan
    ## b2/b3/b6 yang memakai INK__800 = #1E2128 (1.00:1), jadi indikator ini
    ## hilang di adegan-adegan itu. Pola sama dengan dialog_garis di screens.rpy.
    frame:
        style "panggilan_garis"

        frame:
            style "panggilan_frame"

            text label_percakapan("telepon", pengirim) substitute False:
                style "panggilan_teks"


## Gaya #######################################################################

style pesan_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style pesan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG

## Garis pemisah di bawah judul: ink-400 (5.81:1 lawan latar) supaya terbaca
## sebagai garis, bukan border #2C303A yang hanya 1.37:1. Lebar 160 dan tebal 2
## tidak punya padanan token hari ini — ditandai, mengikuti pola layar lain
## (screen_meters.rpy, screen_kronologi.rpy).
style pesan_pemisah is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_INK__400)
    xsize 160
    ysize 2

## Gelembung pesan: permukaan terangkat di atas latar tinta; lebar mengikuti isi,
## tidak meluber (xfill False). Tanpa bayangan — kedalaman dari lapisan warna.
style pesan_gelembung is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

style pesan_pengirim is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PRIMARY

style pesan_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND

## Panel kosong.
style pesan_kosong is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    xpadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    xfill True

style pesan_kosong_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND

## Tombol tutup: aksen amber, tinggi target sentuh 48px.
style pesan_tutup is button:
    background Solid(TOKEN_COMPONENT_BUTTON_BG)
    hover_background Solid(TOKEN_COMPONENT_BUTTON_HOVER_BG)
    yminimum int(TOKEN_COMPONENT_BUTTON_MIN_HEIGHT[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xalign 1.0

style pesan_tutup_text is button_text:
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])

style panggilan_garis is frame:
    background TOKEN_PRIMITIVE_COLOR_INK__400
    padding (1, 1, 1, 1)
    xalign 0.5
    yalign 0.0
    yoffset 64

style panggilan_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

style panggilan_teks is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
