## M9.6 `b4_basement` irisan — Basement parkir (area 4).
## Mekanik gabungan (disetujui pemilik proyek 2026-12-07), BERBEDA dari lobi
## (hotspot), lantai atas (branch choice), ruang arsip (kronologi):
##   1. Senter / gelap  -> ruang gelap; senter menyinari satu pintu per saat.
##   2. Cocokkan denah  -> pilih pintu yang TIDAK ada di denah resmi (ruang
##      listrik diakali) — memakai bukti arsip `c01_denah_ruang_listrik`.
##   3. Matikan listrik -> susun urutan memutus panel agar aman dimasuki.
## Evaluasi murni di `core/basement.rpy`; rendering `ui/screen_basement.rpy`.
##
## Rantai petunjuk (PRD §7.5): basement = **konfirmasi jangkar di lokasi** —
## panel rusak, karat, genangan, hawa apek/anyir logam (bukan bau bangkai; jasad
## 15 tahun), hawa berat memuncak di ruang listrik diakali, Zayn mencocokkan
## denah. Satu bukti: `c01_konfirmasi_ruang_listrik`.
##
## Canon (PRD §7.1/§10): pelaku tidak diketahui; identitas korban tidak
## ditelusuri; cara jasad berada di ruang listrik sengaja tidak dijelaskan
## (Zayn mencatat tak dapat dijelaskan teknis). Penemuan jasad ditangani tertahan
## dan penuh hormat. IHM supranatural. Zayn metodis, Lily peka. Bahasa Indonesia.
##
## Sprite (D-55/D-56): hanya `spr_zayn_default` + `spr_lily_default`; pembicara
## penuh, non-pembicara `*_pudar`; pergantian memakai `with dissolve`. Jendela
## dialog dijaga terbuka (tanpa jeda kotak dialog).

init python:
    ## Pintu lorong basement. Tiga tercatat di denah resmi; satu (p_listrik)
    ## HANYA muncul di catatan renovasi — itulah jawaban denah.
    BASEMENT_PINTU = [
        dict(id="p_dapur", nomor=1, nama="Dapur & gudang kering"),
        dict(id="p_mesin", nomor=2, nama="Ruang mesin lift"),
        dict(id="p_listrik", nomor=3, nama="Ruang listrik tambahan"),
        dict(id="p_arsip", nomor=4, nama="Gudang arsip lama"),
    ]
    ## Ruang yang sah menurut denah resmi hotel (ditampilkan sebagai pembanding).
    BASEMENT_DENAH_RESMI = [
        "Dapur & gudang kering",
        "Ruang mesin lift",
        "Gudang arsip lama",
    ]
    BASEMENT_RUANG_BENAR = "p_listrik"

    ## Panel listrik yang harus diputus sebelum masuk. Kunci = urutan aman
    ## memutus arus: induk dulu, lalu cadangan/genset, terakhir sisa dengung.
    BASEMENT_PANEL = [
        dict(id="b_utama", nama="Panel utama",
             petunjuk="Saklar induk; memberi arus ke seluruh lantai."),
        dict(id="b_cadangan", nama="Panel cadangan / genset",
             petunjuk="Genset yang kadang menyala sendiri."),
        dict(id="b_dengung", nama="Panel dengung",
             petunjuk="Sumber dengung aneh yang terdengar di B1."),
    ]
    BASEMENT_PANEL_KUNCI = ["b_utama", "b_cadangan", "b_dengung"]


label c01_b4_basement:
    if c01_basement_selesai:
        jump .selesai

    ## Dengung ambient basement (mixer sfx, ARCHITECT 8.5). Berhenti saat arus
    ## putus, saat pemain menunda, dan saat keluar ke penyelesaian. Papan
    ## navigasi juga menghentikannya sebagai jaring pengaman saat kembali.
    $ mulai_dengung("audio/ambient/dengung_basement.ogg")

    if c01_basement_diperkenalkan:
        jump .denah

    scene bg_c01_basement with fade

    "Tangga ke B1 terasa lebih panjang daripada yang digambar denah. Lampu darurat mati; kami turun dengan senter."
    "Udara di bawah berat, tapi bukan bau. Hanya karat, apek, dan anyir logam — wajar untuk ruang mesin lama yang terbengkalai."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Kita sesuaikan denah resmi dulu. Kalau ada ruang yang tidak tercatat, di situ kita mulai."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Beratnya... bukan di seluruh basement. Ada satu titik yang jauh lebih berat."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Tandai titik itu. Kita cari lewat denah, bukan lewat perasaan."

    ## Momen ketakutan atmosferik — dipanen sekali (flag c01_basement_diperkenalkan),
    ## lewat API meteran (M2); angka dari tuning.rpy.
    $ tambah_ketakutan(TAKUT_BASEMENT_GELAP)
    $ kedip_lampu()
    $ putar_suara("audio/sfx/lampu_kedip.ogg")
    "Senter berkedip sekali. Di ujung lorong, sesuatu seperti berdesir lalu diam."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Jangan minta aku menjelaskan itu. Aku hanya tahu kita dekat."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Cukup. Tetap di belakangku, tetap terang."

    $ c01_basement_diperkenalkan = True

