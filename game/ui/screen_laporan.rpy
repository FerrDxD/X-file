## Layar laporan kasus (FR-12, M8.2; ARCHITECT 7.10). Tampilan saja (R3):
## membaca laporan_terakhir yang disiapkan selesaikan_kasus(). Tidak ada
## perhitungan ending di sini. Konten memanggilnya setelah penyelesaian:
##     call screen laporan
## lalu mengirim pesan penutup koordinator lewat `$ telepon(...)`.
##
## Semua teks dari data konten (judul ending, teks laporan, temuan) tampil
## dengan substitute False — tanpa interpolasi aktif (pola M3/M6).
## Viewport bisa digulir mouse/sentuh/keyboard untuk laporan panjang.

screen laporan():
    modal True

    frame:
        style "laporan_frame"

        vbox:
            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
            xfill True
            yfill True

            text _("Laporan Kasus"):
                style "laporan_judul"

            if laporan_terakhir is None:
                text _("Belum ada laporan kasus."):
                    style "laporan_isi"
            else:
                viewport:
                    yfill True
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    arrowkeys True

                    vbox:
                        spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                        xfill True

                        text laporan_terakhir["judul"] substitute False:
                            style "laporan_subjudul"

                        text _("Temuan"):
                            style "laporan_label"

                        if laporan_terakhir["temuan"]:
                            for judul in laporan_terakhir["temuan"]:
                                text ("• " + judul) substitute False:
                                    style "laporan_isi"
                        else:
                            text _("Tidak ada temuan tercatat."):
                                style "laporan_isi"

                        text _("Keputusan"):
                            style "laporan_label"

                        text laporan_terakhir["label_cara"] substitute False:
                            style "laporan_isi"

                        text _("Hasil"):
                            style "laporan_label"

                        text laporan_terakhir["teks_laporan"] substitute False:
                            style "laporan_isi"

                        if laporan_terakhir.get("teks_alasan"):
                            text laporan_terakhir["teks_alasan"] substitute False:
                                style "laporan_isi"

            textbutton _("Tutup"):
                style "survei_tombol"
                action Return()


style laporan_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style laporan_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG

style laporan_subjudul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_SEMANTIC_COLOR_PRIMARY

style laporan_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PRIMARY

style laporan_isi is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
