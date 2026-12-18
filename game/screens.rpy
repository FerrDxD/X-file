################################################################################
## Inisialisasi
################################################################################

init offset = -1


################################################################################
## Gaya
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


## Tombol ######################################################################
##
## Latar tombol bawaan (gui/button/*.png) diganti warna token: permukaan gelap
## saat diam, permukaan terangkat saat kena kursor. Warna teks tetap dari
## gui.button_text_*_color yang sudah memakai token lewat gui.rpy (M1.2).
## Sudut membulat dan tekstur kertas menunggu aset M10.
style button:
    properties gui.button_properties("button")
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


## Bilah, bilah guler, dan geser: gambar gui/*.png bawaan diganti warna token.
## left_bar/top_bar = bagian terisi (amber aksen), base/right = jalur kosong
## (permukaan gelap). Ukurannya sudah dibuat minimal 48px di gui.rpy demi target
## sentuh (PRD bagian 9). Efek meteran sendiri milik M5, bukan gaya ini.
style bar:
    ysize gui.bar_size
    left_bar Solid(TOKEN_SEMANTIC_COLOR_PRIMARY)
    right_bar Solid(TOKEN_PRIMITIVE_COLOR_INK__800)

style vbar:
    xsize gui.bar_size
    top_bar Solid(TOKEN_SEMANTIC_COLOR_PRIMARY)
    bottom_bar Solid(TOKEN_PRIMITIVE_COLOR_INK__800)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Solid(TOKEN_PRIMITIVE_COLOR_INK__800)
    thumb Solid(TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Solid(TOKEN_PRIMITIVE_COLOR_INK__800)
    thumb Solid(TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND)

style slider:
    ysize gui.slider_size
    base_bar Solid(TOKEN_PRIMITIVE_COLOR_INK__800)
    thumb Solid(TOKEN_SEMANTIC_COLOR_PRIMARY)

style vslider:
    xsize gui.slider_size
    base_bar Solid(TOKEN_PRIMITIVE_COLOR_INK__800)
    thumb Solid(TOKEN_SEMANTIC_COLOR_PRIMARY)


style frame:
    padding gui.frame_borders.padding
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)


## Ukuran teks pemain #########################################################
##
## PRD bagian 9 (aksesibilitas) mensyaratkan "ukuran teks bisa diatur".
## Ren'Py 8.5.3 tidak punya preferensi ukuran teks bawaan: preferences.font_size
## hanya mengatur ketebalan karet penulisan, dan tidak ada API pengikat
## style-preferences. Karena itu mekanismenya dibuat di sini (M1.2):
##
##   1. ukuran teks inti dibaca sekali dari token saat init,
##   2. pemain memilih KECIL / SEDANG / BESAR di layar pengaturan,
##   3. ukuran gaya teks inti diskalakan, lalu layar disegarkan ulang.
##
## Keputusan ini dicatat di docs/ARCHITECT.md (A10) karena menyentuh cara tema
## bekerja. Bila Ren'Py kelak menawarkan mekanisme resmi, ganti yang ini dan
## hapus catatannya — jangan biarkan dua mekanisme hidup bersamaan (R2).
##
## `default ukuran_teks` ada di core/state.rpy (M2, R1/R8).

## Skala tiap tingkat. Titik awal, satu tempat saja; jangan menyalin angka ini
## ke layar atau ke tengah skrip (aturan angka penyeimbang tetap di satu modul).
define SKALA_UKURAN_TEKS = {
    "kecil": 0.85,
    "sedang": 1.0,
    "besar": 1.15,
}

## Gaya teks yang dirasakan pemain, bukan teks antarmuka Ren'Py internal.
## Nama-nama ini mengikuti gaya yang sudah ada di gui.rpy dan screens.rpy.
define GAYA_TEKS_PEMAIN = (
    "say_dialogue",
    "say_label",
    "gui_text",
    "button_text",
    "label_text",
    "choice_button_text",
    "slot_button_text",
    "page_label_text",
    "pref_label_text",
    "history_text",
    "nvl_dialogue",
    "about_text",
    "notify_text",
)

init python:
    ## Ukuran dasar dibaca sekali, sebelum perubahan apa pun, supaya penskalaan
    ## tidak pernah bertumpuk (skala dikalikan dari ukuran asli, bukan dari
    ## ukuran yang sudah pernah diskalakan).
    BASIS_UKURAN_TEKS = {}

    for _nama in GAYA_TEKS_PEMAIN:
        _gaya = renpy.style.get_style(_nama)
        if _gaya is not None and _gaya.size is not None:
            BASIS_UKURAN_TEKS[_nama] = _gaya.size

    def terapkan_ukuran_teks(nilai=None):
        """Terapkan ukuran teks sesuai pilihan pemain (PRD bagian 9)."""
        if nilai is None:
            nilai = ukuran_teks

        skala = SKALA_UKURAN_TEKS.get(nilai, 1.0)

        for nama, basis in BASIS_UKURAN_TEKS.items():
            renpy.style.get_style(nama).size = max(1, int(round(basis * skala)))

        renpy.restart_interaction()


    class PilihUkuranTeks(object):
        """Aksi pilih ukuran teks; laporan selected untuk gaya tombol radio."""

        def __init__(self, nilai):
            self.nilai = nilai

        def __call__(self):
            global ukuran_teks
            ukuran_teks = self.nilai
            terapkan_ukuran_teks(self.nilai)

        def get_selected(self):
            return ukuran_teks == self.nilai



