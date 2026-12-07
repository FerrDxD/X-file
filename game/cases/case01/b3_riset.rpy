## M9.5 `b3_riset` irisan — Riset; lokasi ketiga: **Ruang Arsip**.
## Mekanik BEDA lagi (M9.5; disetujui pemilik proyek 2026-12-07, catatan R5):
## lobi memakai hotspot, lantai atas memakai branch choice bercaption, ruang
## arsip memakai **susun urutan kronologi** (`menu:` tidak dipakai; `menu`
## branch-choice lantai atas sudah penuh). Evaluasi murni `evaluasi_kronologi`
## (`core/kronologi.rpy`); rendering `ui/screen_kronologi.rpy`.
##
## Sprite (D-55/D-56): hanya `spr_zayn_default` + `spr_lily_default`; keduanya
## tampil, pembicara penuh, non-pembicara `*_pudar`. Pergantian pembicara +
## NPC memakai `with dissolve`; jendela dialog dijaga tetap terbuka.
##
## Rantai petunjuk (PRD §7.5, ditetapkan): **Riset memproduksi 2 bukti** di
## `c01_ruang_arsip` — `c01_arsip_hilang_2008` (simpul jenis entitas; ada orang
## hilang ±2008, identitas tidak ditelusuri, bukan perkara pidana) &
## `c01_denah_ruang_listrik` (simpul lokasi jangkar; ruang listrik diakali di
## luar denah resmi basement; tidak dijawab apa yang ada di dalamnya).
## Petunjuk lain PRD §7.4 (catatan keluhan, calon pembeli, rekaman influencer)
## atmoserik di dalam kotak arsip, **tidak menjadi bukti baru**.
##
## Canon: pelaku tidak diketahui; identitas korban tidak ditelusuri; cara jasad
## di ruang listrik sengaja tidak dijelaskan. IHM supranatural. Zayn metodis,
## Lily peka. Bahasa Indonesia.

init python:
    ## Kartu kejadian + kunci. Sumber: PRD §7.4–§7.5, kotak arsip penjaga,
    ## kronologi lobi. Hanya kronologi waktu; tidak menjawab pelaku/korban/jasad.
    KRONOLOGI_ITEMS = [
        dict(
            id="k_2008",
            judul="2008 — kejadian & gangguan",
            teks="Buku keluhan mencatat lampu berkedip & hawa dingin mulai berbaregan; di basement terjadi kejadian 2008; orang hilang di sekitar hotel; isu 'hotel terkutuk' muncul; hotel kehilangan tamu.",
        ),
        dict(
            id="k_2013",
            judul="2013 — operasi tersisa",
            teks="Buku keluhan era masih beroperasi sampai 2013; hotel tidak menerima tamu; operasional tersisa minim; sebagian lantai tertutup; kru sisa menjaga gedung.",
        ),
        dict(
            id="k_2023",
            judul="2023 — hotel dijual / IHM",
            teks="Hotel gagal dijual; Suhendra mencoba menyewa IHM sebagai upaya terakhir; kasus supranatural dicek sebelum aset dilepas; kasus di mata Zayn-Lily berlangsung 2023.",
        ),
    ]
    KRONOLOGI_KUNCI = ["k_2008", "k_2013", "k_2023"]


label c01_b3_riset:
    if c01_ruang_arsip_diperkenalkan:
        jump .selesai

    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__800) with fade

    "Tangga belakang menuju ruang lama tempat penjaga menyimpan perkakas. Di sana, kotak arsip lusuh berisi buku tamu, salinan koran lama, kaset DVR, pembukuan kecil, denah hotel, dan catatan renovasi."
    "Sebagian halaman pudar; kertas kusut; pita kaset kering. Dari ketukan dengung lampu, seperti ruang ini tidak pernah sungguh-sungguh ditutup."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Kalau kotak arsip milik penjaga tidak pernah dibuang, kronologi pasti ada. Kita urutkan per waktu, jangan per kesan."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Banyak yang sudah pudar. Tapi mungkin justru urutannya yang penting."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Itu sebabnya kita mulai dari waktu, bukan dari yang paling kuat menakutkan."

    jump .kronologi

label .kronologi:
    $ kronologi_urutan = []
    call screen kronologi(KRONOLOGI_ITEMS, "Susun kronologi 2008–2023")
    $ urutan_kronologi = _return

    if urutan_kronologi is None:
        "Kami mengembalikan arsip seadanya. Tidak ada yang diambil."
        return

    if not evaluasi_kronologi(urutan_kronologi, KRONOLOGI_KUNCI):
        $ renpy.notify("Urutan kronologi keliru.")
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Ada yang masih salah urut."
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Kita ulangi. Cari kapan yang pertama terjadi, kapan berhenti, kapan kasus ini sampai pada kita."
        jump .kronologi

    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Kronologi cocok. Pertama bukan lampu mati; pertama adalah yang hilang tanpa jejak."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Jadi ini bukan sekadar hotel terkutuk."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Belum disebut apa pelakunya. Tapi korban, setidaknya, kini mendapat catatan yang meminta penguburan yang layak."

    "Di buku tamu dan salinan koran 2008 ada catatan ada orang hilang di sekitar hotel. Nama tidak tercatat jelas; kasusnya tidak pernah jelas. Pola ini mengarah pada arwah, bukan perkara pidana."
    $ temukan_bukti("c01_arsip_hilang_2008")

    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Dan hotel ini berbohong soal dindingnya."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Denah resmi tidak menyebutkan satu ruang listrik. Catatan renovasi menunjukkan hotel lama diakali di luar denah itu."
    $ temukan_bukti("c01_denah_ruang_listrik")

    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Ruang listrik di basement... memang tidak pernah masuk di peta."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Cukup untuk membuka basement. Bukan untuk mengatakan apa yang di sana."

    $ c01_ruang_arsip_diperkenalkan = True

label .selesai:
    "Kami meninggalkan kotak arsip pada tempatnya. Kronologinya kini beres; sisanya harus dikonfirmasi di basement."
    return
