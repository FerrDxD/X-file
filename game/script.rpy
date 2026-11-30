## Titik masuk Berkas Mistis.
##
## Struktur dan aturan: docs/ARCHITECT.md bagian 4 (struktur proyek), bagian 7.9
## (pola peringatan konten), dan docs/MILESTONES.md M0.4.
##
## M0.4: alur masih stub (aturan R6 — antarmuka sama, isi dipakai ulang nanti).
## Menu utama bawaan Ren'Py yang tampil lebih dulu; M1.2 menggantinya dengan menu
## bertema berkas kasus.

label start:
    call splashscreen

    # Kasus 1 masuk di sini pada M9 (cases/case01/b0_penugasan.rpy).
    return

label splashscreen:
    # Stub sementara (R6). M1.3 mengganti isinya dengan screen peringatan_konten
    # (docs/ARCHITECT.md bagian 7.9). Interaksi pertama inilah yang memungkinkan
    # audio berbunyi di build web (docs/ARCHITECT.md bagian 3); jangan dihapus.
    return