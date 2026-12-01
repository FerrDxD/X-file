## Gerbang progres (ARCHITECT 7.6; kontrak di 7.10).

init python:
    def bukti_cukup(wajib, minimum):
        return len(set(wajib) & bukti_ditemukan) >= minimum
