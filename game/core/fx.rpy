## Efek atmosferik (FR-14, FR-18; M5.1-M5.2; ARCHITECT 8.3).
## fx.rpy hanya membaca status_rasio/status_takut dan tidak menghitung ambang
## sendiri (R2). Angka durasi/offset efek belum punya padanan token; ditandai
## di komentar, pola yang sama dengan M1.2-M1.3, sampai token geometri/efek
## diputuskan di M1.5. Channel "ambient" didaftarkan sekali di sini (ARCHITECT
## 8.5), mixer "sfx" supaya ikut volume suara terpisah (PRD bagian 9).
## Semua efek visual adalah transform ATL biasa (tanpa shader) agar aman untuk
## build web beta (AGENTS bagian 9).

init python:
    renpy.music.register_channel("ambient", mixer="sfx", loop=True)
    ## Ambient juga berhenti saat kembali ke menu utama atau memuat save.
    ## Bawaan Ren'Py hanya menghentikan sound/voice/movie.
    if "ambient" not in config.main_menu_stop_channels:
        config.main_menu_stop_channels.append("ambient")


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

## Kombinasi kedip + getar untuk ambang "habis": satu transform komposit,
## karena show_layer_at mengganti (bukan menumpuk) transform layer (temuan
## tinjauan M5 minor 3 — dua pemanggilan berurutan saling menimpa).
transform fx_habis:
    linear 0.05 xoffset -8 yoffset 4 alpha 0.7
    linear 0.05 xoffset 6 yoffset -4 alpha 0.5
    linear 0.05 xoffset -4 yoffset 2 alpha 0.7
    linear 0.05 xoffset 0 yoffset 0 alpha 1.0

## Blackout singkat (alpha puncak 0.85, ~0.3 s). Diberi nama fx_blackout agar
## jujur dengan perilakunya — bukan noise/statik (temuan tinjauan M5 minor 4).
transform fx_blackout:
    alpha 0.0
    linear 0.1 alpha 0.15
    linear 0.12 alpha 0.85
    linear 0.1 alpha 0.0


## === Fungsi efek (M5.1) =================================================

init python:
    FX_LAYER = "master"
    ## Image blackout dari Solid token, tanpa aset gambar (web-first). Solid
    ## polos mengisi seluruh area yang tersedia, tanpa ukuran tetap (temuan
    ## tinjauan M5 minor 2).
    renpy.image("fx_blackout", Solid(TOKEN_PRIMITIVE_COLOR_BLACK))

    def _fx_boleh():
        ## Efek hanya sah di luar fase init, dengan alasan berbeda per fungsi
        ## (tinjauan kerangka uji, minor): renpy.show/renpy.hide dan
        ## renpy.music.play melempar saat init; renpy.show_layer_at tidak
        ## melempar, tapi menulis scene list konteks init sehingga efeknya
        ## nyangkut di state awal. Ambang bisa terhitung saat init (mis. uji
        ## developer memicu cek_ambang), jadi setiap efek menjaga dirinya.
        return not renpy.is_init_phase()

    def kedip_lampu():
        if not _fx_boleh():
            return
        renpy.show_layer_at(fx_kedip_lampu, FX_LAYER, reset=True)

    def getar_layar():
        if not _fx_boleh():
            return
        renpy.show_layer_at(fx_getar_layar, FX_LAYER, reset=True)

    def efek_habis():
        if not _fx_boleh():
            return
        renpy.show_layer_at(fx_habis, FX_LAYER, reset=True)

    def putar_suara(berkas):
        ## Efek suara pendek di channel "sound". Aman bila berkas belum termuat
        ## atau gagal diputar (mis. audio diblokir browser): cerita tetap lanjut
        ## tanpa suara, bukan berhenti karena galat audio.
        if not _fx_boleh():
            return
        if not renpy.loadable(berkas):
            return
        try:
            renpy.sound.play(berkas)
        except Exception:
            pass

    def mulai_dengung(berkas):
        if not _fx_boleh():
            return
        if not renpy.loadable(berkas):
            return
        try:
            renpy.music.play(berkas, channel="ambient", loop=True)
        except Exception:
            pass

    def hentikan_dengung():
        ## Guard di sini redundan (music.stop sudah diam saat init) — disimpan
        ## untuk simetri dengan mulai_dengung() saja.
        if not _fx_boleh():
            return
        renpy.music.stop(channel="ambient")

    def tampil_blackout():
        if not _fx_boleh():
            return
        renpy.show("fx_blackout", at_list=[fx_blackout], layer="screens", zorder=50)

    def sembunyikan_blackout():
        ## Pasangan hide untuk tampil_blackout(), supaya image Solid tidak
        ## tinggal selamanya di scene list setelah animasinya selesai
        ## (temuan tinjauan M5 mayor 1).
        if not _fx_boleh():
            return
        renpy.hide("fx_blackout")

    def cek_fx_ambang(status_baru):
        ## Dipanggil mesin meteran saat ambang baru tercapai (M5.2). Murni
        ## routing berdasarkan status yang baru tercapai — ambang tetap
        ## dihitung di mesin meteran (R2), dan efek sendiri yang menjaga
        ## fase init (_fx_boleh). Saat ambang lain tercapai, sisa image
        ## blackout dibersihkan (animasinya satu-lempar ~0.32 s; image tak
        ## terlihat tidak boleh tinggal sampai save berikutnya).
        if status_baru in ("tinggi", "penuh"):
            kedip_lampu()
            ## Status naik lagi: bersihkan sisa blackout dari ambang "rendah".
            sembunyikan_blackout()
        elif status_baru == "rendah":
            tampil_blackout()
        elif status_baru == "habis":
            efek_habis()
            tampil_blackout()


## === Efek reaktif status (M5.2) =========================================

screen fx_reaktif():
    ## Overlay gangguan saat meteran ekstrem. Membaca status saja (R2).
    if status_takut == "penuh" or status_rasio == "habis":
        add Solid(TOKEN_SEMANTIC_COLOR_DANGER) alpha 0.05
