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
## xsize 400 dan tinggi minimum tombol: nilai tanpa token, ditandai di sini
## sampai M1.4/M1.5 memutuskan padanannya (pola M1.2-M1.3).

screen analisis(kasus):

    modal True

    $ mulai_analisis(kasus)

    frame:
        style "analisis_frame"

        vbox:
            spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
            xfill True
            yfill True

            text _("Analisis Kasus"):
                style "analisis_judul"

            ## Slot kesimpulan: entitas dan jangkar (7.7). Klik slot untuk
            ## menjadikannya aktif; bukti berikutnya yang dipilih masuk ke sini.
            hbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                for nama, _wajib in ANALISIS[kasus]["slots"]:
                    $ terpilih = bukti_slot(nama)
                    button:
                        style "analisis_slot_tombol"
                        selected (analisis_slot_aktif == nama)
                        action PilihSlot(nama)

                        vbox:
                            spacing int(TOKEN_PRIMITIVE_SPACING__1[:-2])

                            text _(nama):
                                style "analisis_slot_nama"

                            if terpilih is not None:
                                text BUKTI[terpilih]["judul"] substitute False:
                                    style "analisis_pilihan_slot"
                            else:
                                text _("(belum dipilih)"):
                                    style "analisis_slot_kosong"

            ## Pilihan bukti: hanya bukti milik pemain (daftar_berkas, M3).
            ## Aktif hanya bila ada slot aktif.
            viewport:
                yfill True
                scrollbars "vertical"
                mousewheel True
                draggable True
                arrowkeys True

                vbox:
                    spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2])

                    for bid, bukti in daftar_berkas():
                        textbutton bukti["judul"] substitute False:
                            style "analisis_bukti_tombol"
                            tooltip bukti["deskripsi"]
                            sensitive (analisis_slot_aktif is not None)
                            action SetSlotBukti(analisis_slot_aktif, bid)

            hbox:
                spacing int(TOKEN_SEMANTIC_SPACING_COMPONENT[:-2])

                textbutton _("Simpulkan"):
                    style "survei_tombol"
                    sensitive pilihan_lengkap()
                    ## Return hasil agar konten menerima "benar"/"sebagian"/
                    ## "salah" dan bisa melanjutkan ke penyelesaian. proses_
                    ## analisis() juga menyimpan hasil ke hasil_analisis (M8.1).
                    ## SimpulkanAnalisis menunda evaluasi sampai tombol diklik
                    ## (jangan pakai `Return(proses_analisis())`: argumen aksi
                    ## dievaluasi tiap restart_interaction, bukan saat klik).
                    action SimpulkanAnalisis()

                textbutton _("Berkas"):
                    style "survei_tombol"
                    action Return(SURVEI_BERKAS)

                textbutton _("Keluar"):
                    style "survei_tombol"
                    action Return(None)


## Saat rasionalitas rendah (M7.3), opsi bertanda "~" disembunyikan; layar ini
## tidak menampilkan daftar opsi bertanda karena pilihan analisis datang dari
## bukti pemain, bukan daftar opsi terpisah. Konten kasus memakai opsi_analisis()
## di syarat tombol dialognya sendiri.


style analisis_frame is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_BACKGROUND)
    xfill True
    yfill True
    xpadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])
    ypadding int(TOKEN_SEMANTIC_SPACING_PAGE[:-2])

style analisis_judul is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
    color TOKEN_COMPONENT_DOSSIER_CARD_FG

## Sorotan slot aktif memakai properti selected_idle_background (mekanisme
## status tombol SDK 8.5.3), bukan gaya "<base>_selected" yang tidak dikenal
## mesin (temuan tinjauan M7 minor 5).
style analisis_slot_tombol is button:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    selected_idle_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    padding (int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2]), int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2]))
    xsize 400
    ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

style analisis_slot_nama is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PRIMARY

style analisis_bukti_tombol is button:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    padding (int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2]), int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2]))
    xsize 400
    ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

style analisis_bukti_tombol_text is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
