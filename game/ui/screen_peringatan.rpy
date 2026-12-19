## Layar peringatan konten (FR-01, task M1.3).
##
## Semua warna dan ukuran di berkas ini dibaca dari game/ui/tokens.rpy — hasil
## tools/gen_tokens.py dari design-token.json. Tidak ada nilai warna mentah
## yang ditulis langsung. Angka tata letak tanpa padanan token ditandai di
## komentar masing-masing.
##
## Peringatan ini tidak boleh dihapus atau dilemahkan (AGENTS.md bagian 7.2,
## PRD bagian 10). Semua teks peringatan dan kedua aksi tombol TIDAK berubah:
## `Keluar` memanggil MainMenu() (bukan Quit(); di build web Quit() bisa tidak
## berfungsi, ARCHITECT bagian 3), `Saya Mengerti & Lanjutkan` memanggil
## Return(). Interaksi pemain di layar ini sekaligus menjadi interaksi pertama
## yang membuat audio bisa berbunyi di build web (ARCHITECT bagian 3).
## Pola pemanggilan: ARCHITECT bagian 7.9.
##
## Arah visual (polish 2026-12-19, Impeccable + ui-ux-pro-max):
## Mengikuti token `component.content-warning` di design-token.json dan
## DESIGN.md — latar Electric Vault Black (`background`), teks terang kontras
## tinggi (`foreground`), aksen bahaya crimson yang tertahan, tanpa bayangan,
## tanpa gradien, tanpa kartu bersarang, tanpa batang samping berwarna >1px,
## dan tanpa label kicker/eyebrow di atas judul.
##
## Perbaikan dari hasil tangkapan layar sebelumnya:
## - Header memakai `fixed` dengan `ysize 64` (bukan `yfit True`) agar tidak
##   melebar mendorong tombol keluar layar 1080px.
## - Seluruh teks butir memakai `text_align 0.0`, `xalign 0.0`, tanpa `xfill`
##   yang menggeser teks ke tengah; semua baris rata kiri pada satu rel vertikal.
## - Penanda persegi crimson 8x8px sejajar dengan baris pertama tiap butir
##   (`yalign 0.0`, `yoffset 12`).
## - Lebar kolom baca diperhalus ke 1080px sehingga kalimat pembuka pas 1 baris
##   tanpa kata yatim ("meliputi:").
## - Tipografi memakai font lokal proyek dari gui.rpy (`gui.name_text_font`
##   Merriweather, `gui.interface_text_font` Inter).

transform peringatan_masuk:
    ## Durasi mengikuti TOKEN_PRIMITIVE_DURATION_SLOW ("450ms"); ditulis angka
    ## karena berkas ini diurutkan sebelum tokens.rpy saat init. Animasi keluar
    ## ditangani penuh oleh `config.end_splash_transition` di options.rpy agar
    ## tidak terjadi double-transition yang patah.
    on show:
        alpha 0.0
        easeout_cubic 0.45 alpha 1.0


