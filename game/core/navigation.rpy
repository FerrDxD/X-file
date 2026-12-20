## Papan navigasi utama (diminta pemilik 2026-12-02; ARCHITECT 7.10).
## Papan membungkus mekanik yang sudah ada: lokasi tetap dibuka dengan
## `call investigasi_lokasi`, Berkas dan Analisis tetap layar masing-masing.
## Tidak ada cerita di sini. Registry LOKASI diisi data kasus saat init.
##
## Protokol kawat papan: id lokasi, atau PAPAN_BERKAS/PAPAN_ANALISIS/
## PAPAN_PESAN/PAPAN_KELUAR. Sejak 2026-12-08 PAPAN_PESAN tidak lagi membuka
## riwayat pesan: ponsel membuka konfirmasi menyerah lalu label kasus. Nilai
## kawat "pesan" dipertahankan karena sudah dirilis (AGENTS bagian 6).
## Satu pemilik: modul ini. Layar papan merujuk konstanta ini.

init -40 python:
    LOKASI = {}

    ## Label jalur "menyerah"/menghentikan kasus per kasus. Konten kasus
    ## mendaftarkannya saat init (pola def_lokasi) supaya core tidak perlu tahu
    ## nama label kasus. Hanya diisi saat init; tidak diubah saat runtime.
    MENYERAH = {}

    ## Label debrief per kasus: dipanggil saat Analisis di papan menyimpulkan
    ## "benar" dan semua area kasus yang terbuka sudah tuntas. Konten yang
    ## memutuskan isi debrief (mis. susun kronologi lalu penyelesaian).
    DEBRIEF = {}

    PAPAN_BERKAS = "berkas"
    PAPAN_ANALISIS = "analisis"
    PAPAN_PESAN = "pesan"
    PAPAN_KELUAR = "keluar"
    PAPAN_ID_CADANGAN = (
        PAPAN_BERKAS, PAPAN_ANALISIS, PAPAN_PESAN, PAPAN_KELUAR)

    def def_lokasi(id, nama, label, posisi, syarat=None, kasus=None,
                   selesai=None):
        ## `kasus` menentukan papan mana yang menampilkan lokasi ini; tanpa
        ## argumen itu, awalan id dipakai ("c02_kandang" -> "c02") supaya
        ## data kasus lama tetap jalan. `selesai` adalah predikat "area ini
        ## sudah tuntas"; bila kosong, seluruh bukti di lokasi ini yang
        ## menentukan (semua_bukti_lokasi). Lokasi tanpa bukti yang tidak
        ## punya predikat selesai dianggap belum tuntas.
        if id in PAPAN_ID_CADANGAN:
            raise ValueError("Id lokasi dipakai tombol papan: " + id)
        if id in LOKASI:
            raise ValueError("Id lokasi ganda: " + id)
        if kasus is None:
            kasus = id.split("_", 1)[0]
        LOKASI[id] = dict(
            id=id, nama=nama, label=label, posisi=posisi, syarat=syarat,
            kasus=kasus, selesai=selesai)

    def def_menyerah(kasus, label):
        ## Jalur menghentikan kasus lewat ponsel. Satu label pembungkus per
        ## kasus; label itu milik konten (boleh mengakhiri sesi sendiri).
        if kasus in MENYERAH:
            raise ValueError("Jalur menyerah ganda: " + kasus)
        MENYERAH[kasus] = label

    def def_debrief(kasus, label):
        ## Label debrief setelah simpulan benar di papan. Satu per kasus.
        if kasus in DEBRIEF:
            raise ValueError("Debrief ganda: " + kasus)
        DEBRIEF[kasus] = label

    def lokasi_kasus(kasus):
        ## Semua lokasi milik satu kasus, urut pendaftaran (urutan area).
        return [l for l in LOKASI.values() if l["kasus"] == kasus]

    def daftar_lokasi(kasus=None):
        ## Tanpa `kasus`: seluruh lokasi (kompatibilitas pemanggil lama).
        sumber = (lokasi_kasus(kasus) if kasus is not None
                  else list(LOKASI.values()))
        return [l for l in sumber
                if l["syarat"] is None or l["syarat"]()]

    def lokasi_selesai(id):
        lok = LOKASI.get(id)
        if lok is None:
            return False
        if lok["selesai"] is not None:
            return bool(lok["selesai"]())
        return semua_bukti_lokasi(id)

    def lokasi_aktif(kasus):
        ## Satu area yang harus diselesaikan lebih dulu: lokasi terbuka
        ## pertama yang belum tuntas. Urutan papan = urutan pendaftaran.
        for l in daftar_lokasi(kasus):
            if not lokasi_selesai(l["id"]):
                return l
        return None

    def label_lokasi_hilang(kasus=None):
        ## Hanya lokasi tanpa syarat: lokasi bersyarat belum bisa diklik
        ## pemain, jadi divalidasi saat syaratnya terbuka (pola 7.3).
        sumber = (lokasi_kasus(kasus) if kasus is not None
                  else list(LOKASI.values()))
        return [l["label"] for l in sumber
                if l["syarat"] is None and not renpy.has_label(l["label"])]

    def periksa_label_lokasi(kasus=None):
        ## Bug konten harus gagal keras di titik masuk papan, bukan setelah
        ## pemain memilih lokasi dan membayar aksi.
        hilang = label_lokasi_hilang(kasus)
        if hilang and config.developer:
            raise ValueError(
                "Label lokasi tidak ada: " + ", ".join(hilang))

    def periksa_menyerah(kasus):
        ## Ponsel selalu tampil di papan; kasus yang belum mendaftarkan jalur
        ## menyerah akan memberi tombol mati. Gagalkan di dev, bukan diam-diam.
        if not config.developer:
            return
        label = MENYERAH.get(kasus)
        if label is None:
            raise ValueError("Kasus belum punya jalur menyerah: " + kasus)
        if not renpy.has_label(label):
            raise ValueError("Label menyerah tidak ada: " + label)

    def periksa_debrief(kasus):
        if not config.developer:
            return
        label = DEBRIEF.get(kasus)
        if label is not None and not renpy.has_label(label):
            raise ValueError("Label debrief tidak ada: " + label)


