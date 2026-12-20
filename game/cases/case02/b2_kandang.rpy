## Kasus 2 — Babak 1: Kandang Ternak (spec kasus 2 §2, §6).
## Mekanik: hotspot loop lewat `call investigasi_lokasi` (core/investigation.rpy).
## Satu bukti: c02_jejak_rapi. Dua hotspot flavor: pintu kandang dan pakan.
##
## Latar sementara dari token (bukan aset final). Sprite NPC kasus 2 belum ada;
## Zayn di slot kanan dan Lily di slot kiri; non-pembicara dipudarkan
## (pola dua orang D-55/D-56).

label c02_b2_kandang:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__900) with fade
    ## Ambient malam kampung di channel "ambient" (core/fx.rpy). Berhenti
    ## otomatis saat kembali ke papan lewat hentikan_dengung().
    $ mulai_dengung("audio/ambient/amb_malam_kampung.ogg")

    if not c02_kandang_diperkenalkan:
        "Kandang ternak berdiri di ujung kampung, beratap seng dan berpagar kayu. Tanah di depannya licin oleh sisa hujan."
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Kita periksa dari luar dulu. Jejak, pintu, lalu pakan."
        show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
        show spr_lily_default as lily at spr_lily_kiri with dissolve
        l "Aku akan tetap di dekatmu."
        show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
        show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
        z "Kalau merasa sesuatu, bilang. Jangan disentuh dulu."
        hide zayn with dissolve
        hide lily with dissolve
        $ c02_kandang_diperkenalkan = True

    $ lokasi_survei = "c02_kandang"
    call investigasi_lokasi
    $ c02_kandang_selesai = True
    return


label c02_kandang_jejak_masuk:
    "Di tanah basah dekat pintu kandang, serangkaian jejak kaki mengarah masuk, lalu berbelok ke arah belakang."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Telapak kaki manusia. Polanya teratur, bukan acak seperti orang yang lari ketakutan."
    z "Jejak ini berhenti di pintu kandang, lalu pergi ke belakang."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Bau darah tua. Tipis. Masih ada di ujung hidungku."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Darah apa?"
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Aku tidak tahu. Tapi aku tidak ingin tahu dari dekat."
    hide zayn with dissolve
    hide lily with dissolve
    $ temukan_bukti("c02_jejak_rapi")
    return


label c02_kandang_pintu:
    "Pintu kandang terbuat dari papan kayu tua. Di sisi luarnya ada goresan dalam, seperti bekas kuku atau paku."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Goresannya sejajar. Bukan cakaran hewan yang meronta."
    z "Ada yang mencoba membuka palang dari luar."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Kalau kuyang, kenapa harus repot membuka palang? Bukankah ia bisa masuk begitu saja?"
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Pertanyaan bagus. Kita belum bisa menjawabnya di sini."
    hide zayn with dissolve
    hide lily with dissolve
    return


label c02_kandang_pakan:
    "Di sudut kandang, sisa pakan tercecer di lantai. Beberapa karung terbalik, tali ikatnya terlepas."
    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Pakan tercecer tidak karuan. Seperti diambil buru-buru."
    z "Tidak ada jejak hewan besar yang masuk jauh ke dalam."
    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Dia terburu-buru. Tapi dia tahu apa yang dia ambil."
    hide zayn with dissolve
    hide lily with dissolve
    return