################################################################################
## Layar In-game
################################################################################


## Layar Say ###################################################################
##
## Layar say di gunakan untuk menampilkan dialog kepada pemain. Ini menggunakan
## dua parameter, who dan what, yang merupakan nama karakter yang berbicara dan
## text yang akan di tampilkan, masing-masing. (Kedua parameter dapat berisi
## None jika tidak ada nama yang di berikan.
##
## Layar ini harus membuat text yang dapat di tampilkan dengan id "what", yang
## di mana Ren'Py menggunakan ini untuk mengatur tampilan text. Ini juga dapat
## membuat sesuatu yang dapat di tampilkan dengan id "who" dan id "window" untuk
## mengaplikasikan properti gaya.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    window:
        id "window"

        ## Garis tepi kotak dialog (perbaikan 2026-12-07). Semua latar adegan
        ## sementara memakai permukaan gelap dari ramp yang sama dengan kotak
        ## dialog, sehingga kotaknya tak terlihat: latar b1_briefing dan
        ## b4_basement juga #14161A (1.00:1 - kotak "hilang", keluhan pemilik),
        ## b0/b7 #0B0C0E (1.08:1), b2/b3/b6 #1E2128 (1.12:1). Tidak ada nilai
        ## di ramp ini yang bisa membedakan isi kotak dari latar hanya lewat
        ## warna isi, jadi kotak diberi garis tepi.
        ##
        ## Polanya sama dengan peringatan_kartu_garis (screen_peringatan.rpy) dan
        ## kronologi: lapis luar berwarna garis, lapis dalam berwarna isi. Garis
        ## memakai ink400 #8B92A3, bukan border #2C303A: #2C303A hanya 1.37:1
        ## lawan #14161A (terukur, alasan yang sama dengan meteran_track di
        ## screen_meters.rpy), sedangkan ink400 5.81:1 lawan #14161A, 5.17:1
        ## lawan #1E2128, dan 6.27:1 lawan #0B0C0E - terbaca di semua latar.
        frame:
            style "dialog_garis"

            frame:
                style "dialog_isi"

                if who is not None:

                    ## Nameplate's bottom edge sits exactly on the dialog frame's top edge.
                    window:
                        id "namebox"
                        style "namebox"

                        frame:
                            style "namebox_isi"
                            text who id "who"

                text what id "what"


    ## Jika ada gambar di sisi, tampilkan di atas text. Jangan tampilkan di
    ## versi HP[Handphone)(Android) - Karena tidak ada ruang.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Buat namebox tersedia untuk mengatur gaya melalui objek karakter.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


## Kotak dialog dan kotak nama: gambar gui/textbox.png dan gui/namebox.png
## diganti warna token (permukaan gelap) sebagai placeholder; tekstur kertas
## berkas kasus datang dengan aset M10.
##
## `style window` tetap memuat warna isi kotak dialog, karena jendela kosong
## yang dibuat mesin (preferensi "show_empty_window") dan layar input memakai
## gaya ini tanpa lewat `screen say`. Garis tepi dipasang di dalam `screen say`
## (dialog_garis + dialog_isi), mengikuti pola peringatan_kartu_garis.
style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background None

## Ketebalan garis tepi kotak dialog dan pelat nama. Garis 2-3px menyusut
## menjadi kurang dari satu piksel pada tampilan kecil, sehingga sisi bingkai
## hilang. 8px tetap terlihat sebagai garis utuh pada skala sekitar 0.3x.
##
## Pelat nama sempat memakai 1px dan gagal (laporan pemilik 2026-12-07: pelat
## Zayn/Koordinator/Suhendra tampak "L" - garis kanan hilang - sedangkan Lily
## rapi). Penyebabnya bukan susunan frame: pada jendela yang diperkecil Ren'Py
## membuat permukaan 1920x1080 lalu menyusutkannya, dan garis 1px yang menyusut
## ke bawah satu piksel perangkat bisa tertutup oleh tepi isi yang pembulatannya
## naik satu piksel. Lebar nama menentukan di mana tepi itu jatuh, jadi cacatnya
## hanya muncul pada sebagian nama karena garis menyusut subpixel.
define DIALOG_GARIS_TEPI = 8
define NAMEPLATE_GARIS_TEPI = 8

## Lapis luar kotak dialog: warnanya garis tepi. Lihat catatan kontras di
## screen say (ink400 5.81:1 lawan isi kotak; border #2C303A hanya 1.37:1).
style dialog_garis is frame:
    background TOKEN_PRIMITIVE_COLOR_INK__400
    padding (DIALOG_GARIS_TEPI, DIALOG_GARIS_TEPI, DIALOG_GARIS_TEPI, DIALOG_GARIS_TEPI)
    xfill True
    yfill True

