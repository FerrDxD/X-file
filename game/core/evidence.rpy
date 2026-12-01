## Registry bukti (ARCHITECT 7.2; kontrak di 7.10).
## BUKTI diisi saat init oleh data kasus lalu tidak diubah saat runtime.

init -40 python:
    BUKTI = {}

    def def_bukti(id, judul, deskripsi, lokasi):
        BUKTI[id] = dict(judul=judul, deskripsi=deskripsi, lokasi=lokasi)

    def temukan_bukti(id):
        if id not in BUKTI:
            raise KeyError("Bukti tidak terdaftar: " + id)
        if id not in bukti_ditemukan:
            bukti_ditemukan.add(id)
            renpy.notify("Bukti baru: " + BUKTI[id]["judul"])

    def punya_bukti(id):
        return id in bukti_ditemukan

    def daftar_berkas():
        return [(id, BUKTI[id]) for id in BUKTI if id in bukti_ditemukan]
