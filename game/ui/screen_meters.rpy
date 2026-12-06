## Tampilan meteran (FR-16, M4.1). Dua bar tanpa label nama dan tanpa ikon,
## dibedakan lewat posisi tetap (rasionalitas kiri atas, ketakutan kanan atas)
## dan arah isi berlawanan — bukan hanya warna — agar tetap terbaca tanpa
## warna (ARCHITECT 8.4, DIRECTION D-22/D-23). Layar ini hanya menampilkan
## nilai milik M2 dan tidak menghitung apa pun (R2).
##
## Bar memakai MeterBar, bukan FieldValue: FieldValue membuat penyesuaian yang
## bisa diseret pemain, dan penyeretan itu menulis meteran.nilai langsung
## tanpa lewat Meter.ubah()/cek_ambang() (hasil tinjauan M4, MAYOR 1).
## MeterBar hanya membaca nilai dan membuat penyesuaian yang tidak bisa
## diatur; layar overlay dievaluasi ulang tiap interaksi, jadi bar tetap
## bergerak saat nilai berubah.
##
## Posisi dan ukuran mengikuti DIRECTION (D-24/D-25): rasionalitas di pojok
## kiri atas (x=48, y=48), ketakutan di pojok kanan atas (x=1440, y=48),
## masing-masing 400x32px dengan track 16px, tanpa label dan tanpa ikon.
## Angka posisi/ukuran belum punya padanan token — ditandai di sini, seperti
## nilai tanpa token lain (pola M1.2/M1.3).

init python:

    class MeterBar(BarValue):
        ## BarValue hanya-baca untuk objek Meter milik M2 (kontrak 7.10);
        ## adjustable=False mengikuti pola AnimatedValue di 00barvalues.rpy.
        ## `balik` membalik arah isi (D-23): untuk rasionalitas yang terisi dari
        ## kanan, nilai yang diserahkan ke bar dibalik (rentang - nilai) sehingga
        ## bagian terisi tetap tumbuh saat nilai naik tetapi menempel di kanan.
        identity_fields = ("meter",)
        equality_fields = ("rentang", "balik")

        def __init__(self, meter, rentang, balik=False):
            self.meter = meter
            self.rentang = rentang
            self.balik = balik

        def get_adjustment(self):
            nilai = self.meter.nilai
            if self.balik:
                nilai = self.rentang - nilai
            self.adjustment = ui.adjustment(
                value=nilai,
                range=self.rentang,
                adjustable=False,
            )
            return self.adjustment


screen layar_meteran():

    ## Rasionalitas — pojok kiri atas (x=48, y=48), 400x32 (D-24/D-25).
    fixed:
        xpos 48
        ypos 48
        xysize (400, 32)

        frame:
            style "meteran_track"
            xsize 400
            ysize 16
            yalign 0.5

            bar:
                value MeterBar(rasionalitas, RASIO_MAKS, balik=True)
                style "meteran_bar_rasio"
                xfill True
                yfill True

    ## Ketakutan — pojok kanan atas (x=1440, y=48), 400x32 (D-24/D-25).
    fixed:
        xpos 1440
        ypos 48
        xysize (400, 32)

        frame:
            style "meteran_track"
            xsize 400
            ysize 16
            yalign 0.5

            bar:
                value MeterBar(ketakutan, TAKUT_MAKS)
                style "meteran_bar_takut"
                xfill True
                yfill True


## Jalur (track): bingkai 2px ink400 #8B92A3 di sekeliling isi supaya tepi
## terpisah dari track #1E2128 dan dari meja #14161A (D-23). Tinta #14161A
## sebelumnya tidak terlihat (1.1:1); ink400 = 5.17:1 di track, 5.81:1 di meja.
## Sudut membulat (radius full 9999px, D-25) tidak tersedia tanpa aset gambar —
## ditandai, mengikuti pola layar lain (M1.5).
style meteran_track is frame:
    background TOKEN_PRIMITIVE_COLOR_INK__400
    padding (2, 2, 2, 2)

## Isi bar dari token meter (tanpa label); jalur kosong dari token track.
## Fill diperkuat (A-05) agar kontras >= 4.5:1 (D-26): baseline slate500
## (#3B82F6, 4.38:1) dan crimson600 (#DC2626, 3.34:1) di bawah ambang, dan
## crimson600 tidak bisa mencapai 4.5:1 terhadap warna track mana pun (maks.
## 4.35:1 lawan hitam). Dipakai slate400 (6.34:1) dan crimson400 (5.82:1)
## terhadap track #1E2128 yang sudah lolos.
##
## Arah isi berlawanan (D-23): rasionalitas terisi dari kanan (right_bar),
## ketakutan dari kiri (left_bar) — bukan dibedakan hanya lewat warna.
##
## ysize 12 wajib: `style bar` mewarisi ysize gui.bar_size (48px), sehingga
## bar setinggi 48 memaksa frame track tumbuh ke 50px — bukan track 16px di
## dalam kotak 32px seperti D-24/D-25. 12 = 16px track dikurangi padding 2px
## di atas dan di bawah.
style meteran_bar_rasio is bar:
    ysize 12
    left_bar Solid(TOKEN_COMPONENT_METER_TRACK_BG)
    right_bar Solid(TOKEN_SEMANTIC_COLOR_METER_RATIONALITY_LOW)

style meteran_bar_takut is bar:
    ysize 12
    left_bar Solid(TOKEN_SEMANTIC_COLOR_METER_FEAR_HIGH)
    right_bar Solid(TOKEN_COMPONENT_METER_TRACK_BG)


## Meteran tampil sebagai overlay saat dialog di dalam permainan.
init python:
    config.overlay_screens.append("layar_meteran")
    config.overlay_screens.append("fx_reaktif")
