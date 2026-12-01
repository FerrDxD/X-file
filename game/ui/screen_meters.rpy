## Tampilan meteran (FR-16, M4.1). Dua bar tanpa label nama dan tanpa ikon,
## dibedakan hanya lewat warna token; posisi tetap (rasionalitas kiri, ketakutan
## kanan) agar tetap terbaca tanpa warna (ARCHITECT 8.4). Layar ini hanya
## menampilkan nilai milik M2 dan tidak menghitung apa pun (R2).
##
## Bar memakai MeterBar, bukan FieldValue: FieldValue membuat penyesuaian yang
## bisa diseret pemain, dan penyeretan itu menulis meteran.nilai langsung
## tanpa lewat Meter.ubah()/cek_ambang() (hasil tinjauan M4, MAYOR 1).
## MeterBar hanya membaca nilai dan membuat penyesuaian yang tidak bisa
## diatur; layar overlay dievaluasi ulang tiap interaksi, jadi bar tetap
## bergerak saat nilai berubah.
##
## Lebar bar (420px) dan posisi atas (24px) belum punya padanan token — ditandai
## di sini, seperti nilai tanpa token lain (pola M1.2/M1.3).

init python:

    class MeterBar(BarValue):
        ## BarValue hanya-baca untuk objek Meter milik M2 (kontrak 7.10);
        ## adjustable=False mengikuti pola AnimatedValue di 00barvalues.rpy.
        identity_fields = ("meter",)
        equality_fields = ("rentang",)

        def __init__(self, meter, rentang):
            self.meter = meter
            self.rentang = rentang

        def get_adjustment(self):
            self.adjustment = ui.adjustment(
                value=self.meter.nilai,
                range=self.rentang,
                adjustable=False,
            )
            return self.adjustment


screen layar_meteran():

    hbox:
        xalign 0.5
        yalign 0.0
        yoffset 24
        spacing int(TOKEN_PRIMITIVE_SPACING__8[:-2])

        bar:
            value MeterBar(rasionalitas, RASIO_MAKS)
            style "meteran_bar_rasio"
            xsize 420

        bar:
            value MeterBar(ketakutan, TAKUT_MAKS)
            style "meteran_bar_takut"
            xsize 420


## Isi bar dari token meter (tanpa label); jalur kosong dari token track.
style meteran_bar_rasio is bar:
    left_bar Solid(TOKEN_COMPONENT_METER_RATIONALITY_FILL)
    right_bar Solid(TOKEN_COMPONENT_METER_TRACK_BG)

style meteran_bar_takut is bar:
    left_bar Solid(TOKEN_COMPONENT_METER_FEAR_FILL)
    right_bar Solid(TOKEN_COMPONENT_METER_TRACK_BG)


## Meteran tampil sebagai overlay saat dialog di dalam permainan.
init python:
    config.overlay_screens.append("layar_meteran")
    config.overlay_screens.append("fx_reaktif")