## Permukaan isi berada di dalam garis luar tunggal.
style dialog_isi is frame:
    background Solid(TOKEN_COMPONENT_DIALOG_BOX_BG)
    padding (0, 0, 0, 0)
    xfill True
    yfill True

## Pelat nama: tab tertutup - persegi panjang utuh, garis di keempat sisi.
## `yanchor 1.0` menaruh tepi BAWAH pelat di tepi atas isi kotak dialog, jadi
## pelat duduk di atas garis kotak (bukan menggantung di bawahnya) dan garis
## bawah pelat berimpit dengan garis atas kotak. Tanpa anchor ini pelat
## menempel dari atas dan garis kotak menjadi garis ATAS pelat (laporan
## pemilik 2026-12-08). Padding simetris 4 sisi: kalau sisi atas 0, pelat
## terbaca sebagai rusuk yang terpotong.
style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    yanchor 1.0
    ysize gui.namebox_height

    background TOKEN_PRIMITIVE_COLOR_INK__400
    padding (NAMEPLATE_GARIS_TEPI, NAMEPLATE_GARIS_TEPI,
             NAMEPLATE_GARIS_TEPI, NAMEPLATE_GARIS_TEPI)

## Isi pelat nama. Padding 8px di keempat sisi; `style namebox` yang memuat
## garis tepi, jadi total inset = garis 3px + 8px.
style namebox_isi is frame:
    background Solid(TOKEN_COMPONENT_DIALOG_BOX_BG)
    padding (int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2]),
             int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2]))

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos
    slow_cps True

    adjust_spacing False

## Layar masukkan/input ########################################################
##
## Layar ini di gunakan untuk menampilkan renpy.input. Parameter prompt
## digunakan untuk meneruskan text yang di prompt/minta.
##
## Layar ini harus membuat input yang dapat di tampilkan dengan id "input" untuk
## menerima berbagai parameter masukan.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Layar Pilihan ###############################################################
##
## Layar ini digunakan untuk menampilkan pilihan dalam game yang disajikan oleh
## menu statement. Satu parameter, item, adalah daftar objek, masing-masing
## dengan bidang keterangan dan tindakan.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

## Pilihan branch sengaja netral: latar hitam, teks putih. Warna aksen hanya
## muncul saat tombol disentuh/difokus, supaya daftar pilihan tidak mendominasi
## adegan. Token yang dipakai tetap dari design-token.json.
style choice_button is default:
    properties gui.button_properties("choice_button")
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PRIMARY)

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    color TOKEN_PRIMITIVE_COLOR_PAPER__50
    hover_color TOKEN_PRIMITIVE_COLOR_PAPER__50
    selected_color TOKEN_PRIMITIVE_COLOR_PAPER__50


## Layar Menu Cepat/Quick Menu #################################################
##
## Menu cepat ditampilkan dalam game untuk memudahkan akses ke menu di luar
## game.

screen quick_menu():

    ## Memastikan ini muncul di atas layar yang lain.
    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("Kembali") action Rollback()
            textbutton _("Riwayat") action ShowMenu('history')
            textbutton _("Lompati") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Otomatis") action Preference("auto-forward", "toggle")
            textbutton _("Simpan") action ShowMenu('save')
            textbutton _("Simpan.C") action QuickSave()
            textbutton _("Muat.C") action QuickLoad()
            textbutton _("Setting") action ShowMenu('preferences')


## Kode ini memastikan layar quick_menu di tampilkan di dalam permainan,
## kapanpun player tidak secaralangsung menyembunyikan antarmuka.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 1.0

style quick_button:
    properties gui.button_properties("quick_button")
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)

style quick_button_text:
    properties gui.text_properties("quick_button")


################################################################################
## Layar Menu Utama dan Menu Permainan
################################################################################

## Layar navigasi ##############################################################
##
## Layar ini di ikutsertakan di menu utama dan permainan, dan menyediakan
## navigasi ke menu lainnya, dan untuk memulai permainan.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("Mulai") action Start()

        else:

            textbutton _("Riwayat") action ShowMenu("history")

            textbutton _("Simpan") action ShowMenu("save")

        textbutton _("Muat") action ShowMenu("load")

        textbutton _("Setting") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("Akhiri Replay") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("Menu Utama") action MainMenu()

        textbutton _("Tentang") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## Bantuan tidak perlu atau relevan dengan perangkat mobile.
            textbutton _("Bantuan") action ShowMenu("help")

        if renpy.variant("pc"):

            ## Tombol keluar dilarang di iOS dan tidak diperlukan di Android dan
            ## Web.
            textbutton _("Keluar") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")
    background Solid(TOKEN_COMPONENT_BUTTON_BG)
    hover_background Solid(TOKEN_COMPONENT_BUTTON_HOVER_BG)

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG


