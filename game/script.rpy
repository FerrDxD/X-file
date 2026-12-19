## Titik masuk Berkas Mistis.
##
## Struktur dan aturan: docs/ARCHITECT.md bagian 4 (struktur proyek), bagian 7.9
## (pola peringatan konten), dan docs/MILESTONES.md M0.4.
##
## Alur otomatis kasus (spec kasus 2 §15): `label start` memilih kasus pertama
## yang belum selesai lewat kasus_berikutnya(). Kasus selesai bila minimal satu
## ending penyelesaian (bukan menyerah) tercatat di persistent.endings. Bila
## semua kasus sudah selesai, pemain memilih kasus lewat screen pilih_kasus.

label start:
    # Peringatan konten sudah tampil sebelum menu utama lewat engine (`_start`
    # memanggil label `splashscreen`). Jangan dipanggil lagi di sini.

    # Terapkan ukuran teks yang tersimpan di save (PRD bagian 9);
    # mekanismenya ada di screens.rpy, bagian "Ukuran teks pemain".
    $ terapkan_ukuran_teks()

    $ next_case = kasus_berikutnya()
    if next_case:
        jump expression label_start_kasus(next_case)

    # Semua kasus selesai: pemain memilih kasus untuk dimainkan ulang.
    call screen pilih_kasus
    $ chosen = _return
    if chosen:
        jump expression label_start_kasus(chosen)
    return

## Kasus 1: penugasan dari koordinator dan briefing Suhendra (prolog), lalu
## papan navigasi utama (M9.2-M9.4; papan diminta pemilik 2026-12-02).
label start_c01:
    call c01_b0_penugasan
    call c01_b1_briefing
    call papan_navigasi("c01")
    return

## Kasus 2: penugasan koordinator, briefing Basuki di balai desa, lalu papan.
label start_c02:
    call c02_b0_penugasan
    call c02_b1_briefing
    call papan_navigasi("c02")
    return

## Dipanggil Ren'Py setiap kali save dimuat: ukuran teks ikut save, jadi
## perlu diterapkan ulang setelah pemuatan (PRD bagian 9).
label after_load:
    $ terapkan_ukuran_teks()
    return

label splashscreen:
    # Peringatan konten wajib (FR-01, M1.3). Interaksi pertama pemain di layar
    # ini-lah yang memungkinkan audio berbunyi di build web (ARCHITECT bagian 3);
    # jangan dihapus atau dilemahkan (AGENTS.md bagian 7.2).
    # Transisi keluar menuju menu utama diatur oleh config.end_splash_transition
    # di options.rpy agar tidak bentrok dengan transition ganda.
    scene expression Solid(TOKEN_COMPONENT_CONTENT_WARNING_BG)
    call screen peringatan_konten
    return
