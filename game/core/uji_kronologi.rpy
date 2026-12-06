## Uji `evaluasi_kronologi` (M9.5; mekanik susun kronologi). Murni logika:
## tidak perlu snapshot state. Panggil `call uji_kronologi` di dev
## (config.developer); label ini berakhir return. Hanya di inisialisasi setelah
## core/kronologi termuat (init -40 di modul ini pakai `init python`).

init python:
    def jalankan_uji_kronologi():
        u = Uji("M9Riset")
        u.simpan()
        try:
            kunci = ["k_2008", "k_2013", "k_2023"]

            u.cek("urutan tepat", evaluasi_kronologi(["k_2008", "k_2013", "k_2023"], kunci))
            u.cek("urutan terbalik salah", not evaluasi_kronologi(["k_2023", "k_2013", "k_2008"], kunci))
            u.cek("pertama salah", not evaluasi_kronologi(["k_2013", "k_2008", "k_2023"], kunci))
            u.cek("kurang elemen", not evaluasi_kronologi(["k_2008", "k_2013"], kunci))
            u.cek("lebih elemen", not evaluasi_kronologi(kunci + ["k_2008"], kunci))
            u.cek("kosong", not evaluasi_kronologi([], kunci))
            u.cek("salinan list tepat", evaluasi_kronologi(list(kunci), kunci))
        finally:
            u.pulihkan()
        return u.laporan()


label uji_kronologi:
    if config.developer:
        $ hasil = jalankan_uji_kronologi()
        "[hasil!q]"
    return
