## Layar Arsip Tugas (menu utama; FR-15 galeri ending + arsip laporan Zayn).
## Menampilkan daftar kasus yang dapat dibuka-tutup (klik kasus untuk
## menampilkan/menyembunyikan daftar ending yang tersedia), status kasus
## (selesai / dihentikan / belum selesai), laporan tertulis Zayn dari
## `persistent.laporan_arsip`, serta penanda kasus berikutnya ("Segera Hadir")
## di ujung berkas.
##
## Hanya membaca registry `ENDINGS` (tanpa mengubahnya) dan data persistent.
## Semua teks dari data konten ditampilkan dengan `substitute False`.
##
## Arah visual: lembar arsip Paper-over-Ink (DESIGN.md) dengan hierarki datar
## — satu lembar `paper` berbingkai `paper-border` di atas `background`,
## dipisah dengan garis hairline 2px (tanpa kartu bersarang). Font memakai
## `gui.name_text_font` (Merriweather), `gui.interface_text_font` (Inter), dan
## `gui.code_font` (JetBrains Mono) agar konsisten dengan menu utama.
##
## Tata letak 1920x1080:
##   arsip_latar padding (48, 48) -> lembar luar 1824 x 984
##   arsip_lembar_garis padding 4 -> lembar dalam 1816 x 976
##   arsip_lembar padding (40, 36) -> isi 1736 x 904
##   header 104 + garis 2 + jarak 24 + isi 686 + jarak 24 + garis 2 + jarak 14 + footer 48 = 904
##   kolom kiri 640 + jarak 32 + garis 2 + jarak 40 + kolom kanan 1022 = 1736

init python:
    ## Label judul kasus untuk tampilan arsip. Kasus baru tanpa entri di sini
    ## tetap tampil dengan kode ID huruf besar (mis. "Kasus C02").
    ARSIP_LABEL_KASUS = {
        "c01": "Hotel di Jakarta Barat",
        "c02": "Kuyang di Kampung Banten",
    }

    ARSIP_URUTAN_AKHIR = ("baik", "netral", "buruk", "menyerah")

    def _arsip_urut_ending(ending_id):
        bagian = ending_id.rsplit("_", 1)
        if len(bagian) == 2 and bagian[1] in ARSIP_URUTAN_AKHIR:
            return (ARSIP_URUTAN_AKHIR.index(bagian[1]), ending_id)
        return (len(ARSIP_URUTAN_AKHIR), ending_id)

    def _arsip_daftar_kasus():
        per_kasus = {}
        for ending_id in ENDINGS:
            kasus = ending_id.split("_", 1)[0]
            per_kasus.setdefault(kasus, []).append(ending_id)

        hasil = []
        for kasus in sorted(per_kasus.keys()):
            daftar = sorted(per_kasus[kasus], key=_arsip_urut_ending)
            judul = ARSIP_LABEL_KASUS.get(kasus, "Kasus " + kasus.upper())
            hasil.append((kasus, judul, daftar))
        return hasil

    def _arsip_status_kasus(daftar_ending_id):
        terbuka = persistent.endings or set()
        ada_selesai = any(
            eid in terbuka and not eid.endswith("_menyerah")
            for eid in daftar_ending_id
        )
        if ada_selesai:
            return ("SELESAI", "selesai")
        ada_menyerah = any(
            eid in terbuka and eid.endswith("_menyerah")
            for eid in daftar_ending_id
        )
        if ada_menyerah:
            return ("DIHENTIKAN", "dihentikan")
        return ("BELUM SELESAI", "belum")

    def _arsip_pilihan_kasus_awal():
        daftar = _arsip_daftar_kasus()
        if daftar:
            return "kasus:" + daftar[0][0]
        return "segera_hadir"

    def _arsip_hitung_ending(daftar_ending_id=None):
        terbuka = persistent.endings or set()
        if daftar_ending_id is None:
            sumber = list(ENDINGS.keys())
        else:
            sumber = daftar_ending_id
        jumlah_terbuka = sum(1 for eid in sumber if eid in terbuka)
        return jumlah_terbuka, len(sumber)

    def _arsip_toggle_kasus(kasus_terbuka, kasus_id):
        return set(kasus_terbuka) ^ set([kasus_id])


