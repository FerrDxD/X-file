## Kerangka uji bersama (internal — bukan kontrak 7.10; lihat ARCHITECT 7.10
## dan 11.2). Tujuan: satu pemilik untuk snapshot/pemulihan state permainan dan
## pelaporan, supaya tiap uji_mN tidak menyalin ulang scaffolding yang rapuh
## (laporan arsitektur 2026-12-01, kandidat 3 — Strong).
##
## Pola pemakaian di uji_mN:
##     def jalankan_uji_mN():
##         u = Uji("MN")
##         u.simpan()
##         try:
##             u.cek("nama pemeriksaan", kondisi)
##         finally:
##             u.pulihkan()
##         return u.laporan()
##
## Registry definisi (HOTSPOT, BUKTI, FIRASAT, ANALISIS) tidak ikut snapshot
## standar karena ukurannya bervariasi per uji; pakai salin_registry() dan
## pulihkan_registry().
##
## Kontrak laporan: lulus = laporan() berawalan "Semua". Satu-satunya penghasil
## string itu adalah laporan(), jadi runner boleh mengandalkannya.

init python:
    import copy as _copy_uji

    class Uji:
        def __init__(self, nama):
            self.nama = nama
            self.gagal = []
            self._simpan = {}

        def cek(self, nama, kondisi):
            if not kondisi:
                self.gagal.append(nama)

        def simpan(self):
            ## Snapshot state permainan yang dipakai semua uji. Objek Meter
            ## ikut sebagai referensi (uji_m2 me-rebind objek baru).
            self._simpan = dict(
                rasionalitas=rasionalitas,
                ketakutan=ketakutan,
                rasionalitas_nilai=rasionalitas.nilai,
                ketakutan_nilai=ketakutan.nilai,
                status_rasio=status_rasio,
                status_takut=status_takut,
                ambang=_copy_uji.deepcopy(ambang_tercapai),
                bukti=_copy_uji.deepcopy(bukti_ditemukan),
                firasat=_copy_uji.deepcopy(firasat_dipakai),
                riwayat=_copy_uji.deepcopy(riwayat_pesan),
                pilihan=_copy_uji.deepcopy(analisis_pilihan),
                aktif=analisis_aktif,
                slot=analisis_slot_aktif,
                hasil_analisis=_copy_uji.deepcopy(hasil_analisis),
                laporan=_copy_uji.deepcopy(laporan_terakhir),
                ## persistent.endings tidak ikut rollback/save; uji M8
                ## mencatat ending, jadi snapshot harus dipulihkan eksplisit.
                endings_persistent=_copy_uji.deepcopy(set(persistent.endings or ())),
            )

        def pulihkan(self):
            global rasionalitas, ketakutan, ambang_tercapai, bukti_ditemukan
            global firasat_dipakai, riwayat_pesan, analisis_pilihan
            global analisis_aktif, analisis_slot_aktif, status_rasio, status_takut
            global hasil_analisis, laporan_terakhir

            if not self._simpan:
                ## Dipanggil tanpa simpan() (mis. try gagal sebelum snapshot);
                ## pulihkan tanpa data hanya akan menyesatkan.
                return

            rasionalitas = self._simpan["rasionalitas"]
            ketakutan = self._simpan["ketakutan"]
            ## Objek meteran ikut snapshot sebagai referensi (uji_m2 me-rebind
            ## objek baru), tapi nilai atributnya dipulihkan terpisah: uji lain
            ## (m4/m5) hanya set .nilai tanpa mengganti objek.
            rasionalitas.nilai = self._simpan["rasionalitas_nilai"]
            ketakutan.nilai = self._simpan["ketakutan_nilai"]
            ambang_tercapai = _copy_uji.deepcopy(self._simpan["ambang"])
            bukti_ditemukan = _copy_uji.deepcopy(self._simpan["bukti"])
            firasat_dipakai = _copy_uji.deepcopy(self._simpan["firasat"])
            riwayat_pesan = _copy_uji.deepcopy(self._simpan["riwayat"])
            analisis_pilihan = _copy_uji.deepcopy(self._simpan["pilihan"])
            analisis_aktif = self._simpan["aktif"]
            analisis_slot_aktif = self._simpan["slot"]
            status_rasio = self._simpan["status_rasio"]
            status_takut = self._simpan["status_takut"]
            hasil_analisis = _copy_uji.deepcopy(self._simpan["hasil_analisis"])
            laporan_terakhir = _copy_uji.deepcopy(self._simpan["laporan"])
            persistent.endings = _copy_uji.deepcopy(
                self._simpan["endings_persistent"]
            )

        def laporan(self):
            if self.gagal:
                return "Uji {} gagal: ".format(self.nama) + ", ".join(self.gagal)
            return "Semua uji {} lulus.".format(self.nama)

    def salin_registry(reg):
        ## Salinan dalam registry definisi (isi bisa list of dict/tuple).
        return _copy_uji.deepcopy(reg)

    def pulihkan_registry(reg, salinan):
        reg.clear()
        reg.update(_copy_uji.deepcopy(salinan))

    UJI_MILESTONE = (
        "jalankan_uji_m2",
        "jalankan_uji_m3",
        "jalankan_uji_m4",
        "jalankan_uji_m5",
        "jalankan_uji_m6",
        "jalankan_uji_m7",
        "jalankan_uji_m8",
        "jalankan_uji_kronologi",
        "jalankan_uji_analisis",
        "jalankan_uji_basement",
        "jalankan_uji_penyelesaian",
        "jalankan_uji_penutup",
    )

    def jalankan_semua_uji():
        ## Runner agregat (uji_semua). Aturan: uji terdaftar tapi TIDAK ADA =
        ## gagal (kalau tidak, berkas yang terhapus/salah nama akan tetap
        ## dilaporkan "Total gagal: 0" — temuan tinjauan mayor). Uji yang ada
        ## di store tapi belum didaftarkan juga gagal, supaya M8/M9 tidak lupa
        ## mendaftar di UJI_MILESTONE. Exception satu uji tidak menghentikan
        ## uji lain.
        ringkasan = []
        gagal = 0
        for nama in UJI_MILESTONE:
            fungsi = globals().get(nama)
            if fungsi is None:
                ringkasan.append(nama + ": tidak ada")
                gagal += 1
                continue
            try:
                hasil = fungsi()
            except Exception as e:
                ringkasan.append(nama + ": ERROR " + repr(e))
                gagal += 1
                continue
            ringkasan.append(hasil)
            if not hasil.startswith("Semua"):
                gagal += 1

        ## Deteksi fungsi uji di store yang belum terdaftar (hijau palsu).
        terdaftar = set(UJI_MILESTONE)
        semua_fungsi = set(
            nama for nama in globals() if nama.startswith("jalankan_uji_")
        )
        for nama in sorted(semua_fungsi - terdaftar):
            ringkasan.append(nama + ": tidak terdaftar di UJI_MILESTONE")
            gagal += 1

        return "\n".join(ringkasan) + "\nTotal gagal: " + str(gagal)

label uji_semua:
    if config.developer:
        $ hasil = jalankan_semua_uji()
        "[hasil!q]"
    return