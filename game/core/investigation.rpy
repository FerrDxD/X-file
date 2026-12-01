## Survei lokasi (ARCHITECT 7.3, 7.4; kontrak 7.10). Konten hanya mendaftarkan
## hotspot lewat def_hotspot(). Penyaringan syarat dan loop aksi ada di sini.

init -40 python:
    HOTSPOT = {}

    ## Protokol kawat survei: nilai yang dikembalikan layar survei lewat
    ## Return (call screen → _return). investigation.rpy adalah PEMILIK TUNGGAL
    ## protokol ini: menambah tombol baru = satu konstanta di sini, satu cabang
    ## di loop bawah, dan satu tombol di layar survei. Layar survei merujuk
    ## konstanta yang sama (bukan literal), dan id cadangan hotspot diturunkan
    ## dari daftar ini supaya tidak ada tempat ketiga yang harus diingat
    ## (laporan arsitektur 2026-12-01, kandidat 4).
    SURVEI_BERKAS = "berkas"
    SURVEI_KELUAR = "keluar"
    SURVEI_LILY = "lily"

    HOTSPOT_ID_CADANGAN = (SURVEI_BERKAS, SURVEI_KELUAR, SURVEI_LILY)
    HOTSPOT_MIN = int(TOKEN_COMPONENT_HOTSPOT_MIN_SIZE[:-2])

    def def_hotspot(lokasi, id, area, aksi, syarat=None):
        if id in HOTSPOT_ID_CADANGAN:
            raise ValueError("Id hotspot dipakai tombol survei: " + id)
        if any(h["id"] == id for h in HOTSPOT.get(lokasi, [])):
            raise ValueError("Id hotspot ganda di " + lokasi + ": " + id)
        if area[2] < HOTSPOT_MIN or area[3] < HOTSPOT_MIN:
            raise ValueError("Hotspot " + id + " lebih kecil dari target sentuh minimum")
        HOTSPOT.setdefault(lokasi, []).append(dict(id=id, area=area, aksi=aksi, syarat=syarat))

    def daftar_hotspot(lokasi):
        return [h for h in HOTSPOT.get(lokasi, []) if h["syarat"] is None or h["syarat"]()]

    def aksi_hotspot(lokasi, id):
        for h in HOTSPOT.get(lokasi, []):
            if h["id"] == id:
                return h["aksi"]
        raise KeyError("Hotspot tidak terdaftar: " + lokasi + "/" + id)

    def label_hotspot_hilang(lokasi):
        ## Label aksi hotspot yang tidak ada di game (laporan arsitektur
        ## 2026-12-01, kandidat 5). Hanya hotspot tanpa-syarat: yang bersyarat
        ## belum bisa diklik pemain, jadi divalidasi saat syaratnya terbuka.
        ## def_hotspot tidak bisa memvalidasi sendiri — urutan init tidak
        ## dijamin, banyak label konten baru ada setelah modul ini termuat.
        return [h["aksi"] for h in HOTSPOT.get(lokasi, [])
                if h["syarat"] is None and not renpy.has_label(h["aksi"])]

    def periksa_label_hotspot(lokasi):
        ## Validasi dini: label aksi yang salah-ketik harus gagal keras saat
        ## survei dimulai, bukan setelah pemain membayar aksi + ketakutan.
        ## Di dev ValueError menghentikan sesi (bug konten ketahuan di titik
        ## masuk); di rilis loop aksi tetap punya cabang notifikasi sendiri.
        hilang = label_hotspot_hilang(lokasi)
        if hilang and config.developer:
            raise ValueError(
                "Label aksi hotspot tidak ada di " + lokasi + ": " + ", ".join(hilang))


## Pemanggil mengisi lokasi_survei lebih dulu, lalu `call investigasi_lokasi`.
## Label aksi hotspot divalidasi saat masuk (kandidat 5): bug konten gagal
## keras di dev, pemain tidak membayar aksi untuk label yang tidak ada.
## Ketakutan naik lewat on_aksi_investigasi(); skrip ini tidak menghitungnya sendiri.
label investigasi_lokasi:
    $ periksa_label_hotspot(lokasi_survei)
    $ aksi_di_lokasi = 0

label .loop:
    call screen survei(lokasi_survei)

    if _return == SURVEI_KELUAR:
        return

    if _return == SURVEI_BERKAS:
        call screen berkas
        jump .loop

    if _return == SURVEI_LILY:
        $ tanya_lily(lokasi_survei)
        jump .loop

    ## Aksi dan ketakutan baru dihitung setelah label aksi dipastikan ada:
    ## label hilang adalah bug konten, bukan kesalahan pemain (kandidat 5).
    if renpy.has_label(aksi_hotspot(lokasi_survei, _return)):
        $ aksi_di_lokasi += 1
        $ on_aksi_investigasi()
        call expression aksi_hotspot(lokasi_survei, _return)
    else:
        $ renpy.notify("Aksi hotspot belum tersedia: " + _return)
    jump .loop
