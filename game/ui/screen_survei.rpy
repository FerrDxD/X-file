## Layar survei lokasi (FR-05, M3.1). Setiap hotspot adalah tombol transparan
## dengan area koordinat 1920x1080 (gui.init di gui.rpy). Hanya hotspot yang lolos
## syarat yang tampil. Hasil dikembalikan lewat Return: id hotspot, atau konstanta
## protokol survei (SURVEI_BERKAS/SURVEI_LILY/SURVEI_KELUAR) yang dimiliki
## core/investigation.rpy — bukan literal di sini (laporan arsitektur 2026-12-01,
## kandidat 4). Nilai kawatnya tetap sama: id hotspot, "berkas", "lily", "keluar".

screen survei(lokasi):

    for h in daftar_hotspot(lokasi):

        button:
            area h["area"]
            style "survei_hotspot"
            action Return(h["id"])

    hbox:
        xalign 0.5
        yalign 1.0
        spacing int(TOKEN_PRIMITIVE_SPACING__4[:-2])

        textbutton _("Tanya Lily"):
            style "survei_tombol"
            action Return(SURVEI_LILY)

        textbutton _("Berkas"):
            style "survei_tombol"
            action Return(SURVEI_BERKAS)

        textbutton _("Kembali"):
            style "survei_tombol"
            action Return(SURVEI_KELUAR)


style survei_hotspot is button:
    background None
    hover_background TOKEN_COMPONENT_HOTSPOT_HOVER_BG

## Tombol navigasi bersama: dipakai 16 tempat di 9 layar (analisis, basement,
## berkas, laporan, papan, pesan, survei).
##
## Perbaikan 2026-12-07 (temuan rev 0.25, dikerjakan karena ini yang paling
## merugikan pemain): tiga tempat memakai `sensitive` untuk mengunci tombol -
## "Simpulkan" di layar analisis (`sensitive pilihan_lengkap()`), "Buka pintu"
## dan "Konfirmasi" di basement - tetapi gaya ini tidak punya
## `insensitive_background` maupun `insensitive_color`. Akibatnya tombol yang
## mati tampak persis sama dengan yang hidup: pemain mengklik "Simpulkan" tanpa
## melengkapi slot, tidak terjadi apa-apa, dan tidak ada satu pun petunjuk
## kenapa. Itu dead-end yang menipu, bukan sekadar kotak yang tak terlihat.
##
## Keadaan mati dibuat semantik, bukan sekadar lebih gelap: bidangnya HILANG
## (`None`) dan teksnya redup, sehingga yang tersisa hanya label - "ini bukan
## tombol". Bidang mati tidak mungkin disamakan dengan latar karena tombol ini
## dipakai di atas adegan bergambar (screen_survei), latar BACKGROUND
## (analisis), dan panel basement, jadi `None` adalah satu-satunya pilihan yang
## benar di semua tempat. Teks redup tetap MUTED_FOREGROUND #8B92A3 - 6.28:1
## lawan BACKGROUND, 5.81:1 lawan SURFACE - karena mematikan tombol tidak boleh
## menyembunyikan informasi.
##
## `hover_background` dinaikkan dari SURFACE_ELEVATED #1E2128 (delta hanya
## 1.12:1 dari bidang diam, praktis tak terasa) ke INK__600 #434856 (2.03:1).
## Nilai ini sama dengan garis diam slot analisis dan tombol bukti, jadi
## kosakata visualnya konsisten; teks #D1D5DE di atasnya tetap 6.21:1.
style survei_tombol is button:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_PRIMITIVE_COLOR_INK__600)
    insensitive_background None
    ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_PRIMITIVE_SPACING__6[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])

style survei_tombol_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_FOREGROUND
    insensitive_color TOKEN_SEMANTIC_COLOR_MUTED_FOREGROUND
