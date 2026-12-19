## Registry ending, alur penyelesaian, dan state laporan kasus
## (ARCHITECT 6.2, 7.6, 7.10; M8.1-M8.3).
##
## Kontrak pilihan (dibekukan sebelum M9 menulis b6_penyelesaian):
##     $ selesaikan_kasus({"kasus": "c01", "cara": "pemakaman"})
## "cara" hanya salah satu dari CARA_PENYELESAIAN:
##     "pemakaman"  -> jasad diserahkan ke klien untuk diurus layak
##     "pengusiran" -> ritual pengusiran paksa tanpa memindahkan jasad
##     "tutup"      -> menutup kasus tanpa menemukan sumber
## ID ending diturunkan dari kasus: "<kasus>_baik", "<kasus>_netral",
## "<kasus>_buruk". ID ini stabil dan tidak boleh diganti (AGENTS 6).
##
## Fungsi ini TIDAK menampilkan apa pun (pola catat_pesan/pesan di comms.rpy):
## konten memanggil `call screen laporan`, lalu pesan penutup lewat `$`:
##     $ laporan = selesaikan_kasus({"kasus": "c01", "cara": "pemakaman"})
##     call screen laporan
##     $ telepon("koordinator", laporan["teks_koordinator"])
##
## Pemetaan ending (urutan prioritas, konservatif terhadap PRD 7.6 dan
## ARCHITECT 7.7):
##   1. meteran ekstrem (status_rasio "habis" / status_takut "penuh") -> buruk
##   2. belum ada simpulan analisis ("")                              -> buruk
##   3. cara "tutup"                                                  -> buruk
##   4. hasil analisis "salah"                                        -> buruk
##   5. hasil analisis "sebagian"                                     -> netral
##   6. cara "pemakaman" + hasil "benar"                              -> baik
##   7. cara "pengusiran" + hasil "benar"                             -> netral
## Meteran ekstrem sengaja menang atas pilihan pemain: PRD 15.2 menetapkan
## meteran ekstrem memicu ending buruk (M8.3).

init -40 python:
    ENDINGS = {}

    ## Label tampilan untuk laporan. Teks cerita tetap milik konten lewat
    ## def_ending(); ini hanya nama tindakan yang dipilih pemain.
    CARA_PENYELESAIAN = {
        "pemakaman": "Pemakaman layak",
        "pengusiran": "Pengusiran paksa",
        "tutup": "Menutup kasus",
    }

    def def_ending(id, judul, teks_laporan, syarat=None,
        teks_koordinator=None, teks_alasan=None):
        ## teks_koordinator dan teks_alasan bersifat tambahan (M8): konten
        ## memasok semua teks cerita. teks_alasan dipilih menurut kode alasan
        ## ("meter", "tanpa_sumber", "salah_baca", "sebagian", "pengusiran",
        ## "pemakaman") supaya ending buruk bisa dibedakan tanpa ID keempat.
        ENDINGS[id] = dict(
            judul=judul,
            teks_laporan=teks_laporan,
            syarat=syarat,
            teks_koordinator=teks_koordinator,
            teks_alasan=teks_alasan or {},
        )

    if persistent.endings is None:
        persistent.endings = set()

    if persistent.laporan_arsip is None:
        persistent.laporan_arsip = {}

    def catat_ending(id):
        if id not in ENDINGS:
            raise KeyError("Ending tidak terdaftar: " + id)
        persistent.endings.add(id)
        renpy.save_persistent()

    def catat_kasus_menyerah(kasus):
        ## Jalur menghentikan kasus dari ponsel (permintaan pemilik 2026-12-08):
        ## bukan penyelesaian, jadi tidak lewat selesaikan_kasus(). ID tetap
        ## diturunkan dari kasus ("<kasus>_menyerah") dan wajib didaftarkan
        ## konten lewat def_ending(); dengan begitu galeri/persistent mengenali
        ## jalur ini sebagai ending tersendiri, bukan c01_buruk.
        if not isinstance(kasus, str) or not kasus:
            raise ValueError("Kasus menyerah harus id string.")
        ending_id = kasus + "_menyerah"
        if ending_id not in ENDINGS:
            raise KeyError("Ending belum terdaftar: " + ending_id)
        catat_ending(ending_id)
        ## Keputusan pemain tidak boleh dibatalkan lewat rollback (kebijakan A8).
        renpy.block_rollback()
        return ending_id

    def _baca_pilihan(pilihan):
        ## Validasi payload. Kesalahan di sini adalah bug konten, bukan input
        ## pemain, jadi selalu dilempar (bukan diam-diam jadi ending buruk).
        if not isinstance(pilihan, dict):
            raise ValueError("Pilihan penyelesaian harus dict {'kasus', 'cara'}.")
        kasus = pilihan.get("kasus")
        cara = pilihan.get("cara")
        if not kasus or not isinstance(kasus, str):
            raise ValueError("Pilihan penyelesaian tanpa 'kasus'.")
        if cara not in CARA_PENYELESAIAN:
            raise ValueError("Cara penyelesaian tidak dikenal: " + repr(cara))
        return kasus, cara

    def tentukan_ending(pilihan):
        ## Murni logika: membaca state (hasil_analisis, status meteran) tanpa
        ## mengubah apa pun. Mengembalikan (id_ending, kode_alasan).
        kasus, cara = _baca_pilihan(pilihan)
        hasil = hasil_analisis.get(kasus, "")

        if status_rasio == "habis" or status_takut == "penuh":
            return kasus + "_buruk", "meter"
        if hasil == "":
            return kasus + "_buruk", "tanpa_sumber"
        if cara == "tutup":
            return kasus + "_buruk", "tanpa_sumber"
        if hasil == "salah":
            return kasus + "_buruk", "salah_baca"
        if hasil == "sebagian":
            return kasus + "_netral", "sebagian"
        if hasil != "benar":
            ## Nilai tak dikenal: perlakukan sebagai kasus tanpa sumber yang
            ## sah, bukan membuka ending baik.
            return kasus + "_buruk", "tanpa_sumber"
        if cara == "pemakaman":
            return kasus + "_baik", "pemakaman"
        return kasus + "_netral", "pengusiran"

    def selesaikan_kasus(pilihan):
        ## Menentukan ending, mencatat ke persistent, lalu menyiapkan laporan.
        ## Tidak menampilkan apa pun; konten yang memanggil layar dan pesan.
        global laporan_terakhir

        kasus, cara = _baca_pilihan(pilihan)
        ending_id, alasan = tentukan_ending(pilihan)

        if ending_id not in ENDINGS:
            raise KeyError("Ending belum terdaftar: " + ending_id)

        entri = ENDINGS[ending_id]
        teks_alasan = (entri.get("teks_alasan") or {}).get(alasan)

        laporan = dict(
            kasus=kasus,
            ending=ending_id,
            judul=entri["judul"],
            teks_laporan=entri["teks_laporan"],
            teks_alasan=teks_alasan,
            teks_koordinator=entri.get("teks_koordinator"),
            cara=cara,
            label_cara=CARA_PENYELESAIAN[cara],
            alasan=alasan,
            hasil_analisis=hasil_analisis.get(kasus, ""),
            temuan=[bukti["judul"] for _bid, bukti in daftar_berkas()],
        )

        persistent.laporan_arsip[ending_id] = dict(laporan)
        catat_ending(ending_id)
        laporan_terakhir = laporan
        ## Ending tidak boleh dibatalkan lewat rollback (kebijakan A8).
        renpy.block_rollback()
        return laporan


## Alur otomatis kasus (spec kasus 2 §15). Membaca persistent.endings saja;
## jalur menyerah tidak dihitung selesai, jadi pemain mengulang kasus itu.
init python:
    def daftar_kasus_selesai():
        selesai = set()
        for e in (persistent.endings or set()):
            if e.startswith("c") and "_" in e and not e.endswith("_menyerah"):
                selesai.add(e.split("_")[0])
        return sorted(selesai, key=lambda x: int(x[1:]))

    def kasus_berikutnya():
        semua_kasus = ["c01", "c02"]
        selesai = daftar_kasus_selesai()
        for k in semua_kasus:
            if k not in selesai:
                return k
        return None

    def label_start_kasus(case_id):
        return {
            "c01": "start_c01",
            "c02": "start_c02",
        }.get(case_id, "start_c01")


default laporan_terakhir = None
