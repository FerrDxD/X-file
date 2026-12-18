## Layar survei lokasi (FR-05, M3.1). Setiap hotspot adalah tombol transparan
## dengan area koordinat 1920x1080 (gui.init di gui.rpy). Hanya hotspot yang lolos
## syarat yang tampil. Hasil dikembalikan lewat Return: id hotspot, atau konstanta
## protokol survei (SURVEI_BERKAS/SURVEI_LILY/SURVEI_KELUAR) yang dimiliki
## core/investigation.rpy — bukan literal di sini (laporan arsitektur 2026-12-01,
## kandidat 4). Nilai kawatnya tetap sama: id hotspot, "berkas", "lily", "keluar".
##
## Kontrak mekanik TIDAK berubah: loop `daftar_hotspot(lokasi)` dan area
## hotspot tetap sama, tombol bersama tetap memakai `Return(SURVEI_*)`.
##
## Visual dirapikan 2026-12-18 mengikuti arah "kertas arsip" (layar kronologi,
## berkas, papan, laporan): tombol bersama (Tanya Lily, Berkas, Kembali)
## diletakkan di slip kertas `paper_elevated` berbingkai `paper-border` di atas
## adegan lokasi. Hotspot tetap transparan; sorotan hover tidak berubah. Tombol
## memakai bidang `paper-border` dengan teks tinta kertas, hover tinta `ink600`
## dengan teks `paper-50` (pola tombol sekunder layar lain). Tanpa aset, shadow,
## gradien. Font UI saja.

screen survei(lokasi):

    for h in daftar_hotspot(lokasi):

        button:
            area h["area"]
            style "survei_hotspot"
            action Return(h["id"])

    ## Slip tombol bersama di bawah tengah. `yoffset -32` memberi jarak dari
    ## tepi bawah layar; koordinat hotspot tidak berubah.
    frame:
        style "survei_slip_garis"
        xalign 0.5
        yalign 1.0
        yoffset -32

        frame:
            style "survei_slip"

            hbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                textbutton _("Tanya Lily"):
                    style "survei_tombol"
                    action Return(SURVEI_LILY)

                textbutton _("Berkas"):
                    style "survei_tombol"
                    action Return(SURVEI_BERKAS)

                textbutton _("Kembali"):
                    style "survei_tombol"
                    action Return(SURVEI_KELUAR)


## Hotspot: bidang transparan, sorotan hover dari token (tidak diubah).
style survei_hotspot is button:
    background None
    hover_background TOKEN_COMPONENT_HOTSPOT_HOVER_BG

## Slip tombol bersama: dua lapis (luar paper-border, dalam paper-elevated),
## sudut tegas tanpa bayangan.
style survei_slip_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)

style survei_slip is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

## Tombol navigasi bersama: dipakai di layar survei (Tanya Lily, Berkas,
## Kembali). Bidang paper-border di atas slip kertas, hover tinta ink600 dengan
## teks paper-50 (kontras tetap tinggi). Keadaan mati tetap semantik: bidang
## hilang (`None`) dan teks redup ink600 di atas slip terang, sehingga tombol
## mati terbaca sebagai label, bukan tombol.
style survei_tombol is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)
    insensitive_background None

style survei_tombol_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    hover_color TOKEN_PRIMITIVE_COLOR_PAPER__50
    insensitive_color TOKEN_PRIMITIVE_COLOR_INK__600