## Layar Menu utama ############################################################
##
## Menu utama (M1.2). Susunan mengikuti rancangan pemilik proyek
## (main-menu.html): nama lembaga + judul besar di kiri bawah, daftar menu
## lurus kanan di kanan bawah, item pertama dalam keadaan "aktif" (amber).
## Tombol hanya yang dicantumkan FR-02 (mulai, muat, pengaturan) - galeri akhir
## (FR-15) dan kredit menunggu keputusan lain, dan tombol Keluar perlu diuji di
## web lebih dulu (ARCHITECT bagian 3).
##
## Latar memakai warna gelap dari token sebagai placeholder: foto latar pada
## rancangan HTML berasal dari tautan pihak ketiga yang lisensinya belum
## tercatat, jadi tidak masuk repo (AGENTS.md bagian 8). Aset latar final
## dibuat di M10.
##
## Semua warna dan ukuran dibaca dari game/ui/tokens.rpy (aturan M1.5). Angka
## yang tidak punya padanan token (mis. lebar batang penanda, offset bayangan,
## nilai kerning) ditandai di komentar masing-masing.

screen main_menu():

    tag menu

    add gui.main_menu_background

    ## Scrim tinta tipis di atas gambar latar supaya judul, label, dan daftar
    ## menu tetap terbaca tanpa menutupi tokoh. Nilai alpha 0.35 tidak punya
    ## padanan token — ditandai. alpha diterapkan lewat Transform, bukan argumen
    ## Solid(): di Ren'Py 8.5.3 Solid() mengabaikan alpha= dan merender warna
    ## penuh, sehingga menutup gambar latar.
    add Transform(Solid(TOKEN_PRIMITIVE_COLOR_INK__950), alpha=0.35)

    frame:
        background None
        xfill True
        yfill True
        xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
        ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

        vbox:
            style "menu_utama_halaman"
            xfill True
            yfill True
            yalign 1.0

            hbox:
                xfill True
                yfill True
                spacing int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

                ## Kiri bawah: nama lembaga lalu judul. Rancangan HTML memberi
                ## kolom kiri padding-bawah 32px (pb-8).
                vbox:
                    style "menu_utama_kolom_kiri"
                    xalign 0.0
                    yalign 1.0
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                    text "INVESTIGASI HAL MISTIS (IHM)":
                        style "menu_utama_label"

                    text "BERKAS\nMISTIS":
                        style "menu_utama_judul"

                ## Kanan bawah: daftar menu lurus kanan di panel tinta berbingkai
                ## kertas. Rancangan HTML memberi jarak antar item 16px
                ## (space-y-4); panel menjaga daftar menu tidak menempel langsung
                ## di atas tokoh pada gambar latar.
                frame:
                    style "menu_utama_panel_garis"
                    xalign 1.0
                    yalign 1.0

                    frame:
                        style "menu_utama_panel"

                        vbox:
                            style "menu_utama_kolom_kanan"
                            style_prefix "menu_utama"

                            ## Penanda item aktif: batang amber kecil di kiri teks,
                            ## muncul saat kursor menyentuh item (satu-satunya keadaan
                            ## "aktif" yang dimiliki menu utama Ren'Py). Batang dipakai
                            ## alih-alih glyph ⪧ dari rancangan HTML karena glyph itu
                            ## tidak ada di font Inter dan akan tampil sebagai kotak
                            ## rusak. Lebar batang tidak punya padanan token hari ini.
                            button:
                                action Start()
                                style "menu_utama_button_aktif"
                                has hbox
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                xalign 1.0

                                frame:
                                    style "menu_utama_penanda"
                                    background None
                                    hover_background Solid(TOKEN_SEMANTIC_COLOR_PRIMARY)

                                text _("MULAI BARU"):
                                    style "menu_utama_button_aktif_text"

                            button:
                                action ShowMenu("load")
                                style "menu_utama_button"
                                has hbox
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                xalign 1.0

                                frame:
                                    style "menu_utama_penanda"
                                    background None
                                    hover_background Solid(TOKEN_SEMANTIC_COLOR_PRIMARY)

                                text _("MUAT GAME"):
                                    style "menu_utama_button_text"

                            button:
                                action ShowMenu("preferences")
                                style "menu_utama_button"
                                has hbox
                                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
                                xalign 1.0

                                frame:
                                    style "menu_utama_penanda"
                                    background None
                                    hover_background Solid(TOKEN_SEMANTIC_COLOR_PRIMARY)

                                text _("PENGATURAN"):
                                    style "menu_utama_button_text"


## Sisa template Ren'Py yang dihapus: blok `if gui.show_name` (nama + versi
## game di sudut layar) beserta lima gaya `main_menu_frame`, `main_menu_vbox`,
## `main_menu_text`, `main_menu_title`, `main_menu_version` yang hanya dipakai
## blok itu. Rancangan pemilik proyek tidak memuat nama/versi di menu utama.