screen peringatan_konten():
    modal True

    frame:
        style "peringatan_latar"

        vbox:
            style "peringatan_kolom"
            at peringatan_masuk

            ## Garis pembuka tipis 1px di puncak kolom baca.
            frame:
                style "peringatan_garis_pemisah"

            null height int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

            ## Header: tinggi terkunci 64px agar `fixed` tidak melebar di
            ## dalam `vbox`. Judul di kiri, stempel klasifikasi 17+ di kanan.
            fixed:
                xfill True
                ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_COMFORTABLE[:-2])

                text _("Peringatan Konten"):
                    style "peringatan_judul"
                    xalign 0.0
                    yalign 0.5

                frame:
                    style "peringatan_lencana_garis"
                    xalign 1.0
                    yalign 0.5

                    frame:
                        style "peringatan_lencana_isi"

                        text _("17+"):
                            style "peringatan_lencana_teks"

            null height int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

            ## Kalimat pembuka: muat 1 baris rapi pada lebar 1080px.
            text _("Berkas kasus dalam permainan ini memuat tema dewasa yang bersifat sensitif, meliputi:"):
                style "peringatan_pembuka"

            null height int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

            ## Daftar tiga butir bahaya: tipografi bersih rata kiri, dipisah
            ## garis tipis 1px tanpa kartu bersarang dan tanpa batang samping.
            frame:
                style "peringatan_garis_tipis"

            frame:
                style "peringatan_butir_baris"

                hbox:
                    xfill True
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                    frame:
                        style "peringatan_butir_titik"
                        yalign 0.0
                        yoffset 11

                    text _("Horor psikologis dan gangguan supranormal."):
                        style "peringatan_butir_teks"

            frame:
                style "peringatan_garis_tipis"

            frame:
                style "peringatan_butir_baris"

                hbox:
                    xfill True
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                    frame:
                        style "peringatan_butir_titik"
                        yalign 0.0
                        yoffset 11

                    text _("Kematian, pembunuhan, serta kekerasan seksual yang disiratkan dalam narasi dan arsip penyelidikan."):
                        style "peringatan_butir_teks"

            frame:
                style "peringatan_garis_tipis"

            frame:
                style "peringatan_butir_baris"

                hbox:
                    xfill True
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                    frame:
                        style "peringatan_butir_titik"
                        yalign 0.0
                        yoffset 11

                    text _("Efek visual (lampu berkedip, getar layar) dan suara mendadak."):
                        style "peringatan_butir_teks"

            frame:
                style "peringatan_garis_tipis"

            null height int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

            ## Catatan fiksi & rekomendasi audio.
            text _("Seluruh tokoh, lokasi, dan kejadian adalah fiksi. Disarankan menggunakan penyuara telinga (earphone/headphone) untuk pengalaman terbaik."):
                style "peringatan_catatan"

            null height int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

            ## Garis pemisah sebelum area aksi.
            frame:
                style "peringatan_garis_pemisah"

            null height int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

            ## Bar aksi: tinggi terkunci 64px. Tombol sekunder `Keluar` di kiri,
            ## tombol utama amber `Saya Mengerti & Lanjutkan` di kanan.
            fixed:
                xfill True
                ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_COMFORTABLE[:-2])

                textbutton _("Keluar"):
                    action MainMenu()
                    style "peringatan_tombol_keluar"
                    xalign 0.0
                    yalign 0.5

                    # Keluar = kembali ke menu utama, bukan menghentikan
                    # proses. Di build web Quit() bisa tidak berfungsi
                    # (ARCHITECT bagian 3), sementara PRD bagian 10 hanya
                    # meminta "pilihan untuk keluar".

                textbutton _("Saya Mengerti & Lanjutkan"):
                    action Return()
                    style "peringatan_tombol_lanjut"
                    xalign 1.0
                    yalign 0.5

            null height int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

            ## Identitas lembaga di kolofon bawah (bukan eyebrow di atas judul).
            text _("INVESTIGASI HAL MISTIS (IHM)  ·  KLASIFIKASI 17+"):
                style "peringatan_kolofon"


## Gaya #######################################################################

## Latar penuh: Electric Vault Black sesuai `component.content-warning.bg`.
style peringatan_latar is frame:
    background Solid(TOKEN_COMPONENT_CONTENT_WARNING_BG)
    xfill True
    yfill True
    xpadding int(TOKEN_COMPONENT_CONTENT_WARNING_PADDING[:-2])
    ypadding int(TOKEN_COMPONENT_CONTENT_WARNING_PADDING[:-2])

## Satu kolom baca terpusat 1080px (≈70-75ch untuk Inter 24px; menjaga kalimat
## pembuka dan catatan tetap rapi tanpa kata yatim di kanvas 1920x1080).
style peringatan_kolom is vbox:
    xsize 1080
    xalign 0.5
    yalign 0.5
    spacing 0

## Garis pemisah struktural 1px: memakai warna border gelap.
style peringatan_garis_pemisah is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BORDER)
    xfill True
    ysize 1
    padding (0, 0, 0, 0)

