## Analisis bukti (FR-10, M7.1-M7.3; ARCHITECT 7.7, kontrak 7.10).
## ANALISIS diisi saat init oleh data kasus, tidak diubah saat runtime (AGENTS
## bagian 6). Logika evaluasi murni di deduction.rpy; layar analisis hanya
## tampilan (R3, pola M4/M6). Salah → terapkan_penalti() dari mesin meteran
## (A8: penalti memblokir rollback), bukan mengubah meteran langsung (R2).
##
## Struktur ANALISIS[kasus]:
##   dict(
##     slots = [("entitas", [bukti wajib...]), ("jangkar", [bukti wajib...]), ...],
##     benar = {slot: bukti},          ## kombinasi yang dianggap benar
##     sebagian = [{slot: bukti}, ...] ## kombinasi sebagian benar (netral)
##   )
##
## Slot mengikuti 7.7: jenis entitas dan lokasi jangkar. Data per kasus diisi
## konten (M9); modul ini hanya mekanik.

init -40 python:
    ANALISIS = {}

    def def_analisis(kasus, slots, benar, sebagian):
        ANALISIS[kasus] = dict(slots=slots, benar=benar, sebagian=sebagian)


default analisis_pilihan = {}
default analisis_aktif = ""
default analisis_slot_aktif = None

init python:
    def mulai_analisis(kasus):
        ## Siapkan state pemilihan untuk satu kasus. IDEMPOTEN: layar analisis
        ## mengevaluasi ulang isinya setiap restart_interaction (statement $
        ## di dieksekusi ulang — slast.py:1872), dan Action tombol memanggil
        ## restart_interaction. Tanpa guard ini, pilihan pemain terhapus tiap
        ## klik. Memanggil ulang untuk kasus yang sama = tidak melakukan apa pun.
        global analisis_aktif, analisis_slot_aktif
        if kasus not in ANALISIS:
            raise KeyError("Analisis tidak terdaftar: " + kasus)
        if analisis_aktif == kasus:
            return
        analisis_aktif = kasus
        analisis_pilihan.clear()
        for nama, _wajib in ANALISIS[kasus]["slots"]:
            analisis_pilihan[nama] = None
        analisis_slot_aktif = None

    def reset_analisis(kasus):
        ## Kosongkan pilihan untuk mulai dari nol (dipakai konten kasus yang
        ## ingin mengulang kesimpulan tanpa keluar dari layar).
        global analisis_aktif, analisis_slot_aktif
        if kasus not in ANALISIS:
            raise KeyError("Analisis tidak terdaftar: " + kasus)
        analisis_aktif = kasus
        analisis_pilihan.clear()
        for nama, _wajib in ANALISIS[kasus]["slots"]:
            analisis_pilihan[nama] = None
        analisis_slot_aktif = None

    def bukti_slot(nama_slot):
        ## Bukti yang dipilih pemain untuk slot ini (tanpa cek kepemilikan;
        ## layar hanya menawarkan bukti milik pemain).
        return analisis_pilihan.get(nama_slot)

    def kasus_analisis_aktif():
        ## Entri ANALISIS untuk kasus aktif, atau None bila tidak ada
        ## (mis. sesi analisis sudah disimpulkan/direset).
        return ANALISIS.get(analisis_aktif)

    def pilihan_lengkap():
        ## True bila semua slot kasus aktif terisi.
        kasus = kasus_analisis_aktif()
        if kasus is None or not analisis_pilihan:
            return False
        return all(
            analisis_pilihan.get(nama) is not None
            for nama, _wajib in kasus["slots"]
        )

    def evaluasi_analisis():
        ## Evaluasi pilihan pemain terhadap ANALISIS[analisis_aktif].
        ## Mengembalikan ("benar", "sebagian", atau "salah").
        ## Murni logika: tidak mengubah meteran, tidak menampilkan apa pun.
        if kasus_analisis_aktif() is None:
            raise ValueError("Belum ada sesi analisis aktif.")
        if not pilihan_lengkap():
            raise ValueError("Pilihan analisis belum lengkap.")

        pilihan = dict(analisis_pilihan)

        if pilihan == ANALISIS[analisis_aktif]["benar"]:
            return "benar"
        for kombinasi in ANALISIS[analisis_aktif]["sebagian"]:
            if pilihan == kombinasi:
                return "sebagian"
        return "salah"

    def proses_analisis():
        ## Evaluasi lalu terapkan efeknya. Sesi analisis ditutup SETELAH
        ## setiap simpulan: memasuki layar analisis lagi harus memulai dari
        ## nol, bukan memutar ulang keputusan lama (mencegah penalti berulang
        ## tanpa pemikiran baru — tinjauan M7 minor 3). Salah → penalti lewat
        ## API mesin meteran (A8: block rollback); benar/sebagian → penyelesaian
        ## terbuka (flag dibaca konten; endings ditangani M2/M9).
        global analisis_aktif
        hasil = evaluasi_analisis()
        if hasil == "salah":
            terapkan_penalti()
        analisis_aktif = ""
        return hasil

    def opsi_analisis(opsi):
        ## M7.3: hanya membaca status_rasio (R2). Saat rasionalitas rendah
        ## atau habis, opsi analisis menyempit: opsi bertanda "~" di awal id
        ## disembunyikan. Konten kasus memakai ini di syarat tombol opsi.
        return status_rasio == "normal" or not opsi.startswith("~")

    def pilih_slot(nama_slot):
        ## Set slot aktif: bukti berikutnya yang dipilih pemain masuk slot ini.
        global analisis_slot_aktif
        analisis_slot_aktif = nama_slot

    class PilihSlot(Action):
        ## Set analisis_slot_aktif (pola Action SDK).
        identity_fields = ("slot",)

        def __init__(self, slot):
            self.slot = slot

        def __call__(self):
            pilih_slot(self.slot)
            renpy.restart_interaction()

    class SetSlotBukti(Action):
        ## Set analisis_pilihan[slot aktif] = bukti (pola Action SDK; SetDict
        ## tidak ada di SDK 8.5.3, diverifikasi). Setelah mengisi, slot aktif
        ## dilepas supaya pemilihannya sadar.
        identity_fields = ("slot",)
        equality_fields = ("bukti",)

        def __init__(self, slot, bukti):
            self.slot = slot
            self.bukti = bukti

        def __call__(self):
            analisis_pilihan[self.slot] = self.bukti
            pilih_slot(None)
            renpy.restart_interaction()