transform arsip_masuk:
    alpha 0.0
    easeout_cubic 0.25 alpha 1.0


screen arsip_tugas():

    tag menu

    ## Daftar ending dimulai tertutup; klik berkas kasus untuk membuka/menutup.
    default kasus_terbuka = set()
    default pilihan_id = _arsip_pilihan_kasus_awal()

    $ daftar_kasus = _arsip_daftar_kasus()
    $ kasus_map = dict((k, (j, d)) for k, j, d in daftar_kasus)
    $ ending_terbuka = persistent.endings or set()
    $ laporan_arsip = persistent.laporan_arsip or {}
    $ jml_terbuka, jml_total = _arsip_hitung_ending()

    frame:
        style "arsip_latar"

        frame:
            style "arsip_lembar_garis"
            at arsip_masuk

            frame:
                style "arsip_lembar"

                vbox:
                    xfill True
                    yfill True
                    spacing 0

                    ## Header: judul langsung memimpin, progres di kanan.
                    fixed:
                        xfill True
                        ysize 104

                        vbox:
                            xalign 0.0
                            yalign 0.5
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text _("Arsip Tugas"):
                                style "arsip_judul"

                            text _("Status kasus, galeri ending, dan laporan tertulis Zayn."):
                                style "arsip_petunjuk"

                        vbox:
                            xalign 1.0
                            yalign 0.5
                            spacing 2

                            text ("%d / %d" % (jml_terbuka, jml_total)) substitute False:
                                style "arsip_hitung_angka"
                                xalign 1.0

                            text _("ending terbuka"):
                                style "arsip_hitung_label"
                                xalign 1.0

                    frame:
                        style "arsip_garis_h"

                    null height int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                    ## Isi dua kolom dipisah satu garis vertikal tipis.
                    hbox:
                        xfill True
                        ysize 686
                        spacing 0

                        ## Kolom kiri: daftar kasus (accordion) + Segera Hadir.
                        viewport:
                            xsize 640
                            yfill True
                            scrollbars "vertical"
                            mousewheel True
                            draggable True
                            arrowkeys True

                            frame:
                                style "arsip_viewport_pad"

                                vbox:
                                    xfill True
                                    spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                    for kasus_id, judul_kasus, daftar_eid in daftar_kasus:
                                        $ status_label, status_kode = _arsip_status_kasus(daftar_eid)
                                        $ terbuka_ini = kasus_id in kasus_terbuka
                                        $ kasus_terpilih = (pilihan_id == "kasus:" + kasus_id)
                                        $ k_buka, k_total = _arsip_hitung_ending(daftar_eid)

                                        ## Baris berkas kasus: klik untuk buka/tutup daftar ending.
                                        button:
                                            style (
                                                "arsip_kasus_btn_aktif"
                                                if (terbuka_ini or kasus_terpilih)
                                                else "arsip_kasus_btn"
                                            )
                                            action [
                                                SetScreenVariable(
                                                    "kasus_terbuka",
                                                    _arsip_toggle_kasus(kasus_terbuka, kasus_id),
                                                ),
                                                SetScreenVariable("pilihan_id", "kasus:" + kasus_id),
                                            ]

                                            vbox:
                                                xfill True
                                                spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                fixed:
                                                    xfill True
                                                    ysize 28

                                                    hbox:
                                                        xalign 0.0
                                                        yalign 0.5
                                                        spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])

                                                        text ("%s" % kasus_id.upper()) substitute False:
                                                            style "arsip_kasus_kode"
                                                            yalign 0.5

                                                        frame:
                                                            style ("arsip_badge_" + status_kode)
                                                            yalign 0.5

                                                            text status_label:
                                                                style ("arsip_badge_text_" + status_kode)

                                                    text ("%d / %d ending" % (k_buka, k_total)) substitute False:
                                                        style "arsip_kasus_rasio"
                                                        xalign 1.0
                                                        yalign 0.5

                                                fixed:
                                                    xfill True
                                                    ysize 34

                                                    text judul_kasus substitute False:
                                                        style "arsip_kasus_judul"
                                                        xalign 0.0
                                                        yalign 0.5

                                                    text (_("Tutup daftar") if terbuka_ini else _("Buka daftar")):
                                                        style (
                                                            "arsip_toggle_buka"
                                                            if terbuka_ini
                                                            else "arsip_toggle_tutup"
                                                        )
                                                        xalign 1.0
                                                        yalign 0.5

                                        ## Daftar ending hanya tampil ketika kasus sedang dibuka.
                                        if terbuka_ini:
                                            hbox:
                                                xfill True
                                                spacing 0

                                                null width 16

                                                frame:
                                                    style "arsip_garis_v"

                                                null width 12

                                                vbox:
                                                    xfill True
                                                    spacing 0

                                                    for eid in daftar_eid:
                                                        $ sudah_terbuka = eid in ending_terbuka
                                                        $ terpilih = (pilihan_id == eid)
                                                        $ entri = ENDINGS[eid]
                                                        $ nama_tampil = entri["judul"] if sudah_terbuka else _("Belum tercapai")

                                                        button:
                                                            style (
                                                                "arsip_ending_btn_terpilih"
                                                                if terpilih
                                                                else "arsip_ending_btn"
                                                            )
                                                            action SetScreenVariable("pilihan_id", eid)

                                                            fixed:
                                                                xfill True
                                                                ysize 40

                                                                text nama_tampil substitute False:
                                                                    style (
                                                                        "arsip_ending_judul_terpilih"
                                                                        if (terpilih and sudah_terbuka)
                                                                        else (
                                                                            "arsip_ending_judul_buka"
                                                                            if sudah_terbuka
                                                                            else "arsip_ending_judul_kunci"
                                                                        )
                                                                    )
                                                                    xalign 0.0
                                                                    yalign 0.5

                                                                if sudah_terbuka:
                                                                    text _("TERBUKA"):
                                                                        style "arsip_ending_status_buka"
                                                                        xalign 1.0
                                                                        yalign 0.5
                                                                else:
                                                                    text _("TERKUNCI"):
                                                                        style "arsip_ending_status_kunci"
                                                                        xalign 1.0
                                                                        yalign 0.5

                                                        frame:
                                                            style "arsip_garis_tipis"

                                        frame:
                                            style "arsip_garis_h"

                                    null height int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                    ## Penanda kasus berikutnya di ujung berkas.
                                    button:
                                        style (
                                            "arsip_segera_btn_aktif"
                                            if pilihan_id == "segera_hadir"
                                            else "arsip_segera_btn"
                                        )
                                        action SetScreenVariable("pilihan_id", "segera_hadir")

                                        fixed:
                                            xfill True
                                            ysize 40

                                            text _("Segera Hadir"):
                                                style "arsip_segera_judul"
                                                xalign 0.0
                                                yalign 0.5

                                            frame:
                                                style "arsip_badge_belum"
                                                xalign 1.0
                                                yalign 0.5

                                                text _("SEGERA HADIR"):
                                                    style "arsip_badge_text_belum"

                        null width int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

                        frame:
                            style "arsip_garis_v"

                        null width 40

                        ## Kolom kanan: ruang baca konsisten rata atas (top-aligned).
                        frame:
                            style "arsip_kolom_kanan"

                            if pilihan_id == "segera_hadir":
                                vbox:
                                    xmaximum 780
                                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                    fixed:
                                        xfill True
                                        ysize 48

                                        text _("Segera Hadir"):
                                            style "arsip_detail_judul"
                                            xalign 0.0
                                            yalign 0.5

                                        frame:
                                            style "arsip_badge_belum"
                                            xalign 1.0
                                            yalign 0.5

                                            text _("KASUS BERIKUTNYA"):
                                                style "arsip_badge_text_belum"

                                    frame:
                                        style "arsip_garis_h"

                                    text _("Berkas kasus berikutnya masih menunggu penugasan. Status penyelesaian, daftar ending, dan laporan tertulis Zayn akan dicatat di arsip ini begitu kasus baru tersedia."):
                                        style "arsip_detail_teks"

                            elif pilihan_id.startswith("kasus:") and pilihan_id[6:] in kasus_map:
                                $ kasus_sel = pilihan_id[6:]
                                $ judul_kasus_sel, daftar_eid_sel = kasus_map[kasus_sel]
                                $ st_label_sel, st_kode_sel = _arsip_status_kasus(daftar_eid_sel)
                                $ k_buka_sel, k_total_sel = _arsip_hitung_ending(daftar_eid_sel)
                                $ sedang_buka = kasus_sel in kasus_terbuka

                                vbox:
                                    xmaximum 780
                                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                    fixed:
                                        xfill True
                                        ysize 48

                                        text judul_kasus_sel substitute False:
                                            style "arsip_detail_judul"
                                            xalign 0.0
                                            yalign 0.5

                                        hbox:
                                            xalign 1.0
                                            yalign 0.5
                                            spacing int(TOKEN_PRIMITIVE_SPACING__3[:-2])

                                            text ("%s" % kasus_sel.upper()) substitute False:
                                                style "arsip_kasus_kode"
                                                yalign 0.5

                                            frame:
                                                style ("arsip_badge_" + st_kode_sel)
                                                yalign 0.5

                                                text st_label_sel:
                                                    style ("arsip_badge_text_" + st_kode_sel)

                                    frame:
                                        style "arsip_garis_h"

                                    hbox:
                                        spacing 64

                                        vbox:
                                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                            text _("ENDING TERCAPAI"):
                                                style "arsip_meta_label"

                                            text ("%d dari %d" % (k_buka_sel, k_total_sel)) substitute False:
                                                style "arsip_meta_nilai"

                                        vbox:
                                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                            text _("DAFTAR ENDING"):
                                                style "arsip_meta_label"

                                            text (_("Terbuka") if sedang_buka else _("Tertutup")):
                                                style "arsip_meta_nilai"

                                    text (
                                        _("Pilih salah satu ending di sebelah kiri untuk membaca ringkasan dan laporan tertulis Zayn.")
                                        if sedang_buka
                                        else _("Klik baris kasus di sebelah kiri untuk membuka daftar ending yang tersedia.")
                                    ):
                                        style "arsip_detail_sekunder"

                            elif pilihan_id in ENDINGS and pilihan_id in ending_terbuka:
                                $ entri_sel = ENDINGS[pilihan_id]
                                $ lap_sel = laporan_arsip.get(pilihan_id)
                                $ kasus_sel = pilihan_id.split("_", 1)[0]
                                $ judul_kasus_sel = ARSIP_LABEL_KASUS.get(kasus_sel, "Kasus " + kasus_sel.upper())
                                $ adalah_menyerah = pilihan_id.endswith("_menyerah")

                                viewport:
                                    xfill True
                                    yfill True
                                    scrollbars "vertical"
                                    mousewheel True
                                    draggable True
                                    arrowkeys True

                                    frame:
                                        style "arsip_viewport_pad"

                                        vbox:
                                            xmaximum 780
                                            spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                            fixed:
                                                xfill True
                                                ysize 48

                                                text entri_sel["judul"] substitute False:
                                                    style "arsip_detail_judul"
                                                    xalign 0.0
                                                    yalign 0.5

                                                text ("%s — %s" % (kasus_sel.upper(), judul_kasus_sel)) substitute False:
                                                    style "arsip_meta_ref"
                                                    xalign 1.0
                                                    yalign 0.5

                                            frame:
                                                style "arsip_garis_h"

                                            if lap_sel is not None:
                                                hbox:
                                                    spacing 64

                                                    vbox:
                                                        spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                                        text _("KEPUTUSAN"):
                                                            style "arsip_meta_label"

                                                        text lap_sel["label_cara"] substitute False:
                                                            style "arsip_meta_nilai"

                                                    if lap_sel.get("hasil_analisis"):
                                                        vbox:
                                                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                                            text _("HASIL SIMPULAN"):
                                                                style "arsip_meta_label"

                                                            text lap_sel["hasil_analisis"].capitalize() substitute False:
                                                                style "arsip_meta_nilai"

                                                vbox:
                                                    spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                    text _("LAPORAN ZAYN"):
                                                        style "arsip_meta_label"

                                                    text lap_sel["teks_laporan"] substitute False:
                                                        style "arsip_detail_teks"

                                                if lap_sel.get("teks_alasan"):
                                                    frame:
                                                        style "arsip_catatan_garis"

                                                        frame:
                                                            style "arsip_catatan_isi"

                                                            text lap_sel["teks_alasan"] substitute False:
                                                                style "arsip_catatan_teks"

                                                if lap_sel.get("teks_koordinator"):
                                                    vbox:
                                                        spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                        text _("CATATAN KOORDINATOR"):
                                                            style "arsip_meta_label"

                                                        text lap_sel["teks_koordinator"] substitute False:
                                                            style "arsip_detail_sekunder"

                                                if lap_sel.get("temuan"):
                                                    vbox:
                                                        spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                        text _("TEMUAN TERCATAT (%d)" % len(lap_sel["temuan"])):
                                                            style "arsip_meta_label"

                                                        vbox:
                                                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                                                            for no_temuan, judul_temuan in enumerate(lap_sel["temuan"], 1):
                                                                text ("%02d.  %s" % (no_temuan, judul_temuan)) substitute False:
                                                                    style "arsip_temuan_item"

                                            else:
                                                if adalah_menyerah:
                                                    frame:
                                                        style "arsip_catatan_garis"

                                                        frame:
                                                            style "arsip_catatan_isi"

                                                            text _("Kasus dihentikan sebelum selesai — tidak ada laporan penyelesaian dan tidak ada pencairan."):
                                                                style "arsip_catatan_teks"

                                                vbox:
                                                    spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                    text _("RINGKASAN"):
                                                        style "arsip_meta_label"

                                                    text entri_sel["teks_laporan"] substitute False:
                                                        style "arsip_detail_teks"

                                                if entri_sel.get("teks_koordinator"):
                                                    vbox:
                                                        spacing int(TOKEN_PRIMITIVE_SPACING__2[:-2])

                                                        text _("CATATAN KOORDINATOR"):
                                                            style "arsip_meta_label"

                                                        text entri_sel["teks_koordinator"] substitute False:
                                                            style "arsip_detail_sekunder"

                            else:
                                vbox:
                                    xmaximum 780
                                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                                    fixed:
                                        xfill True
                                        ysize 48

                                        text _("Ending belum tercapai"):
                                            style "arsip_detail_judul_redup"
                                            xalign 0.0
                                            yalign 0.5

                                        frame:
                                            style "arsip_badge_belum"
                                            xalign 1.0
                                            yalign 0.5

                                            text _("TERKUNCI"):
                                                style "arsip_badge_text_belum"

                                    frame:
                                        style "arsip_garis_h"

                                    text _("Selesaikan kasus untuk membuka catatan ending ini beserta laporan tertulis Zayn."):
                                        style "arsip_detail_sekunder"

                    null height int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])

                    frame:
                        style "arsip_garis_h"

                    null height 14

                    ## Footer: petunjuk singkat kiri, tombol utama kanan.
                    fixed:
                        xfill True
                        ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

                        text _("Klik berkas kasus untuk membuka atau menutup daftar ending."):
                            style "arsip_footer_ket"
                            xalign 0.0
                            yalign 0.5

                        textbutton _("Kembali"):
                            style "arsip_primary"
                            xalign 1.0
                            yalign 0.5
                            action Return()