## Garis pemisah tipis antar butir daftar (1px border gelap).
style peringatan_garis_tipis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BORDER)
    xfill True
    ysize 1
    padding (0, 0, 0, 0)

## Judul utama: Merriweather dari gui.rpy, ukuran title (44px), kontras tinggi
## di atas latar Electric Vault Black (≈13.3:1).
style peringatan_judul is gui_text:
    font gui.name_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_COMPONENT_CONTENT_WARNING_FG
    text_align 0.0
    xalign 0.0

## Lencana klasifikasi 17+: garis tepi penuh 1px crimson di atas bidang gelap
## crimson900, teks crimson400 (≈6.9:1). Tidak memakai batang samping tebal.
style peringatan_lencana_garis is frame:
    background Solid(TOKEN_COMPONENT_CONTENT_WARNING_ACCENT)
    padding (1, 1, 1, 1)

style peringatan_lencana_isi is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_CRIMSON__900)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])

style peringatan_lencana_teks is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_CRIMSON__400
    text_align 0.5

## Kalimat pembuka: Inter body 24px, rata kiri, spasi baris lega.
style peringatan_pembuka is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_COMPONENT_CONTENT_WARNING_FG
    text_align 0.0
    xalign 0.0
    line_spacing 8

## Baris butir peringatan: frame transparan dengan padding vertikal 18px agar
## ritme rapat-lega pas di 1080px (belum ada token spacing 18px).
style peringatan_butir_baris is frame:
    background None
    xfill True
    xpadding 0
    ypadding 18

## Penanda butir: kotak kecil 8x8px crimson400 yang konsisten dan ringkas.
style peringatan_butir_titik is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_CRIMSON__400)
    xsize int(TOKEN_PRIMITIVE_SPACING__2[:-2])
    ysize int(TOKEN_PRIMITIVE_SPACING__2[:-2])
    padding (0, 0, 0, 0)

## Teks butir: rata kiri ketat tanpa `xfill True`, lebar maksimum 1048px
## (1080 kolom - 8 titik - 24 spacing) supaya semua baris sejajar pada satu rel.
style peringatan_butir_teks is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_COMPONENT_CONTENT_WARNING_FG
    text_align 0.0
    xalign 0.0
    xmaximum 1048
    line_spacing 8

## Catatan fiksi & rekomendasi audio: Inter 20px, muted foreground (≈6.2:1).
style peringatan_catatan is gui_text:
    font gui.interface_text_font
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND
    italic True
    text_align 0.0
    xalign 0.0
    line_spacing 6

## Kolofon identitas lembaga di bagian bawah layar.
style peringatan_kolofon is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND
    ## Kerning 1.5px untuk teks kapital kecil; belum ada token tracking.
    kerning 1.5
    text_align 0.5
    xalign 0.5

## Tombol sekunder `Keluar`: permukaan gelap terangkat dengan teks terang
## (≈10.8:1), hover bergeser halus ke border `#2C303A`. Tinggi nyaman 64px.
style peringatan_tombol_keluar is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_COMFORTABLE[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_COMFORTABLE[:-2])
    xpadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_BORDER)

style peringatan_tombol_keluar_text is button_text:
    font gui.interface_text_font
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_COMPONENT_CONTENT_WARNING_FG
    hover_color TOKEN_PRIMITIVE_COLOR_WHITE

## Tombol utama `Saya Mengerti & Lanjutkan`: satu-satunya bidang aksen amber
## di layar (`component.button.bg` #D97706, teks #0B0C0E ≈6.5:1; hover #FCD34D
## ≈13.2:1). Tinggi nyaman 64px untuk interaksi sentuh pertama.
style peringatan_tombol_lanjut is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_COMFORTABLE[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_COMFORTABLE[:-2])
    xpadding int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    background Solid(TOKEN_COMPONENT_BUTTON_BG)
    hover_background Solid(TOKEN_COMPONENT_BUTTON_HOVER_BG)

style peringatan_tombol_lanjut_text is button_text:
    font gui.interface_text_font
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG
