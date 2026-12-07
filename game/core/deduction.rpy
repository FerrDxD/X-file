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
## Simpulan terakhir per kasus (M8.1): dibaca selesaikan_kasus(). Percobaan
## terakhir yang menang, karena "coba lagi" berarti pemain berdiri di atas
## simpulan terbarunya. Nilai: "benar" | "sebagian" | "salah".
default hasil_analisis = {}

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
        ## Evaluasi lalu terapkan efeknya, lalu TUTUP sesi: pilihan dan slot
        ## aktif dikosongkan supaya masuk lagi ke layar analisis memulai dari
        ## nol (ARCHITECT 7.7 "pemain boleh mencoba lagi" = keputusan baru),
        ## bukan menahan simpulan lama yang bisa memicu penalti berulang tanpa
        ## pemikiran baru (tinjauan M7). Salah → penalti lewat API mesin meteran
        ## (A8: block rollback); benar/sebagian → penyelesaian terbuka (flag
        ## dibaca konten; endings ditangani M2/M9).
        ## M8.1: simpulan disimpan ke hasil_analisis sebelum sesi ditutup,
        ## karena selesaikan_kasus() butuh tahu apakah jangkar benar.
        global analisis_aktif, analisis_slot_aktif
        hasil = evaluasi_analisis()
        hasil_analisis[analisis_aktif] = hasil
        if hasil == "salah":
            terapkan_penalti()
        analisis_aktif = ""
        analisis_pilihan.clear()
        analisis_slot_aktif = None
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
        ## Set analisis_pilihan[slot] = bukti. SetDict bawaan SDK (00action_data.rpy)
        ## bisa menyetel pasangan dict+kunci, tapi tidak melepas slot aktif;
        ## itu sebabnya kelas ini ada. Setelah mengisi, slot aktif dilepas
        ## supaya pemilihan pemain sadar bahwa tombol bukti kembali mati.
        identity_fields = ("slot",)
        equality_fields = ("bukti",)

        def __init__(self, slot, bukti):
            self.slot = slot
            self.bukti = bukti

        def __call__(self):
            analisis_pilihan[self.slot] = self.bukti
            pilih_slot(None)
            renpy.restart_interaction()

    class SimpulkanAnalisis(Action):
        ## Tombol Simpulkan diklik -> evaluasi & tutup sesi SAAT KLIK.
        ## JANGAN pakai `Return(proses_analisis())`: di Ren'Py argumen aksi
        ## disiapkan ulang setiap restart_interaction, jadi proses_analisis()
        ## akan jalan saat screen dibangun (pilihan masih kosong / sesi sudah
        ## ditutup) dan melempar ValueError, bukan saat tombol diklik.
        ## `sensitive pilihan_lengkap()` memblokir klik selama slot kosong.
        ## proses_analisis() menyimpan hasil ke hasil_analisis & menutup sesi;
        ## konten menerima `_return` "benar"/"sebagian"/"salah".
        identity_fields = ()

        def __call__(self):
            return proses_analisis()