## Gaya Arsip Tugas — hierarki datar Paper-over-Ink tanpa kartu bersarang.

style arsip_latar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style arsip_lembar_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (4, 4, 4, 4)
    xfill True
    yfill True

style arsip_lembar is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER)
    xpadding 40
    ypadding 36
    xfill True
    yfill True

style arsip_viewport_pad is frame:
    background None
    padding (0, 0, 14, 0)
    xfill True

style arsip_garis_h is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    xfill True
    ysize 2

style arsip_garis_tipis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    xfill True
    ysize 1

style arsip_garis_v is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    xsize 2
    yfill True

style arsip_judul is gui_text:
    font gui.name_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style arsip_petunjuk is gui_text:
    font gui.interface_text_font
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style arsip_hitung_angka is gui_text:
    font gui.code_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style arsip_hitung_label is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Baris berkas kasus (accordion toggle; nyaman untuk layar sentuh).
style arsip_kasus_btn is button:
    xfill True
    yminimum 86
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    background None
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)

style arsip_kasus_btn_aktif is button:
    xfill True
    yminimum 86
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)

style arsip_kasus_kode is gui_text:
    font gui.code_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600

style arsip_kasus_judul is gui_text:
    font gui.name_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style arsip_kasus_rasio is gui_text:
    font gui.code_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style arsip_toggle_buka is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style arsip_toggle_tutup is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Badge status kasus (kontras >= 5.4:1).
