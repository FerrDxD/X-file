## Gerbang progres (ARCHITECT 7.6; kontrak di 7.10).

init python:
    def bukti_cukup(wajib, minimum):
        return len(set(wajib) & bukti_ditemukan) >= minimum

    def semua_bukti_lokasi(lokasi):
        ## True bila seluruh bukti yang terdaftar di `lokasi` sudah dikumpulkan.
        ## Dipakai sebagai syarat pembuka lokasi berikutnya (pembukaan progresif):
        ## lokasi baru muncul di papan hanya setelah lokasi sebelumnya tuntas.
        ## Lokasi tanpa bukti dianggap belum lengkap (False) supaya lokasi
        ## berikutnya tidak terbuka tanpa progres apa pun.
        ids = [id for id, b in BUKTI.items() if b["lokasi"] == lokasi]
        return bool(ids) and all(id in bukti_ditemukan for id in ids)
