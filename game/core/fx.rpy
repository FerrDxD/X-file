## Efek atmosferik (FR-14, FR-18; M5.1-M5.2; ARCHITECT 8.3).
## fx.rpy hanya membaca status_rasio/status_takut dan tidak menghitung ambang
## sendiri (R2). Angka durasi/offset efek belum punya padanan token; ditandai
## di komentar, pola yang sama dengan M1.2-M1.3, sampai token geometri/efek
## diputuskan di M1.5. Channel "ambient" didaftarkan sekali di sini (ARCHITECT
## 8.5), mixer "sfx" supaya ikut volume suara terpisah (PRD bagian 9).

init python:
    renpy.music.register_channel("ambient", mixer="sfx", loop=True)


## === Transform efek (M5.1) ==============================================
## Angka durasi dan offset di bawah ini ditandai sebagai nilai tanpa token.

transform fx_kedip_lampu:
    alpha 1.0
    choice:
        alpha 0.85
    choice:
        alpha 0.6
        choice:
            alpha 0.8
    linear 0.08 alpha 1.0

transform fx_getar_layar:
    linear 0.05 xoffset -8 yoffset 4
    linear 0.05 xoffset 6 yoffset -4
    linear 0.05 xoffset -4 yoffset 2
    linear 0.05 xoffset 0 yoffset 0

transform fx_noise_overlay:
    alpha 0.0
    linear 0.1 alpha 0.15
    linear 0.12 alpha 1.0
    linear 0.1 alpha 0.0


## === Fungsi efek (M5.1) =================================================

init python:
    FX_LAYER = "master"
    ## Image noise dibuat dari Solid token, tanpa aset gambar (web-first).
    FX_NOISE = Solid(TOKEN_PRIMITIVE_COLOR_BLACK, xysize=(1920, 1080))
    renpy.image("fx_noise", FX_NOISE)

    def kedip_lampu():
        renpy.show_layer_at(fx_kedip_lampu, FX_LAYER, reset=True)

    def getar_layar():
        renpy.show_layer_at(fx_getar_layar, FX_LAYER, reset=True)

    def mulai_dengung(berkas):
        renpy.music.play(berkas, channel="ambient", loop=True)

    def hentikan_dengung():
        renpy.music.stop(channel="ambient")

    def tampil_noise():
        renpy.show("fx_noise", at_list=[fx_noise_overlay], layer="screens", zorder=50)

    def cek_fx_ambang(status_baru):
        ## Dipanggil mesin meteran saat ambang baru tercapai (M5.2). Pilihan
        ## efek berdasarkan status yang baru tercapai; ambang tetap dihitung
        ## di mesin meteran (R2).
        if status_baru == "tinggi" or status_baru == "penuh":
            kedip_lampu()
        elif status_baru == "rendah":
            tampil_noise()
        elif status_baru == "habis":
            kedip_lampu()
            getar_layar()


## === Efek reaktif status (M5.2) =========================================

screen fx_reaktif():
    ## Overlay gangguan saat meteran ekstrem. Membaca status saja (R2).
    if status_takut == "penuh" or status_rasio == "habis":
        add Solid(TOKEN_SEMANTIC_COLOR_DANGER) alpha 0.05