label .denah:
    call screen ruang_bawah_denah(BASEMENT_PINTU, BASEMENT_DENAH_RESMI, "Basement B1 — sinari pintu, cocokkan denah")
    $ pintu_pilihan = _return

    if pintu_pilihan is None:
        $ hentikan_dengung()
        "Kami menunda. Basement terlalu gelap untuk diterangi setengah hati."
        return

    if not evaluasi_denah(pintu_pilihan, BASEMENT_RUANG_BENAR):
        $ nama_salah = [p["nama"] for p in BASEMENT_PINTU if p["id"] == pintu_pilihan][0]
        "Senter berhenti di [nama_salah]. Ruang itu tercatat di denah resmi — sah, bukan yang dicari."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Bukan yang ini. Yang berat itu... lebih ke arah sana."
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Cek lagi. Yang kita mau tidak ada di denah."
        jump .denah

    ## Benar: pintu yang tidak tercatat di denah resmi.
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Pintu ini. Di denah resmi tidak ada ruang di titik ini."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Catatan renovasi menyebut satu ruang listrik diakali di luar denah. Ini dia. Tapi dengungnya masih hidup — kita putus dulu."

label .listrik:
    call screen ruang_bawah_listrik(BASEMENT_PANEL, "Putus arus sebelum masuk")
    $ urutan_listrik = _return

    if urutan_listrik is None:
        $ hentikan_dengung()
        "Kami mundur dari panel. Masuk dengan arus masih hidup terlalu berisiko."
        return

    if not evaluasi_urutan_listrik(urutan_listrik, BASEMENT_PANEL_KUNCI):
        ## Urutan keliru -> gangguan kelistrikan (manifestasi entitas), ketakutan
        ## naik lewat API meteran (angka tuning), lalu retry tanpa soft-lock.
        $ tambah_ketakutan(TAKUT_BASEMENT_LISTRIK_SALAH)
        $ kedip_lampu()
        $ getar_layar()
        $ putar_suara("audio/sfx/getar_listrik.ogg")
        "Urutan putusnya salah. Lampu darurat menyala terlalu terang lalu mati; dengung naik satu oktaf, lalu diam."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Ia tahu kita menyentuh listriknya."
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Pelan-pelan. Induk dulu, baru cadangan. Kita ulangi."
        jump .listrik

    ## Urutan benar: arus putus, ruang listrik aman dimasuki.
    $ hentikan_dengung()
    "Panel utama, lalu cadangan, terakhir sisa dengung — satu per satu arus meredam. Diam yang asing mengikuti."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Arus aman. Sekarang kita masuk dan mencocokkan denah dengan yang nyata."

    scene bg_c01_ruang_listrik with dissolve
    "Pintu ruang listrik tambahan terbuka. Panel-panel rusak berkarat, genangan tipis di lantai, dan hawa berat memuncak tepat di sini — bukan di seluruh basement."
    "Di sudut, di balik dinding yang diakali di luar denah resmi, ada sesuatu yang sudah lama tidak seharusnya berada di sana. Zayn tidak mencoba menjelaskan bagaimana ia sampai di situ; catatan lapangannya hanya menulis bahwa hal itu tidak dapat dijelaskan secara teknis."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Jangkarnya di sini. Yang berat itu... sampai di titik ini."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Jangkar terkonfirmasi di lokasi. Kita cukupi berkasnya, lalu susun simpulannya di atas."

    ## Bukti konfirmasi jangkar (PRD §7.5). Tertahan dan hormat; tanpa nama,
    ## tanpa penjelasan cara jasad berada di sana.
    $ temukan_bukti("c01_konfirmasi_ruang_listrik")

    ## Dampak meteran di cerita (hanya membaca status, R2): rasa lelah dan
    ## takut mereka mewarnai penutup basement. Canon tidak berubah: tidak ada
    ## jawaban baru soal pelaku, korban, atau cara jasad di sini.
    if status_takut in ("tinggi", "penuh"):
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Zayn. Cepat. Aku tidak bisa berlama-lama di sini."
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Sudah selesai. Kita naik."
    if status_rasio in ("rendah", "habis"):
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Catatannya harus rapi. Tanganku gemetar... bukan karena dingin."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Kamu yang tadi bilang tetap terang."
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Iya. Aku sedang berusaha."

    $ c01_basement_selesai = True

label .selesai:
    $ hentikan_dengung()
    ## Setelah area 4 selesai, story otomatis melanjutkan ke penyelesaian kasus
    ## (M9.8 b6): percakapan dengan Suhendra lagi, laporan + kesimpulan Zayn,
    ## pilihan pengaruhi ending. Hanya sekali (flag `c01_kasus_selesai`).
    if c01_basement_selesai and not c01_kasus_selesai:
        call c01_b6_penyelesaian
        return

    "Kami meninggalkan ruang listrik seperti yang ditemukan. Jangkarnya pasti; sisanya adalah menyimpulkan dan memutuskan cara menghadapinya."
    return
