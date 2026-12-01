## Tampilan meteran (FR-16, M4.1). Dua bar tanpa label nama dan tanpa ikon,
## dibedakan hanya lewat warna token; posisi tetap (rasionalitas kiri, ketakutan
## kanan) agar tetap terbaca tanpa warna (ARCHITECT 8.4). Layar ini hanya
## menampilkan nilai milik M2 dan tidak menghitung apa pun (R2).
##
## Lebar bar (420px) dan posisi atas (24px) belum punya padanan token — ditandai
## di sini, seperti nilai tanpa token lain (pola M1.2/M1.3).

screen layar_meteran():

    hbox:
        xalign 0.5
        yalign 0.0
        yoffset 24
        spacing int(TOKEN_PRIMITIVE_SPACING__8[:-2])

        bar:
            value FieldValue(rasionalitas, "nilai", range=RASIO_MAKS)
            style "meteran_bar_rasio"
            xsize 420

        bar:
            value FieldValue(ketakutan, "nilai", range=TAKUT_MAKS)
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