## Pemanggil: `call papan_navigasi("c01")` setelah prolog. `kasus` dipakai
## untuk membuka layar analisis; data lokasi tetap berasal dari registry.
label papan_navigasi(kasus="c01"):
    $ periksa_label_lokasi(kasus)
    $ periksa_menyerah(kasus)
    $ periksa_debrief(kasus)

label .loop:
    call screen papan(kasus)

    if _return == PAPAN_KELUAR:
        return

    if _return == PAPAN_BERKAS:
        call screen berkas
        jump .loop

    if _return == PAPAN_PESAN:
        ## Permintaan pemilik 2026-12-08: ponsel = lapor bahwa IHM tidak bisa
        ## menangani kasus. Konfirmasi dulu supaya salah tekan di layar sentuh
        ## tidak langsung mengakhiri permainan.
        call screen konfirmasi_menyerah
        if _return and kasus in MENYERAH:
            call expression MENYERAH[kasus]
        jump .loop

    if _return == PAPAN_ANALISIS:
        if kasus in ANALISIS:
            call screen analisis(kasus)
            if _return == "salah":
                ## Umpan balik langsung atas penalti analisis (M7.2): pemain
                ## tahu simpulannya keliru dan rasionalitas Zayn turun.
                $ renpy.notify("Simpulan keliru. Rasionalitas Zayn turun.")
            elif _return == SURVEI_BERKAS:
                call screen berkas
            elif (_return == "benar" and kasus in DEBRIEF
                  and lokasi_aktif(kasus) is None):
                ## Analisis benar setelah semua area tuntas langsung masuk
                ## debrief kasus (mis. balai: susun kronologi lalu penyelesaian).
                call expression DEBRIEF[kasus]
        jump .loop

    ## Papan hanya boleh mengembalikan lokasi milik kasus ini; lokasi kasus
    ## lain tidak pernah ditampilkan dan tidak boleh tereksekusi.
    if _return not in [l["id"] for l in lokasi_kasus(kasus)]:
        jump .loop

    ## Pergantian area dihitung satu aksi investigasi (PRD §6).
    $ on_aksi_investigasi()
    call expression LOKASI[_return]["label"]
    ## Jaring pengaman: apa pun jalur keluar area (termasuk kembali ke lobi),
    ## dengung ambient tidak boleh terbawa ke papan navigasi.
    $ hentikan_dengung()
    jump .loop
