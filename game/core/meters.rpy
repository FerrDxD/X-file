## Logika meteran (ARCHITECT 7.1, 8.1, 8.3; kontrak di 7.10).
## Ambang hanya dihitung di cek_ambang(). Pemanggil lain membaca status_*.
## Efek atmosferik (fx.rpy, M5) dipicu dari sini, satu-satunya titik pemicu;
## fx sendiri hanya membaca status dan tidak menghitung ambang (R2).

init -50 python:
    class Meter:
        def __init__(self, nilai, minimum, maksimum):
            self.nilai = nilai
            self.minimum = minimum
            self.maksimum = maksimum

        def ubah(self, delta):
            self.nilai = max(self.minimum, min(self.maksimum, self.nilai + delta))

        def persen(self):
            return (self.nilai - self.minimum) / float(self.maksimum - self.minimum)


init python:
    def cek_ambang():
        """Hitung status kedua meteran. Mengembalikan daftar ambang yang baru tercapai."""
        global status_rasio, status_takut

        if rasionalitas.nilai <= rasionalitas.minimum:
            status_rasio = "habis"
        elif rasionalitas.nilai <= RASIO_AMBANG_RENDAH:
            status_rasio = "rendah"
        else:
            status_rasio = "normal"

        if ketakutan.nilai >= ketakutan.maksimum:
            status_takut = "penuh"
        elif ketakutan.nilai >= TAKUT_AMBANG_TINGGI:
            status_takut = "tinggi"
        else:
            status_takut = "normal"

        baru = []
        for status in (status_rasio, status_takut):
            if status != "normal" and status not in ambang_tercapai:
                ambang_tercapai.add(status)
                baru.append(status)

        ## Pemicu efek atmosferik (M5.2): satu-satunya titik yang memanggil
        ## fx. Meters tidak memanggil fungsi fx jika fx belum terdefinisi
        ## (mis. saat uji init sebelum semua modul termuat).
        if baru:
            for status in baru:
                if status in ("tinggi", "penuh", "rendah", "habis"):
                    try:
                        cek_fx_ambang(status)
                    except NameError:
                        pass

        return baru

    def on_aksi_investigasi():
        ketakutan.ubah(TAKUT_PER_AKSI)
        return cek_ambang()

    def terapkan_penalti(n=RASIO_PENALTI_SALAH):
        rasionalitas.ubah(-n)
        # Penalti tidak bisa dibatalkan lewat rollback (A8, ARCHITECT 8.1).
        renpy.block_rollback()
        return cek_ambang()

    def tambah_ketakutan(n):
        ## Penambah ketakutan dari modul lain (mis. firasat M4) yang tetap
        ## memicu cek_ambang(); penghitungan ambang tetap di mesin ini (R2).
        ketakutan.ubah(n)
        return cek_ambang()

    def tambah_rasionalitas(n):
        ## Penambah rasionalitas dari konten (mis. keputusan investigasi
        ## lantai atas M9.4): nilai positif memulihkan, negatif menurunkan.
        ## Tetap memicu cek_ambang(); penghitungan ambang tetap di mesin ini (R2).
        rasionalitas.ubah(n)
        return cek_ambang()
