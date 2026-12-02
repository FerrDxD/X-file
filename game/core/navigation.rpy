## Papan navigasi utama (diminta pemilik 2026-12-02; ARCHITECT 7.10).
## Papan membungkus mekanik yang sudah ada: lokasi tetap dibuka dengan
## `call investigasi_lokasi`, Berkas dan Analisis tetap layar masing-masing.
## Tidak ada cerita di sini. Registry LOKASI diisi data kasus saat init.
##
## Protokol kawat papan: id lokasi, atau PAPAN_BERKAS/PAPAN_ANALISIS/
## PAPAN_PESAN/PAPAN_KELUAR. Satu pemilik: modul ini. Layar papan merujuk
## konstanta ini.

init -40 python:
    LOKASI = {}

    PAPAN_BERKAS = "berkas"
    PAPAN_ANALISIS = "analisis"
    PAPAN_PESAN = "pesan"
    PAPAN_KELUAR = "keluar"
    PAPAN_ID_CADANGAN = (
        PAPAN_BERKAS, PAPAN_ANALISIS, PAPAN_PESAN, PAPAN_KELUAR)

    def def_lokasi(id, nama, label, posisi, syarat=None):
        if id in PAPAN_ID_CADANGAN:
            raise ValueError("Id lokasi dipakai tombol papan: " + id)
        if id in LOKASI:
            raise ValueError("Id lokasi ganda: " + id)
        LOKASI[id] = dict(
            id=id, nama=nama, label=label, posisi=posisi, syarat=syarat)

    def daftar_lokasi():
        return [l for l in LOKASI.values()
                if l["syarat"] is None or l["syarat"]()]

    def daftar_lokasi_terkunci():
        ## Lokasi yang sudah terdaftar tetapi syaratnya belum terbuka. Dipakai
        ## papan hanya untuk menampilkan polaroid gelap bertanda terkunci;
        ## id-nya tidak pernah dikembalikan, jadi tidak bisa diklik.
        return [l for l in LOKASI.values()
                if l["syarat"] is not None and not l["syarat"]()]

    def label_lokasi_hilang():
        ## Hanya lokasi tanpa syarat: lokasi bersyarat belum bisa diklik
        ## pemain, jadi divalidasi saat syaratnya terbuka (pola 7.3).
        return [l["label"] for l in LOKASI.values()
                if l["syarat"] is None and not renpy.has_label(l["label"])]

    def periksa_label_lokasi():
        ## Bug konten harus gagal keras di titik masuk papan, bukan setelah
        ## pemain memilih lokasi dan membayar aksi.
        hilang = label_lokasi_hilang()
        if hilang and config.developer:
            raise ValueError(
                "Label lokasi tidak ada: " + ", ".join(hilang))


## Pemanggil: `call papan_navigasi("c01")` setelah prolog. `kasus` dipakai
## untuk membuka layar analisis; data lokasi tetap berasal dari registry.
label papan_navigasi(kasus="c01"):
    $ periksa_label_lokasi()

label .loop:
    call screen papan(kasus)

    if _return == PAPAN_KELUAR:
        return

    if _return == PAPAN_BERKAS:
        call screen berkas
        jump .loop

    if _return == PAPAN_PESAN:
        call screen pesan
        jump .loop

    if _return == PAPAN_ANALISIS:
        if kasus in ANALISIS:
            call screen analisis(kasus)
            if _return == SURVEI_BERKAS:
                call screen berkas
        jump .loop

    if _return not in LOKASI:
        jump .loop

    ## Pergantian area dihitung satu aksi investigasi (PRD §6).
    $ on_aksi_investigasi()
    call expression LOKASI[_return]["label"]
    jump .loop