## Gaya menu utama (M1.2). Semua nilai dari token (M1.5); token berbentuk
## string ("48px") sementara sebagian properti Ren'Py butuh angka, jadi dipakai
## int(TOKEN_...[:-2]) — dievaluasi saat gaya dipakai, bukan saat berkas
## di-init, agar tidak bergantung pada urutan pemuatan berkas.
##
## Judul memakai Merriweather (font berkas) dan label/menu memakai Inter, sesuai
## rancangan font proyek. Rasa "mesin tik" (Special Elite) pada rancangan HTML
## sengaja tidak ditiru: JetBrains Mono hanya untuk data, bukan kostum teknis
## (DESIGN.md), dan menambah font baru adalah keputusan yang belum diambil.

## Wadah menu utama: margin hanyalah properti gaya, jadi tidak bisa ditulis
## langsung pada pernyataan vbox di layar (seperti padding dulu). Ketiga gaya
## di bawah memakai jarak dari rancangan HTML: mb-16 / pb-8 / pb-6 + pr-4.
style menu_utama_halaman is vbox:
    bottom_margin int(TOKEN_PRIMITIVE_SPACING__4[:-2])

style menu_utama_kolom_kiri is vbox:
    bottom_margin int(TOKEN_PRIMITIVE_SPACING__4[:-2])

style menu_utama_kolom_kanan is vbox:
    spacing int(TOKEN_PRIMITIVE_SPACING__6[:-2])

## Panel daftar menu kanan bawah: garis luar paper-border, isi tinta pekat
## INK__950. Panel menutup area gambar di bawahnya supaya teks menu tidak
## terbaca menempel di atas tokoh; sudut tegas, tanpa shadow.
style menu_utama_panel_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)

style menu_utama_panel is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_INK__950)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

## Penanda item: batang amber 4px. Properti posisi mendukung awalan keadaan
## (hover_xoffset), jadi batang bergeser 4px ke kiri saat kursor menyentuh item -
## sesuai group-hover:-translate-x-1 pada main-menu.html. Sebelumnya penanda
## hanya diam menempel di item pertama; kini penanda mengikuti kursor DAN fokus
## papan tik/pad (keadaan hover dipakai keduanya oleh Ren'Py).
##
## Lebar batang tidak punya padanan token hari ini - ditandai, bukan disembunyikan.
style menu_utama_penanda is frame:
    xsize 4
    ysize int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    xoffset 0
    hover_xoffset -4

style menu_utama_label is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__300
    yalign 1.0
    ## Ren'Py tidak punya "tracking em", tapi punya properti `kerning` (piksel,
    ## ikut skala layar). Nilai 4px = tracking 0.25em pada 16px sesuai rancangan
    ## HTML. Tidak ada token tracking, jadi angka ini ditandai, bukan disembunyikan.
    kerning 4.0

## Judul: Merriweather, warna kertas terang, dan drop shadow seperti rancangan
## HTML (text-shadow 2px 2px 8px hitam). Ren'Py memakai `outlines` untuk shadow:
## tuple (0, warna, xoffset, yoffset) = tanpa garis tepi, hanya bayangan.
## Warna bayangan diambil dari token hitam; ukuran offset (2px) TIDAK punya
## padanan token hari ini - dicatat di sini, bukan dirahasiakan sebagai nilai
## karangan (lihat catatan M1.5 di bawah).
## Judul: Merriweather, warna kertas terang, drop shadow seperti rancangan
## HTML (text-shadow 2px 2px 8px hitam). Ren'Py memakai `outlines` untuk shadow:
## tuple (0, warna, xoffset, yoffset) = tanpa garis tepi, hanya bayangan.
## Warna bayangan diambil dari token hitam; ukuran offset (2px) TIDAK punya
## padanan token hari ini - dicatat di sini, bukan dirahasiakan sebagai nilai
## karangan (lihat catatan M1.5 di bawah).
##
## Ukuran 4xl mengikuti skala judul rancangan menu utama.
style menu_utama_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_PRIMITIVE_FONTSIZE__4XL[:-2])
    color TOKEN_PRIMITIVE_COLOR_PAPER__50
    yalign 1.0
    line_leading 1.0
    outlines [ (0, TOKEN_PRIMITIVE_COLOR_BLACK, 2, 2) ]

## Tombol teks murni: latar transparan, warna teks berubah saat kena kursor
## (abu-abu redup menjadi amber). Padding-y 12px, bukan component.button.padding-y
## (8px), karena target sentuh minimum proyek 48px (PRD bagian 9). Ketegangan
## token ini dicatat untuk diputuskan di design-token.json (M1.4).
## Ukuran menu 24px (BODY) dan jarak antar item 24px (SPACING__6). Rancangan HTML
## memakai 20px + 16px, tetapi pemilik proyek menilai tombol navigasi terlalu kecil
## saat melihat hasil di layar - jadi dinaikkan ke ukuran token berikutnya.
## Kerning 2px mengikuti tracking-widest pada rancangan (angka tanpa padanan token,
## ditandai di sini).
style menu_utama_button is button:
    background None
    hover_background None
    idle_color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_FOREGROUND
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    kerning 2.0
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])
    xalign 1.0

