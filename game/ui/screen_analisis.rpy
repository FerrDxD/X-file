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
                    ## Garis tepi membawa status slot (perbaikan 2026-12-07):
                    ## bidang SURFACE di atas latar BACKGROUND cuma 1.08:1, dan
                    ## selected SURFACE_ELEVATED hanya 1.04:1 di atas bidang
                    ## diam - "slot aktif" praktis tak bisa dibedakan. Isi
                    ## dipindah ke lapis dalam (analisis_slot_isi), pola sama
                    ## dengan dialog_garis di screens.rpy; garisnya yang
                    ## berubah warna saat aktif.
                    button:
                        style "analisis_slot_tombol"
                        selected (analisis_slot_aktif == nama)
                        action PilihSlot(nama)

                        frame:
                            style "analisis_slot_isi"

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
                        ## Garis tepi + isi terpisah (perbaikan 2026-12-07),
                        ## sama seperti slot di atas: bidang SURFACE di atas
                        ## latar BACKGROUND cuma 1.08:1, jadi bidangnya tak
                        ## terlihat. Keadaan tombol dibawa garis: diam
                        ## INK__600 (2.14:1), kena kursor INK__400 (5.81:1),
                        ## mati INK__700 (1.48:1) + teks redup. Sebelumnya
                        ## tombol mati (belum ada slot aktif) tampak persis
                        ## sama dengan tombol hidup.
                        button:
                            style "analisis_bukti_tombol"
                            tooltip bukti["deskripsi"]
                            sensitive (analisis_slot_aktif is not None)
                            action SetSlotBukti(analisis_slot_aktif, bid)

                            frame:
                                style "analisis_bukti_isi"

                                text bukti["judul"] substitute False:
                                    style "analisis_bukti_tombol_text"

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
##
## Perbaikan 2026-12-07: bidang slot SURFACE #14161A di atas latar analisis
## BACKGROUND #0B0C0E hanya 1.08:1, dan sorotan lamanya (SURFACE_ELEVATED
## #1E2128) cuma 1.04:1 di atas bidang diam - slot aktif tak bisa dibedakan
## dari slot lain. Sekarang garis tepi yang membawa status: diam INK__600
## #434856 (2.14:1 lawan #0B0C0E, terbaca sebagai bidang), aktif INK__400
## #8B92A3 (5.81:1). Isi pindah ke lapis dalam `analisis_slot_isi` - pola
## bingkai tanpa aset yang sama dengan dialog_garis (screens.rpy) dan
## peringatan_kartu_garis. Garis ini juga yang membuat bidang slot terlihat
## sebagai bidang, bukan teks telanjang di atas latar gelap.
style analisis_slot_tombol is button:
    background TOKEN_PRIMITIVE_COLOR_INK__600
    selected_idle_background TOKEN_PRIMITIVE_COLOR_INK__400
    padding (2, 2, 2, 2)
    xsize 400
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

## Isi slot. `yminimum`, bukan `ysize`: isi slot selalu dua baris (nama slot
## 24px + judul bukti atau "(belum dipilih)" 24px, jarak 4px) sekitar 62px,
## lebih tinggi dari target sentuh 48px - dengan `ysize 48` teksnya melimpah
## keluar bidang. `yminimum` tetap menjaga target sentuh minimum sekaligus
## membiarkan bidang tumbuh mengikuti isinya.
style analisis_slot_isi is frame:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    padding (int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2]),
             int(TOKEN_SEMANTIC_SPACING_COMPONENT_SM[:-2]))
    xfill True

style analisis_slot_nama is gui_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    bold True
    color TOKEN_SEMANTIC_COLOR_PRIMARY

## Tombol bukti di daftar. Perbaikan 2026-12-07 (lanjutan slot di atas):
## bidang SURFACE #14161A di atas latar analisis #0B0C0E hanya 1.08:1 sehingga
## bidangnya tak terlihat, dan tombol yang tidak sensitif (belum ada slot
## aktif) tampak persis sama dengan yang sensitif. Sekarang keadaan dibawa
## garis tepi, isinya pindah ke lapis dalam `analisis_bukti_isi` (pola bingkai
## tanpa aset yang sama dengan dialog_garis):
##   diam        INK__600 #434856 - 2.14:1 lawan latar
##   kena kursor INK__400 #8B92A3 - 5.81:1
##   mati        INK__700 #2C303A - 1.48:1, plus teks redup di bawah
## Garis dibuat tipis 2px supaya teks terang #D1D5DE tidak pernah duduk di atas
## warna terang: isi tetap SURFACE di semua keadaan.
##
## `yminimum`, bukan `ysize`: judul terpanjang ("Konfirmasi ruang listrik
## basement", 33 karakter) membungkus jadi dua baris pada lebar 396px, dan
## dengan `ysize 48` baris keduanya melimpah keluar bidang.
style analisis_bukti_tombol is button:
    background TOKEN_PRIMITIVE_COLOR_INK__600
    hover_background TOKEN_PRIMITIVE_COLOR_INK__400
    insensitive_background TOKEN_PRIMITIVE_COLOR_INK__700
    padding (2, 2, 2, 2)
    xsize 400
    yminimum int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])

## Isi tombol bukti: tetap SURFACE di semua keadaan, padding 8px (pindah dari
## gaya tombol yang sekarang memuat garis tepi).
##
## Padding vertikal 12px, bukan 8px: isi tombol satu baris akan lebih pendek
## dari `yminimum` 48px dan lapis garis menyisakan pita warna garis di bawah
## isi (ditemukan saat menambal layar basement, rev 0.30).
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