style arsip_badge_selesai is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_EMERALD__700)
    xpadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__1[:-2])

style arsip_badge_text_selesai is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_WHITE
    kerning 1.5

style arsip_badge_dihentikan is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    xpadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__1[:-2])

style arsip_badge_text_dihentikan is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_WHITE
    kerning 1.5

style arsip_badge_belum is frame:
    background Solid(TOKEN_PRIMITIVE_COLOR_PAPER__200)
    xpadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__1[:-2])

style arsip_badge_text_belum is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    kerning 1.5

## Baris ending (tersembunyi sampai kasus diklik; tinggi sentuh >= 56px).
style arsip_ending_btn is button:
    xfill True
    yminimum 56
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])
    background None
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_PAPER__200)

style arsip_ending_btn_terpilih is button:
    xfill True
    yminimum 56
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__2[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)

style arsip_ending_judul_buka is gui_text:
    font gui.name_text_font
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style arsip_ending_judul_terpilih is gui_text:
    font gui.name_text_font
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style arsip_ending_judul_kunci is gui_text:
    font gui.interface_text_font
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style arsip_ending_status_buka is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_AMBER__700
    kerning 1.5

style arsip_ending_status_kunci is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 1.5

## Baris "Segera Hadir" di ujung berkas.
style arsip_segera_btn is button:
    xfill True
    yminimum 64
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    background None
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)

