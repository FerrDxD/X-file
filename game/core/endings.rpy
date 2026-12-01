## Registry ending dan catatan persistent (ARCHITECT 6.2, 7.10).
## Bagian alur ending dan layar laporan menyusul di M8.

init -40 python:
    ENDINGS = {}

    def def_ending(id, judul, teks_laporan, syarat=None):
        ENDINGS[id] = dict(judul=judul, teks_laporan=teks_laporan, syarat=syarat)

    if persistent.endings is None:
        persistent.endings = set()

    def catat_ending(id):
        if id not in ENDINGS:
            raise KeyError("Ending tidak terdaftar: " + id)
        persistent.endings.add(id)
        renpy.save_persistent()