## Item "aktif" (MULAI BARU pada rancangan HTML): amber saat diam, bukan hanya
## saat hover — item lainnya hanya menjadi lebih terang saat disentuh.
style menu_utama_button_aktif is menu_utama_button:
    idle_color TOKEN_SEMANTIC_COLOR_PRIMARY
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_HOVER

style menu_utama_button_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    kerning 2.0
    textalign 1.0
    xalign 1.0

style menu_utama_button_aktif_text is menu_utama_button_text:
    color TOKEN_SEMANTIC_COLOR_PRIMARY


## layar Menu Permainan ########################################################
##
## Ini menjalaskan struktur dasar yang paling sering di gunakan di layar menu
## permainan, ini ditampilkan beserta layar judul, dan menampilkan latar
## belakang,judul,dan navigasi.
##
## Parameter scroll dapat berisi 'None', atau "viewport" dan "vpgrid". Layar
## ini di maksudkan untuk di gunakan dengan cabang satu atau lebih, yang di
## tempatkan di dalamnya.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Memesan tempat untuk bagian navigasi.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("Kembali"):
        style "return_button"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding int(TOKEN_PRIMITIVE_SPACING__12[:-2])
    top_padding 180

    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin int(TOKEN_PRIMITIVE_SPACING__8[:-2])
    top_margin int(TOKEN_PRIMITIVE_SPACING__4[:-2])

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing int(TOKEN_PRIMITIVE_SPACING__4[:-2])

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size 75
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## Layar About #################################################################
##
## Layar ini menampilkan credit dan informasi copyright tentang game dan Ren.Py.
##
## Tidak ada yang spesial dengan layar ini, semenjak ini juga berperan sebagai
## contoh bagaimana membuat layar custom.

screen about():

    tag menu

    ## Pernyataan 'use' ini mengikutsertakan layar game_menu ke dalam layar ini.
    ## Percabangan vbox lalu di ikutsertakan kedalam viewport di dalam layar
    ## game_menu.
    use game_menu(_("Tentang"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Versi [config.version!t]\n")

            ## gui.about biasanya di set di options.rpy.
            if gui.about:
                text "[gui.about!t]\n"

            text _("Dibuat Dengan {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])


## Layar Load and Save #########################################################
##
## Layar ini bertanggungjawab untuk mengijinkan pemain menyimpan dan
## meload lagi. Semenjak mereke hampir memiliki hal yang sama, keduanya di
## implementasinan di percabangan layar ketiga, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Simpan"))


screen load():

    tag menu

    use file_slots(_("Muat"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Halaman {}"), auto=_("Otomatis save"), quick=_("Save cepat"))

    use game_menu(title):

        fixed:

            ## Ini memastikan input akan mendapat event masuk sebelum tombol
            ## lainnya.
            order_reverse True

            ## Nama halaman, yang dapat di edit dengan mengklik tombol.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## Kolom slot file.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("Slot Kosong")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Tombol untuk mengakses halaman lain.
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5

                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}O") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}C") action FilePage("quick")

                    ## antara(1,10) beri nomor antara 1 sampai 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Sinkronisasi Unggah"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Unduh Sinkronisasi"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 64
    ypadding int(TOKEN_PRIMITIVE_SPACING__1[:-2])
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)

style page_button_text:
    properties gui.text_properties("page_button")

## Slot simpan/muat dibuat seperti kartu berkas kasus: permukaan kertas
## (component.dossier-card) di atas latar tinta, teks tinta cetak, tepi garis
## lipatan kertas. Ini mengikuti aturan "Paper over Ink" (DESIGN.md): kertas
## selalu di atas tinta, bukan sebaliknya. Gambar mini (screenshot) tetap
## berjalan normal karena hanya ditumpuk di dalam tombol.
## Ukuran kartu hanya dari gui.slot_button_width/_height (satu sumber kebenaran):
## dulu nomor 414/309 ditulis ulang di sini dan bisa berbeda dari gui.rpy.
## padding sengaja memakai token dossier-card, bukan gui.slot_button_borders.
## Gambar mini disesuaikan di gui.rpy (config.thumbnail_*) agar muat di dalam
## ruang kartu setelah padding, jadi gambarnya tidak meluber keluar tepi kertas.
style slot_button:
    properties gui.button_properties("slot_button")
    background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BG)
    hover_background Solid(TOKEN_COMPONENT_DOSSIER_CARD_BORDER)
    idle_color TOKEN_COMPONENT_DOSSIER_CARD_FG
    hover_color TOKEN_COMPONENT_DOSSIER_CARD_FG
    xpadding int(TOKEN_COMPONENT_DOSSIER_CARD_PADDING[:-2])
    ypadding int(TOKEN_COMPONENT_DOSSIER_CARD_PADDING[:-2])

style slot_button_text:
    properties gui.text_properties("slot_button")
    color TOKEN_COMPONENT_DOSSIER_CARD_FG
    hover_color TOKEN_COMPONENT_DOSSIER_CARD_FG


## Layar preferensi/opsi #######################################################
##
## Layar preferensi mengijinkan pemain untuk mengkonfigurasi permainan untuk
## menyesuaikan gaya bermain masing masing individu.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Setting"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Tampilan")
                        textbutton _("Jendela") action Preference("display", "window")
                        textbutton _("Layar Penuh") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Lompati")
                    textbutton _("Belum Terlihat") action Preference("skip", "toggle")
                    textbutton _("Setelah Pilihan") action Preference("after choices", "toggle")
                    textbutton _("Transisi") action InvertSelected(Preference("transitions", "toggle"))

                ## Tipe tambahan vboxes "radio_pref" atau "check_pref" dapat di
                ## tambahkan disini, untuk menambahkan tambahan preferensi yang
                ## dibuat creator.

            ## Ukuran teks pemain (PRD bagian 9). Mekanismenya ada di bagian
            ## "Ukuran teks pemain" di atas berkas ini: pilihan ini mengubah
            ## ukuran gaya teks inti, bukan mengambil pengaturan Ren'Py bawaan
            ## yang tidak menyediakan ukuran teks.
            vbox:
                style_prefix "radio"
                label _("Ukuran Teks")
                textbutton _("Kecil") action PilihUkuranTeks("kecil")
                textbutton _("Sedang") action PilihUkuranTeks("sedang")
                textbutton _("Besar") action PilihUkuranTeks("besar")

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Kecepatan Text")

                    bar value Preference("text speed")

                    label _("Waktu Otomatis-Maju")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Volume Musik")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Volume Suara")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Tes") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Volume Vokal")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Tes") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Senyapkan Semua"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin int(TOKEN_PRIMITIVE_SPACING__1[:-2])

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    yalign 0.5
    left_margin int(TOKEN_PRIMITIVE_SPACING__4[:-2])

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 675