style arsip_segera_btn_aktif is button:
    xfill True
    yminimum 64
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)

style arsip_segera_judul is gui_text:
    font gui.name_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

## Kolom kanan: ruang baca laporan rata atas (konsisten di semua state).
style arsip_kolom_kanan is frame:
    background None
    xfill True
    yfill True
    padding (0, 6, 0, 0)

style arsip_detail_judul is gui_text:
    font gui.name_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_AMBER__700

style arsip_detail_judul_redup is gui_text:
    font gui.name_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_HEADING[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style arsip_meta_ref is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style arsip_meta_label is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    bold True
    color TOKEN_PRIMITIVE_COLOR_INK__600
    kerning 2.0

style arsip_meta_nilai is gui_text:
    font gui.name_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND

style arsip_detail_teks is gui_text:
    font gui.interface_text_font
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    line_spacing 8

style arsip_detail_sekunder is gui_text:
    font gui.interface_text_font
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600
    line_spacing 8

style arsip_temuan_item is gui_text:
    font gui.interface_text_font
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    line_spacing 4

style arsip_catatan_garis is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_BORDER)
    padding (2, 2, 2, 2)
    xfill True

style arsip_catatan_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_PAPER_ELEVATED)
    xpadding int(TOKEN_SEMANTIC_SPACING_COMPONENT_LG[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])
    xfill True

style arsip_catatan_teks is gui_text:
    font gui.interface_text_font
    size int(TOKEN_PRIMITIVE_FONTSIZE_SM[:-2])
    color TOKEN_SEMANTIC_COLOR_PAPER_FOREGROUND
    line_spacing 6

style arsip_footer_ket is gui_text:
    font gui.interface_text_font
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_CAPTION[:-2])
    color TOKEN_PRIMITIVE_COLOR_INK__600

style arsip_primary is button:
    xminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    ypadding int(TOKEN_COMPONENT_BUTTON_PADDING_Y[:-2])
    background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__700)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_AMBER__500)

style arsip_primary_text is button_text:
    font gui.interface_text_font
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_STAMP_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_PRIMARY_FOREGROUND