## Layar Riwayat ###############################################################
##
## Layar yang menampilkan History dialog kepada pemain. Semenjak tidak ada yang
## spesial tentang layar ini, ini memiliki akses ke history dialog yang di
## simpan di _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Hindari mempredisi layar ini, ini dapat berukuran sangat besar.
    predict False

    use game_menu(_("Riwayat"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:

                ## Ini menampilkan layar secara semestinya jika history_height
                ## memiliki value None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Mengambil warna dari text 'who' dari karakter, jika
                        ## di set.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("Riwayat dialog kosong.")


## Ini menentukan tag apa yang diizinkan ditampilkan di layar sejarah/catatan.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Layar Bantuan ###############################################################
##
## Layar yang memberikan informasi tentang keyboard dan mouse binding. Ini
## menggunakan layar lain (keyboard_help, mouse_help, and gamepad_help) untuk
## menampilkan bantuan yang sebenarnya.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Bantuan"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing int(TOKEN_PRIMITIVE_SPACING__6[:-2])

            hbox:

                textbutton _("Papanketik") action SetScreenVariable("device", "keyboard")
                textbutton _("Tetikus") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Masukkan")
        text _("Dialog tingkat lanjut dan mengaktifkan antarmuka.")

    hbox:
        label _("Spasi")
        text _("Dialog tingkat lanjut tanpa memilih pilihan.")

    hbox:
        label _("Tombol Panah")
        text _("Navigasi di antarmuka")

    hbox:
        label _("Melarikan diri")
        text _("Akses menu permainan.")

    hbox:
        label _("Ctrl")
        text _("Lompati dialog ketika di tahan.")

    hbox:
        label _("Tab")
        text _("Nyala/Matikan lompati dialog.")

    hbox:
        label _("Halaman Atas")
        text _("Putar mundur ke dialog sebelumnya.")

    hbox:
        label _("Page Down")
        text _("Putar maju ke dialog berikut.")

    hbox:
        label "H"
        text _("Sembunyikan antarmuka.")

    hbox:
        label "S"
        text _("Ambiil tangkapan layar.")

    hbox:
        label "V"
        text _("Nyalakan assisten {a=https://www.renpy.org/l/voicing}suara-sendiri{/a}")

    hbox:
        label "Shift+A"
        text _("Membuka menu aksesibilitas.")


screen mouse_help():

    hbox:
        label _("Klik Kiri")
        text _("Dialog tingkat lanjut dan mengaktifkan antarmuka.")

    hbox:
        label _("Klik Tengah")
        text _("Sembunyikan antarmuka.")

    hbox:
        label _("Klik Kanan")
        text _("Akses menu permainan.")

    hbox:
        label _("Roda Mouse Atas")
        text _("Putar mundur ke dialog sebelumnya.")

    hbox:
        label _("Roda Mouse Bawah")
        text _("Putar maju ke dialog berikut.")


screen gamepad_help():

    hbox:
        label _("Trigger Kanan\nA/Tombol Bawah")
        text _("Dialog tingkat lanjut dan mengaktifkan antarmuka.")

    hbox:
        label _("Trigger Kiri\nBahu Kiri")
        text _("Putar mundur ke dialog sebelumnya.")

    hbox:
        label _("Pundak Kanan")
        text _("Putar maju ke dialog berikut.")

    hbox:
        label _("D-Pad, Stick")
        text _("Navigasi di antarmuka")

    hbox:
        label _("Start, Guide, B/Right Button")
        text _("Akses menu permainan.")

    hbox:
        label _("Y/Tombol Atas")
        text _("Sembunyikan antarmuka.")

    textbutton _("Kalibrasi") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    xmargin int(TOKEN_PRIMITIVE_SPACING__3[:-2])

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 375
    right_padding int(TOKEN_PRIMITIVE_SPACING__8[:-2])

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## Layar Tambahan
################################################################################


## Layar konfirmasi ############################################################
##
## Layar konfirmasi di panggil ketika Ren'Py mau menanyakan ke pemain pertanyaan
## ya atau tidak.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Memastikan layar lain tidak mendapatkan input ketika layar ini di
    ## panggil.
    modal True

    zorder 200

    style_prefix "confirm"

    ## Scrim modal: lapis hitam semi-transparan untuk memfokuskan dialog, bukan
    ## glass/blur/shadow (D-06). Nilai alpha tidak punya padanan token — ditandai.
    add Solid(TOKEN_PRIMITIVE_COLOR_BLACK, alpha=0.6)

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing int(TOKEN_PRIMITIVE_SPACING__12[:-2])

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Ya") action yes_action
                textbutton _("Tidak") action no_action

    ## Klik kanan dan jawaban escape "Tidak".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Solid(TOKEN_COMPONENT_DIALOG_BOX_BG)
    padding (int(TOKEN_COMPONENT_DIALOG_BOX_PADDING[:-2]), int(TOKEN_COMPONENT_DIALOG_BOX_PADDING[:-2]), int(TOKEN_COMPONENT_DIALOG_BOX_PADDING[:-2]), int(TOKEN_COMPONENT_DIALOG_BOX_PADDING[:-2]))
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")
    background Solid(TOKEN_COMPONENT_BUTTON_BG)
    hover_background Solid(TOKEN_COMPONENT_BUTTON_HOVER_BG)

style confirm_button_text:
    properties gui.text_properties("confirm_button")
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG


## Lompati indikator layar #####################################################
##
## layar skip_indicator di tampilkan untuk mengindikasian proses skipping sedang
## dalam proses.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

            text _("Melompati")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## transform digunakan untuk mengkedipkan panah setelah yang lain.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size
    color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND

style skip_triangle:
    ## Kami harus menggunakan font yang mempunyai glyph BLACK RIGHT-POINTING
    ## SMALL TRIANGLE didalamnya.
    font "DejaVuSans.ttf"


## Layar pemberitahuan #########################################################
##
## layar notify digunakan untuk menampilkan pesan kepada pemain. (Seperti,
## ketika game di simpan cepat atau screenshot di ambil.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    padding gui.notify_frame_borders.padding
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

style notify_text:
    properties gui.text_properties("notify")


## Layar NVL ###################################################################
##
## Layar ini digunakan untuk dialog dan menu mode-NVL.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Menampilkan dialog pada vpgrid atau vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Menampilkan menu, jika diberikan. Menu dapat ditampilkan dengan tidak
        ## benar jika config.narrator_menu diatur ke True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## Ini mengendalikan angka maksimum entri mode-NVL yang dapat di tampilkan
## sekaligus.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## Layar gelembung #############################################################
##
## Layar gelembung digunakan untuk menampilkan dialog kepada pemain saat
## menggunakan gelembung ucapan. Layar gelembung mengambil parameter yang sama
## dengan layar ucapkan, harus membuat tampilan dengan id "apa", dan dapat
## membuat tampilan dengan id "kotak nama", "siapa", dan "jendela".
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding int(TOKEN_PRIMITIVE_SPACING__8[:-2])
    top_padding int(TOKEN_PRIMITIVE_SPACING__1[:-2])
    bottom_padding int(TOKEN_PRIMITIVE_SPACING__1[:-2])

style bubble_namebox:
    xalign 0.5

## Warna teks gelembung mengikuti token antarmuka, bukan hitam lokal (M1.5).
style bubble_who:
    xalign 0.5
    textalign 0.5
    color TOKEN_SEMANTIC_COLOR_FOREGROUND

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color TOKEN_SEMANTIC_COLOR_FOREGROUND

## Gelembung memakai permukaan token, bukan PNG (D-06/D-54). Panah pembicara
## pada rancangan butuh bentuk aset gambar; tanpa aset, gelembung menjadi kotak
## permukaan polos dan panah ditandai sebagai belum tersedia (pola M1.5).
define bubble.frame = Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
define bubble.thoughtframe = Solid(TOKEN_SEMANTIC_COLOR_SURFACE)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Versi Mobile(HP/Handphone/Android)
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## Semenjak mouse tidak ada, kami mengganti menu cepat dengan yang menggunakan
## tombol yang lebih besar dan sedikit, yang memudahkan untuk di sentuh.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style "quick_menu"
            style_prefix "quick"

            textbutton _("Kembali") action Rollback()
            textbutton _("Lompati") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Otomatis") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)

style game_menu_outer_frame:
    variant "small"
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 1305

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900
