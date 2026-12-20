# ARCHITECT — Berkas Mistis

| | |
|---|---|
| **Proyek** | Berkas Mistis (visual novel horor investigasi supranatural) |
| **Engine** | Ren'Py **8.5.3** (dikunci, M0.1; rilis stabil terbaru yang mendukung build **Web (Beta)** saat penguncian) |
| **Target MVP** | Web browser (HTML5) di itch.io, PC dan HP |
| **Merujuk ke** | `PRD.md` v0.9 |
| **Status** | Draf 0.39 |
| **Tanggal** | 2026-12-19 |

> Catatan baca: bagian bertanda **(Usulan)** adalah saran teknis yang belum dikunci. Angka-angka penyeimbang (nilai meteran, ambang) adalah titik awal untuk di-tuning lewat playtest.

---

## 1. Tujuan Dokumen

Dokumen ini menerjemahkan PRD menjadi rancangan teknis: struktur proyek, modul inti, model data, pola kode, batasan platform web, serta pipeline aset dan rilis. Tujuannya dua:

1. MVP (kasus 1) bisa dibangun tanpa perombakan besar.
2. Kasus 2 dan seterusnya cukup **menambah folder kasus baru**, bukan mengubah mesin inti.

## 2. Keputusan Arsitektur

| # | Keputusan | Alasan |
|---|---|---|
| A1 | Pakai Ren'Py tanpa engine tambahan | Sesuai PRD; semua mekanik (point-and-click, meteran, analisis) bisa dibuat dengan screen language dan Python |
| A2 | **Mesin inti dipisah dari konten kasus** (`core/` vs `cases/`) | Kasus baru tinggal menambah data dan skrip |
| A3 | **Data-driven**: bukti, hotspot, firasat, dan analisis didefinisikan sebagai data, bukan ditulis berulang di skrip | Mudah di-tuning, mudah ditambah, minim bug |
| A4 | Semua state yang berubah memakai `default` | Otomatis ikut save/load dan rollback |
| A5 | Konstanta definisi (`BUKTI`, `HOTSPOT`, dst.) **tidak diubah saat runtime** | Agar tidak ikut tersimpan dan tidak merusak kompatibilitas save antar-versi |
| A6 | UI memakai token dari `design-token.json` lewat skrip generator saat development | Satu sumber kebenaran untuk warna dan tipografi |
| A7 | **Web-first**: semua keputusan aset dan performa mengikuti batasan build web | Platform MVP adalah browser (PC dan HP) |
| A8 | Penalti meteran tidak bisa dibatalkan lewat rollback | Menjaga makna "keputusan salah" (lihat bagian 8.1) |
| A9 | **Versi Ren'Py dikunci di 8.5.3** | Proyek sudah dijalankan dan di-lint dengan SDK 8.5.3 (lihat `log.txt`); mengganti versi adalah keputusan pemilik proyek, bukan sesuatu yang asisten AI lakukan sendiri karena ada rilis baru |
| A10 | **Ukuran teks pemain diatur sendiri, bukan lewat preferensi Ren'Py** | `PRD.md` bagian 9 mensyaratkan "ukuran teks bisa diatur", tetapi Ren'Py 8.5.3 tidak menyediakannya: `preferences.font_size` hanya mengatur ketebalan karet penulisan dan tidak ada API pengikat style-preferences. Mekanismenya: ukuran dasar gaya teks inti dibaca sekali dari token, lalu diskalakan saat pemain memilih (M1.2, `game/screens.rpy` bagian "Ukuran teks pemain"). Bila Ren'Py kelak menawarkan mekanisme resmi, ganti yang ini dan hapus catatannya — jangan biarkan dua mekanisme hidup bersamaan |

## 3. Batasan Platform Web

Build web Ren'Py dibuat lewat **Web (Beta)** di Launcher. Hal yang perlu diperhatikan sejak awal (berdasarkan dokumentasi Ren'Py dan pengalaman pengembang di itch.io):

| Batasan | Dampak ke desain |
|---|---|
| Fitur masih berlabel **Beta**; build web bisa punya bug yang tidak ada di build desktop | Uji di web sejak dini dan berkala, jangan menunggu akhir |
| **Tidak ada multi-threading** | Jangan pakai `renpy.invoke_in_thread()` atau modul `threading`. Pemuatan gambar tidak bisa di-preload di latar, jadi bisa ada glitch framerate saat gambar pertama kali muncul |
| **Progressive download** (diatur di `progressive_download.txt`) bisa membuat gambar tampak pecah sebelum selesai dimuat | Untuk MVP yang kecil, matikan progressive download untuk gambar (Usulan) |
| File lebih dari 50MB tidak di-cache oleh browser | Pecah atau kompres aset besar |
| itch.io membatasi jumlah file dalam zip (dilaporkan 1000 file) | Upload `web.zip` hasil **Build Web Application**, jangan zip manual dari hasil *Build Distributions* |
| Audio baru bisa berbunyi setelah ada interaksi pemain | Layar peringatan konten berfungsi sebagai interaksi pertama |
| Memerlukan browser modern dengan WebAssembly; target mencakup Chrome, Edge, Firefox, Safari, dan versi mobile-nya | Uji di setidaknya Chrome desktop, Firefox, dan Safari iOS atau Chrome Android |
| `Quit()` mungkin tidak berfungsi seperti di desktop | Uji perilaku tombol keluar di web; sediakan alternatif jika perlu |

> Referensi: dokumentasi resmi Ren'Py, halaman *Web / HTML5* (`https://renpy.org/doc/html/web.html`). Detail dan versi bisa berubah, jadi cek ulang saat setup proyek.

**Aturan turunan:**
- Format gambar: **WebP**. Resolusi maksimum latar 1920×1080.
- Tanpa video di MVP. Efek dibuat dengan ATL/transform.
- Hindari shader kustom dan efek berat yang belum teruji di web.
- Simpan data pemain (save dan persistent) berada di penyimpanan browser; dapat hilang jika pemain menghapus data situs. Beri tahu pemain di halaman itch.io.

## 4. Struktur Proyek

```
berkas-mistis/
├── game/
│   ├── script.rpy                 # titik masuk: label start, urutan kasus
│   ├── options.rpy
│   ├── gui.rpy
│   ├── screens.rpy                # menu utama, save/load, preferences
│   ├── characters.rpy             # define Character untuk semua tokoh
│   │
│   ├── core/                      # MESIN INTI (tidak berisi cerita)
│   │   ├── tuning.rpy             # semua angka penyeimbang di satu tempat
│   │   ├── state.rpy              # default: meteran, bukti, flag
│   │   ├── meters.rpy             # kelas Meter + logika ambang
│   │   ├── evidence.rpy           # registry bukti + berkas kasus
│   │   ├── investigation.rpy      # hotspot + loop survei lokasi
│   │   ├── navigation.rpy         # registry lokasi + loop papan navigasi
│   │   ├── firasat.rpy            # sistem "Tanya Lily"
│   │   ├── gates.rpy              # gerbang progres
│   │   ├── deduction.rpy          # layar analisis bukti
│   │   ├── comms.rpy              # telepon/pesan teks koordinator IHM
│   │   ├── endings.rpy            # ending, laporan kasus, persistent
│   │   ├── fx.rpy                 # transform ATL: lampu berkedip, getar, blackout
│   │   ├── kronologi.rpy          # mekanik susun kronologi (M9.5) + evaluasi murni
│   │
│   ├── ui/
│   │   ├── tokens.rpy             # DIHASILKAN dari design-token.json
│   │   ├── screen_survei.rpy
│   │   ├── screen_papan.rpy
│   │   ├── screen_berkas.rpy
│   │   ├── screen_analisis.rpy
│   │   ├── screen_meters.rpy
│   │   ├── screen_kronologi.rpy   # susun urutan kronologi (M9.5)
│   │   ├── screen_pesan.rpy       # riwayat pesan (tidak lagi dibuka dari papan)
│   │   ├── screen_konfirmasi_menyerah.rpy  # konfirmasi hentikan kasus dari ponsel
│   │   ├── screen_laporan.rpy
│   │   ├── screen_arsip_tugas.rpy # arsip tugas & galeri ending
│   │   ├── screen_pilih_kasus.rpy # pilih kasus saat semua kasus selesai
│   │   └── screen_peringatan.rpy
│   │
│   ├── cases/
│   │   └── case01/
│   │       ├── data.rpy           # bukti, hotspot, firasat, analisis kasus 1
│   │       ├── b0_penugasan.rpy
│   │       ├── b1_briefing.rpy
│   │       ├── b2_lobi.rpy
│   │       ├── b3_riset.rpy
│   │       ├── b4_basement.rpy
│   │       ├── b5_analisis.rpy
│   │       ├── b6_penyelesaian.rpy
│   │       ├── b7_penutup.rpy
│   │       └── b8_menyerah.rpy    # jalur menghentikan kasus lewat ponsel
│   │   └── case02/
│   │       ├── data.rpy           # bukti, hotspot, firasat, analisis kasus 2
│   │       ├── b0_penugasan.rpy
│   │       ├── b1_briefing.rpy
│   │       ├── b2_kandang.rpy
│   │       ├── b3_rumah_warga.rpy
│   │       ├── b4_rumah_sesepuh.rpy
│   │       ├── b5_kebun.rpy
│   │       ├── b6_analisis.rpy
│   │       ├── b7_penyelesaian.rpy
│   │       ├── b8_penutup.rpy
│   │       └── b9_menyerah.rpy   # jalur menghentikan kasus lewat ponsel
│   │
│   ├── images/                    # hanya aset siap-build (WebP, ukuran akhir)
│   │   ├── bg/
│   │   ├── sprite/
│   │   └── ui/
│   ├── font/                      # font siap-build; catatan lisensi/sumber wajib (AGENTS.md bagian 8)
│   └── audio/
│       ├── music/
│       ├── sfx/
│       └── ambient/
│
├── assets-src/                    # sumber mentah dan hasil generatif; DI LUAR game/ (tidak ikut build)
├── tools/
│   └── gen_tokens.py              # design-token.json → game/ui/tokens.rpy
├── design-token.json
├── progressive_download.txt       # dibuat otomatis oleh Launcher saat build web pertama
├── docs/                          # PRD, ARCHITECT, AGENTS, GOVERNANCE, MILESTONES, DESIGN
└── .gitignore                     # *.rpyc, *.rpymc, cache/, saves/, hasil build web
```

**Prioritas init (Usulan):**

| Prioritas | Isi |
|---|---|
| `init -100` | `ui/tokens.rpy` |
| `init -50` | kelas inti (`Meter`, dll.) |
| `init -40` | registry dan fungsi bantu |
| `init 0` (default) | data kasus |

**Penamaan:**
- Label kasus: `c01_b2_lobi`, `c01_lobi_buku_keluhan` (prefiks kasus, nomor babak).
- ID bukti: `c01_keluhan_tamu`, `c01_denah_renovasi`.
- ID hotspot: nama objek pendek tanpa spasi (`buku_keluhan`).
- Flag: `c01_` + deskripsi (`c01_sudah_bicara_satpam`).
- Aset: `bg_c01_lobi.webp`, `spr_zayn_serius.webp`. Definisikan eksplisit di satu file jika nama otomatis Ren'Py tidak cocok.

## 5. Pemetaan Persyaratan ke Modul

| FR | Persyaratan | Modul / Berkas |
|---|---|---|
| FR-01 | Peringatan konten | `label splashscreen` + `ui/screen_peringatan.rpy` |
| FR-02 | Menu utama | `screens.rpy` |
| FR-03 | Dialog | `characters.rpy` + skrip kasus |
| FR-04 | Briefing | `cases/case01/b1_briefing.rpy` |
| FR-05 | Investigasi point-and-click | `core/investigation.rpy` + `ui/screen_survei.rpy` |
| FR-06 | Berkas kasus | `core/evidence.rpy` + `ui/screen_berkas.rpy` |
| FR-07 | Wawancara bersyarat | `menu` dengan kondisi `if` berbasis `bukti_ditemukan` |
| FR-08 | Tanya Lily | `core/firasat.rpy` |
| FR-09 | Gerbang progres | `core/gates.rpy` |
| FR-10 | Analisis bukti | `core/deduction.rpy` + `ui/screen_analisis.rpy` |
| FR-11 | Penyelesaian dan 3 ending | `core/endings.rpy` + `cases/case01/b6_penyelesaian.rpy` |
| FR-12 | Laporan kasus | `core/endings.rpy` (layar laporan) |
| FR-13 | Save, load, rollback, skip, auto | bawaan Ren'Py + kebijakan rollback (bagian 8.1) |
| FR-14 | Efek atmosferik | `core/fx.rpy` |
| FR-15 | Galeri ending | `persistent` + layar galeri |
| FR-16 | Dua meteran | `core/meters.rpy` + `ui/screen_meters.rpy` |
| FR-17 | Telepon/pesan teks | `core/comms.rpy` + `ui/screen_pesan.rpy` |
| FR-18 | Efek meteran ke gameplay | `core/tuning.rpy` + `core/meters.rpy` |

## 6. Model Data

### 6.1 State yang tersimpan (mutable)

Semua dideklarasikan dengan `default` supaya ikut save dan rollback.

| Variabel | Tipe | Keterangan |
|---|---|---|
| `rasionalitas` | `Meter` | Meteran Zayn, mulai penuh |
| `ketakutan` | `Meter` | Meteran Lily, mulai kosong |
| `bukti_ditemukan` | `set` | ID bukti yang sudah ditemukan |
| `aksi_di_lokasi` | `int` | Jumlah aksi investigasi di lokasi saat ini |
| `status_rasio`, `status_takut` | `str` | Hasil `cek_ambang()`; hanya dibaca di luar mesin meteran |
| `ambang_tercapai` | `set` | Ambang yang sudah pernah terdeteksi, supaya tiap ambang hanya dilaporkan sekali |
| `ukuran_teks` | `str` | Pilihan ukuran teks pemain (A10); ada di `core/state.rpy` sejak M2 |
| `lokasi_survei` | `str` | Lokasi yang sedang disurvei; diisi pemanggil sebelum `call investigasi_lokasi` (M3) |
| `firasat_dipakai` | `dict` | Hitungan pemakaian Tanya Lily per lokasi |
| `riwayat_pesan` | `list` | Pesan dan telepon koordinator |
| `analisis_pilihan` | `dict` | Kesimpulan yang dipilih pemain |
| `hasil_analisis` | `dict` | Simpulan terakhir per kasus (`benar`/`sebagian`/`salah`); dibaca `selesaikan_kasus()` (M8) |
| `laporan_terakhir` | `dict` | Data laporan kasus terakhir yang ditampilkan `screen laporan` (M8) |
| `flag_*` | `bool` | Penanda kejadian cerita |
| `persistent.endings` | `set` | Ending yang pernah dicapai (lintas save) |

### 6.2 Definisi konstan (tidak berubah saat runtime)

| Konstanta | Isi |
|---|---|
| `BUKTI` | ID → judul, deskripsi, lokasi, kategori |
| `HOTSPOT` | ID lokasi → daftar objek (area, syarat muncul, id aksi) |
| `FIRASAT` | ID lokasi → tingkat petunjuk samar berurutan |
| `ANALISIS` | ID kasus → entitas benar, jangkar benar, bukti wajib, hasil per kombinasi |
| `ENDINGS` | ID ending → judul, teks laporan, teks koordinator, teks per alasan, syarat |

### 6.3 Tuning (satu tempat)

`core/tuning.rpy` memuat semua angka yang akan sering diubah saat playtest. **Nilai di bawah adalah titik awal yang boleh di-tuning lewat playtest**; aturan ambangnya sendiri (rasionalitas ≤ 30, ketakutan ≥ 70, meteran ekstrem memicu ending buruk) sudah ditetapkan di `PRD.md` §15.2 — bukan Usulan.

| Konstanta | Nilai awal | Keterangan |
|---|---|---|
| `RASIO_MAKS` / `RASIO_AWAL` | 100 / 100 | Meteran Zayn mulai penuh |
| `RASIO_PENALTI_SALAH` | 25 | Pengurang per simpulan analisis yang salah (diperkuat 2026-12-18 dari 10; tiga kali salah di bawah `RASIO_AMBANG_RENDAH`, empat kali -> habis) |
| `TAKUT_MAKS` / `TAKUT_AWAL` | 100 / 0 | Meteran Lily mulai kosong |
| `TAKUT_PER_AKSI` | 2 | Penambah per aksi investigasi di lokasi |
| `TAKUT_PER_FIRASAT` | 8 | Penambah per pemakaian Tanya Lily |
| `TAKUT_AMBANG_TINGGI` | 70 | Ambang efek ketakutan tinggi |
| `RASIO_AMBANG_RENDAH` | 30 | Ambang efek rasionalitas rendah |
| `RASIO_KEPUTUSAN_SALAH` | 25 | Pengurang per keputusan terburu-buru di lantai atas (seperempat bar; 3x terburu-buru = 25, melewati ambang rendah) |
| `RASIO_KEPUTUSAN_BENAR` | 10 | Pemulihan per keputusan metodis di lantai atas (sengaja lebih kecil dari penalti; mentok di `RASIO_MAKS`) |

## 7. Pola Kode Inti

Cuplikan berikut adalah pola, bukan kode final. Sesuaikan saat implementasi.

### 7.1 Meteran

```renpy
# core/meters.rpy
init -50 python:
    class Meter:
        def __init__(self, nilai, minimum=0, maksimum=100):
            self.nilai = nilai
            self.minimum = minimum
            self.maksimum = maksimum

        def ubah(self, delta):
            self.nilai = max(self.minimum, min(self.maksimum, self.nilai + delta))

        def persen(self):
            return (self.nilai - self.minimum) / float(self.maksimum - self.minimum)

# core/state.rpy
default rasionalitas = Meter(RASIO_AWAL, 0, RASIO_MAKS)   # Zayn: mulai penuh
default ketakutan = Meter(TAKUT_AWAL, 0, TAKUT_MAKS)      # Lily: mulai kosong
default bukti_ditemukan = set()
default aksi_di_lokasi = 0
```

Pastikan `tuning.rpy` dimuat sebelum `state.rpy` (prioritas init).

### 7.2 Registry bukti

```renpy
# core/evidence.rpy
init -40 python:
    BUKTI = {}

    def def_bukti(id, judul, deskripsi, lokasi):
        BUKTI[id] = dict(judul=judul, deskripsi=deskripsi, lokasi=lokasi)

    def temukan_bukti(id):
        if id not in bukti_ditemukan:
            bukti_ditemukan.add(id)
            renpy.notify("Bukti baru: " + BUKTI[id]["judul"])
```

```renpy
# cases/case01/data.rpy
init python:
    def_bukti("c01_keluhan_tamu", "Buku keluhan lama",
              "Keluhan berulang soal lampu dan hawa dingin di area basement, "
              "terutama dari sekitar 2008 saat hotel masih beroperasi.",
              "c01_lobi")
```

### 7.3 Hotspot dan layar survei

```renpy
# cases/case01/data.rpy
init python:
    def_hotspot("c01_lobi", "buku_keluhan", (420, 610, 260, 140), "c01_lobi_buku_keluhan")
    def_hotspot("c01_lobi", "meja_penjaga", (900, 560, 380, 200), "c01_lobi_meja_penjaga",
        syarat=lambda: bukti_cukup(BUKTI_BASEMENT, 3))

# core/investigation.rpy (sudah diimplementasikan di M3)
screen survei(lokasi):
    for h in daftar_hotspot(lokasi):
        button:
            area h["area"]
            style "survei_hotspot"
            action Return(h["id"])

    hbox:
        textbutton _("Berkas") action Return("berkas")
        textbutton _("Kembali") action Return("keluar")
```

Area hotspot memakai koordinat 1920×1080 (`gui.init(1920, 1080)`). `def_hotspot` menolak area yang lebih kecil dari `TOKEN_COMPONENT_HOTSPOT_MIN_SIZE`, supaya hotspot cukup besar untuk disentuh. Id `berkas` dan `keluar` dicadangkan untuk tombol layar.

### 7.4 Loop survei lokasi

```renpy
# cases/case01/b2_lobi.rpy
label c01_b2_lobi:
    scene bg_c01_lobi with dissolve
    $ lokasi_survei = "c01_lobi"
    call investigasi_lokasi
    return

# Loop ada di core/investigation.rpy (label investigasi_lokasi). Loop
# memvalidasi label aksi hotspot tanpa-syarat lebih dulu (kandidat 5), mereset
# aksi_di_lokasi, lalu memanggil on_aksi_investigasi() setiap aksi — tapi hanya
# setelah label aksi terverifikasi ada — dan memanggil label aksi milik hotspot
# lewat aksi_hotspot(). Pindah ke basement dilakukan oleh label aksi itu
# sendiri dengan `jump`, karena label aksi dipanggil dengan `call`.

label c01_lobi_buku_keluhan:
    z "Buku keluhan lama, dari jaman hotel masih buka. Hampir semuanya soal lampu dan hawa dingin."
    $ temukan_bukti("c01_keluhan_tamu")
    return
```

Setelah tiap aksi, loop memanggil `on_aksi_investigasi()` (lihat §7.10): penambahan ketakutan **dan** pengecekan ambang dikerjakan di mesin meteran. Skrip kasus tidak mengubah nilai meteran sendiri, dan tidak perlu memanggil `cek_ambang()` langsung.

**Lantai atas (M9.4, 2026-12-06) memakai mekanik berbeda** — branch choice, bukan loop hotspot: `label c01_b2_lantai_atas` memakai `menu:` langsung (bukan `call investigasi_lokasi`). Tiap titik keputusan menawarkan **empat opsi: satu metodis, tiga terburu-buru, tanpa label** — pemain harus menalar sendiri mana yang mengikuti cara Zayn (keputusan pemilik proyek: "dinyatakan secara implisit, biar pemain kesulitan"). Keputusan metodis memanggil `tambah_rasionalitas()` (positif), terburu-buru memanggilnya dengan negatif; ketakutan naik sekali lewat `tambah_ketakutan()` pada momen atmosferik. Posisi opsi metodis diacak antar-titik supaya tidak mudah ditebak. Scene satu-kali (flag `c01_lantai_atas_diperkenalkan`) supaya konsekuensi meteran tidak dipanen ulang. Lantai atas **tidak** menghasilkan bukti — rantai petunjuk babak 2 sudah lengkap di lobi (PRD §7.5).

**Ruang Arsip (M9.5, 2026-12-07) mekanik ketiga** — susun urutan kronologi, bukan hotspot / branch choice. Lokasi `c01_ruang_arsip`, scene `label c01_b3_riset`, dibuka `syarat=lambda: c01_lantai_atas_selesai`. `label c01_b3_riset` memanggil `call screen kronologi(KRONOLOGI_ITEMS, ...)`, mengevaluasi `_return` lewat `evaluasi_kronologi(urutan, kunci)`, **retry** bila salah (tidak ada soft-lock), **Keluar `Return(None)`** return tanpa bukti. `KRONOLOGI_ITEMS`, `KRONOLOGI_KUNCI`, bukti, dan narasi di konten kasus. Bukti = `c01_arsip_hilang_2008`, `c01_denah_ruang_listrik` (PRD §7.5). Scene satu-kali `c01_ruang_arsip_diperkenalkan`. **Meteran tidak dipakai.** `kronologi.rpy` PEMILIK TUNGGAL protokol (evaluasi murni); rendering di `screen_kronologi`. Mekanik baru disetujui pemilik proyek 2026-12-07 (R5).

**Basement / area 4 (M9.6, 2026-12-07) mekanik gabungan** - senter/gelap + cocokkan denah + matikan aliran listrik, disetujui pemilik proyek 2026-12-07. Lokasi `c01_basement`, scene `label c01_b4_basement`, dibuka `syarat=lambda: semua_bukti_lokasi("c01_ruang_arsip") and hasil_analisis.get("c01") == "benar"` (pembukaan progresif + **kesimpulan benar**; permintaan pemilik 2026-12-07: basement/area4 hanya terbuka ketika kesimpulan benar, bukan hanya menyelesaikan area 3; tanpa deadlock karena kombinasi `benar` hanya memakai bukti area 3; **catatan canon:** PRD §7.4 menaruh basement (4) sebelum analisis (5), perubahan ini menggeser urutan babak secara halus; PRD §7.4 perlu diperbarui pemilik bila perubahan ini dimaksudkan permanen). Dua layar berurutan: `call screen ruang_bawah_denah(...)` (senter hanya menyinari satu pintu; pemain memilih pintu yang TIDAK tercatat di denah resmi = ruang listrik diakali) lalu `call screen ruang_bawah_listrik(...)` (susun urutan memutus panel agar aman dimasuki). Evaluasi murni `evaluasi_denah(pilihan, ruang_benar)` dan `evaluasi_urutan_listrik(urutan, kunci)` di `core/basement.rpy` (PEMILIK TUNGGAL); rendering `ui/screen_basement.rpy`. Urutan listrik keliru memicu gangguan: konten memanggil `tambah_ketakutan(TAKUT_BASEMENT_LISTRIK_SALAH)` + `kedip_lampu()`/`getar_layar()` lalu **retry** tanpa soft-lock. Momen gelap menaikkan ketakutan sekali `TAKUT_BASEMENT_GELAP` (dipanen sekali lewat flag `c01_basement_diperkenalkan`). Bukti = `c01_konfirmasi_ruang_listrik` (konfirmasi jangkar di lokasi, PRD §7.5); bukti itu juga opsi **sebagian** untuk simpulan Lokasi Jangkar. Flag `c01_basement_diperkenalkan`, `c01_basement_selesai` (cadangan gerbang penyelesaian M9.8). `uji_basement` terdaftar `UJI_MILESTONE`; angka di `tuning.rpy`.

**Penyelesaian kasus 1 (M9.8, 2026-12-07) pemicu otomatis** - setelah area 4 selesai, cerita **langsung melanjutkan** ke `label c01_b6_penyelesaian`; pemain tidak kembali ke papan. Rantai: `label c01_b4_basement` diawali guard `if c01_basement_selesai: jump .selesai`; `label .selesai` memanggil `c01_b6_penyelesaian` hanya bila `c01_basement_selesai and not c01_kasus_selesai` (sekali; flag baru `c01_kasus_selesai` di `core/state.rpy`). Scene memuat percakapan Suhendra (NPC tanpa sprite; pola tag `pembicara` + `with dissolve`), laporan + kesimpulan Zayn yang membaca `hasil_analisis.get("c01")` apa adanya, lalu `menu:` (caption sebagai menuitem pertama) dengan tiga `cara`: `"pemakaman"` / `"pengusiran"` / `"tutup"`. `$ laporan = selesaikan_kasus({"kasus": "c01", "cara": cara})` (M8.1) lalu `call screen laporan`. Ending `def_ending("c01_baik"/"c01_netral"/"c01_buruk")` didaftarkan di konten kasus (bukan di `core/`), id stabil sesuai kontrak `endings.rpy`; pemetaan `benar+pemakaman → c01_baik`, `benar+pengusiran`/`sebagian → c01_netral`, `salah`/`tutup`/meteran ekstrem/simpulan kosong `→ c01_buruk`. Tidak ada mekanik atau layar baru: memakai `menu`, `selesaikan_kasus`, `screen laporan` yang sudah ada di `core/`. Canon PRD §7.1/§7.6 dijaga: pelaku tak diketahui, identitas korban tak ditelusuri, cara jasad sampai di ruang listrik tak dijelaskan, jasad ditangani tertahan dan hormat. Uji `uji_penyelesaian` terdaftar `UJI_MILESTONE`; penutup kasus + pesan pencairan koordinator menyusul M9.9 (`b7_penutup`).

**Penutup kasus 1 (M9.9, 2026-12-07) layar hitam tanpa sprite** - `cases/case01/b7_penutup.rpy`: `label c01_b7_percakapan` (isi) + `label c01_b7_penutup` (pembungkus). Setelah `call screen laporan` di b6, konten memanggil `c01_b7_penutup`: latar `Solid(TOKEN_PRIMITIVE_COLOR_INK__950)` sama seperti prolog b0, **tanpa sprite, hanya dialog**, percakapan telepon koordinator dengan Zayn dan Lily, mencabang pada `laporan_terakhir["ending"]` (`c01_baik`/`c01_netral`/`c01_buruk`, plus fallback bila laporan kosong). Setelah percakapan, `label c01_b7_penutup` memanggil `renpy.full_restart()` → **kembali ke menu utama** (perilaku Ren'Py untuk mengakhiri permainan; memakai `config.end_game_transition`). **API baru di `core/comms.rpy`** (bukan layar baru di konten): `mulai_panggilan(pengirim)` / `akhiri_panggilan()` / `bicara_telepon(pengirim, teks)`, supaya indikator `screen panggilan` ditahan sekali untuk seluruh percakapan, tidak berkedip per kalimat seperti `telepon()`. Koordinator tetap tanpa nama dan tanpa sprite. Dua label dipisah agar isi percakapan bisa diuji tanpa mengakhiri sesi (`uji_penutup` terdaftar `UJI_MILESTONE`; tidak memanggil `full_restart`).

### 7.5 Tanya Lily

- `FIRASAT[lokasi]` berisi daftar petunjuk samar berurutan (makin sering dipakai di lokasi yang sama, makin spesifik).
- Tiap pemakaian: `firasat_dipakai[lokasi]` bertambah dan ketakutan naik sebesar `TAKUT_PER_FIRASAT` **lewat API meteran (M2)**, bukan diubah langsung dari modul firasat.
- Jika `ketakutan.nilai >= TAKUT_AMBANG_TINGGI`, firasat dibuat kurang jelas atau tidak tersedia (ditetapkan di `PRD.md` §15.2; hanya angka ambangnya yang boleh di-tuning).

### 7.6 Gerbang progres

```renpy
# core/gates.rpy
init python:
    def bukti_cukup(wajib, minimum):
        return len(set(wajib) & bukti_ditemukan) >= minimum

    def semua_bukti_lokasi(lokasi):
        ids = [id for id, b in BUKTI.items() if b["lokasi"] == lokasi]
        return bool(ids) and all(id in bukti_ditemukan for id in ids)
```

Hotspot basement memakai `syarat=lambda: bukti_cukup(BUKTI_BASEMENT, 3)`. (Nilai minimum adalah Usulan.)

`semua_bukti_lokasi(lokasi)` membuka lokasi berikutnya di papan setelah semua bukti `lokasi` terkumpul (pembukaan progresif, keputusan pemilik proyek 2026-12-06). Lokasi bersyarat yang belum terbuka **disembunyikan** dari papan — tidak ditampilkan sebagai polaroid terkunci — supaya pemain tidak bisa menyimpulkan lokasi misteri dari lokasi yang terkunci. Lokasi tanpa bukti dianggap belum lengkap (`False`) agar lokasi berikutnya tidak terbuka tanpa progres apa pun.

### 7.7 Analisis bukti

Layar analisis menampilkan slot kesimpulan (jenis entitas, lokasi jangkar). Pemain memasukkan bukti dari berkas kasus ke slot yang relevan. Hasil dibandingkan dengan `ANALISIS["c01"]`:

| Hasil | Efek |
|---|---|
| Benar | Membuka penyelesaian dengan jangkar yang benar (ending baik tersedia) |
| Sebagian benar | Penyelesaian terbuka, tetapi opsi terbatas (ending netral) |
| Salah | `terapkan_penalti(n=RASIO_PENALTI_SALAH)` (lihat §7.10 — bukan mengubah meteran langsung, supaya rollback ikut diblokir); pemain boleh mencoba lagi sampai meteran habis atau memilih menutup kasus |

### 7.8 Telepon dan pesan koordinator

```renpy
# core/comms.rpy
default riwayat_pesan = []

init python:
    def pesan(pengirim, teks):
        riwayat_pesan.append((pengirim, teks))
```

Layar `pesan` menampilkan `riwayat_pesan` sebagai gelembung chat atau layar panggilan. Koordinator **tidak punya sprite**; hanya teks percakapan dengan sebutan "Koordinator" — **tanpa nama karakter** (ditetapkan di PRD bagian 15); jangan buat nama atau penanda sementara.

### 7.9 Peringatan konten

```renpy
label splashscreen:
    call screen peringatan_konten
    return
```

Layar ini memberi pilihan melanjutkan atau keluar, dan sekaligus menjadi interaksi pertama agar audio bisa dimulai di browser.

### 7.10 Kontrak antarmuka inti (dibekukan)

Tabel ini menyalin kontrak antarmuka dari `MILESTONES.md` bagian 5; urutan pengerjaannya tetap mengikuti milestone di dokumen itu. Kolom **Pemilik** menyebut modul tempat fungsi atau layar didefinisikan — satu kemampuan, satu pemilik. Kolom **Dipakai oleh** adalah konsumen yang hanya boleh *memanggil* antarmuka ini, bukan membuat versinya sendiri.

| API | Pemilik (modul) | Dipakai oleh | Keterangan |
|---|---|---|---|
| `Meter.ubah(delta)` | `core/meters.rpy` | mesin meteran | Menambah/mengurangi nilai dengan batas minimum–maksimum |
| `on_aksi_investigasi()` | `core/meters.rpy` | `core/investigation.rpy`, konten kasus | Menambah ketakutan per aksi investigasi, lalu memanggil `cek_ambang()` |
| `terapkan_penalti(n=RASIO_PENALTI_SALAH)` | `core/meters.rpy` | `core/deduction.rpy`, konten kasus | Mengurangi rasionalitas, memblokir rollback, lalu memanggil `cek_ambang()` |
| `tambah_rasionalitas(n)` | `core/meters.rpy` | konten kasus (branch choice lantai atas M9.4) | Penambah/pengurang rasionalitas yang tetap memicu `cek_ambang()` |
| `cek_ambang()` | `core/meters.rpy` | mesin meteran saja | Satu-satunya tempat ambang dihitung |
| `status_rasio`, `status_takut` | `core/meters.rpy` | `ui/screen_meters.rpy`, `core/fx.rpy`, `core/firasat.rpy`, `core/deduction.rpy`, konten kasus | Hanya dibaca; pemanggil tidak menghitung ulang ambang |
| `temukan_bukti(id)` | `core/evidence.rpy` | `core/investigation.rpy`, konten kasus | Menambah ID ke `bukti_ditemukan` |
| `punya_bukti(id)` | `core/evidence.rpy` | `core/investigation.rpy`, `core/deduction.rpy`, konten kasus | Pemeriksa kepemilikan bukti; dasar opsi wawancara bersyarat (FR-07) |
| `bukti_cukup(wajib, minimum)` | `core/gates.rpy` | `core/investigation.rpy` (syarat hotspot), konten kasus | Gerbang progres berbasis jumlah bukti (FR-09) |
| `semua_bukti_lokasi(lokasi)` | `core/gates.rpy` | konten kasus (`syarat` lokasi papan) | Pembukaan progresif lokasi: True bila seluruh bukti `lokasi` terkumpul |
| `catat_ending(id)` | `core/endings.rpy` | alur ending | Mencatat ending ke `persistent` |
| `catat_kasus_menyerah(kasus)` | `core/endings.rpy` | konten kasus (jalur menyerah) | Mencatat ending `<kasus>_menyerah` ke `persistent` dan memblokir rollback. Bukan penyelesaian: tidak lewat `selesaikan_kasus()`, tidak mengisi `laporan_terakhir` |
| `evaluasi_kronologi(urutan, kunci)` | `core/kronologi.rpy` | konten kasus | Mekanik susun kronologi; `True` bila urutan id sama kunci; murni |
| `call screen kronologi(items, judul="...")` | `ui/screen_kronologi.rpy`, `core/kronologi.rpy` | konten kasus | Susun kartu kejadian berurutan; `Return(list(urutan))` bila Periksa; `Return(None)` keluar |
| `call screen survei(lokasi)` | `ui/screen_survei.rpy`, `core/investigation.rpy` | konten kasus | Survei point-and-click sebuah lokasi (FR-05) |
| `def_hotspot(lokasi, id, area, aksi, syarat=None)` | `core/investigation.rpy` | konten kasus | Mendaftarkan hotspot; menolak id cadangan (`berkas`, `keluar`, `lily` — di `HOTSPOT_ID_CADANGAN`, diturunkan dari konstanta protokol survei), id ganda, dan area di bawah `TOKEN_COMPONENT_HOTSPOT_MIN_SIZE` |
| `daftar_hotspot(lokasi)`, `aksi_hotspot(lokasi, id)` | `core/investigation.rpy` | `ui/screen_survei.rpy`, `core/investigation.rpy` | Hotspot yang lolos syarat; label aksi dari id |
| `call investigasi_lokasi` | `core/investigation.rpy` | konten kasus | Loop survei; pemanggil mengisi `lokasi_survei` dahulu. Validasi dini: label aksi hotspot tanpa-syarat diperiksa saat masuk; di dev (`config.developer`) label yang tidak ada melempar `ValueError` — bug konten tidak dibayar pemain sebagai aksi + ketakutan |
| `def_lokasi(id, nama, label, posisi, syarat=None, kasus=None, selesai=None)` | `core/navigation.rpy` | konten kasus | Mendaftarkan lokasi papan navigasi. Menolak id cadangan papan (`berkas`, `analisis`, `pesan`, `keluar` — `PAPAN_ID_CADANGAN`) dan id ganda. `posisi` = koordinat 1920×1080 untuk polaroid papan. `kasus` (opsional, default awalan id) mengikat lokasi ke satu papan supaya lokasi kasus lain tidak bocor; `selesai` (opsional, default `semua_bukti_lokasi(id)`) adalah predikat area tuntas |
| `def_menyerah(kasus, label)`, `periksa_menyerah(kasus)` | `core/navigation.rpy` | konten kasus, `core/navigation.rpy` | Mendaftarkan label jalur menghentikan kasus dari ponsel (permintaan pemilik 2026-12-08). Menolak pendaftaran ganda; `periksa_menyerah` memvalidasi label saat masuk papan (pola `periksa_label_lokasi`) |
| `def_debrief(kasus, label)`, `periksa_debrief(kasus)` | `core/navigation.rpy` | konten kasus, `core/navigation.rpy` | Mendaftarkan label debrief yang dipanggil saat Analisis di papan menyimpulkan `"benar"` dan semua area kasus sudah tuntas (`lokasi_aktif(kasus) is None`). Menolak pendaftaran ganda; label divalidasi saat masuk papan |
| `daftar_lokasi(kasus=None)`, `lokasi_kasus(kasus)`, `lokasi_selesai(id)`, `lokasi_aktif(kasus)`, `periksa_label_lokasi(kasus=None)` | `core/navigation.rpy` | `ui/screen_papan.rpy`, `core/navigation.rpy` | Lokasi milik satu kasus yang lolos syarat (lokasi bersyarat yang belum terbuka disembunyikan, 2026-12-06); area aktif = lokasi terbuka pertama yang belum tuntas (penanda "Selesaikan dulu" di papan); validasi dini label lokasi tanpa-syarat (pola 7.3) |
| `call papan_navigasi(kasus)` | `core/navigation.rpy`, `ui/screen_papan.rpy` | `script.rpy` | Papan navigasi utama setelah prolog: memilih lokasi (satu aksi investigasi per pindah), membuka Berkas, Analisis, dan riwayat Pesan. Papan tidak menggantikan `investigasi_lokasi`; ia memanggil label babak lokasi |
| `daftar_berkas()` | `core/evidence.rpy` | `ui/screen_berkas.rpy` | Bukti yang sudah ditemukan untuk layar berkas |
| `tanya_lily(lokasi)` | `core/firasat.rpy` | tombol di layar survei, konten kasus | Firasat berurutan; penambahan ketakutan lewat API meteran, bukan dihitung sendiri |
| `kedip_lampu()`, `getar_layar()`, efek lain | `core/fx.rpy` | konten kasus, dipicu oleh status meteran | Efek atmosferik (FR-14) |
| `pesan(pengirim, teks)`, `telepon(pengirim, teks)` | `core/comms.rpy`, `ui/screen_pesan.rpy` | konten kasus | Menyimpan ke `riwayat_pesan`; koordinator tanpa sprite dan tanpa nama. Kontrak pemanggilan: hanya lewat statement `$` dari label saat runtime (mis. `$ telepon("koordinator", "...")`) — jangan saat init (renpy.say membuka interaksi) dan jangan langsung dari action screen (pencatatan riwayat harus tetap di checkpoint statement agar ikut rollback) |
| `call screen analisis("c01")` | `core/deduction.rpy`, `ui/screen_analisis.rpy` | konten kasus | Pemanggilan contoh untuk kasus 1; parameter adalah ID kasus yang dibandingkan dengan `ANALISIS` |
| `selesaikan_kasus(pilihan)` | `core/endings.rpy` | konten kasus | Menentukan alur ending (FR-11) dan laporan kasus (FR-12). `pilihan` = `{"kasus": "c01", "cara": "pemakaman"\|"pengusiran"\|"tutup"}`; membaca `hasil_analisis` dan `status_rasio`/`status_takut`, mencatat `persistent.endings`, mengisi `laporan_terakhir`, lalu mengembalikan data laporan. Tidak menampilkan apa pun; konten memanggil `call screen laporan` lalu pesan penutup lewat `$ telepon(...)` |
| `call screen laporan` | `ui/screen_laporan.rpy` | konten kasus | Menampilkan `laporan_terakhir` (temuan, keputusan, hasil) sebagai tampilan saja (R3) |
| `call screen konfirmasi_menyerah` | `ui/screen_konfirmasi_menyerah.rpy` | `core/navigation.rpy` | Konfirmasi sebelum jalur menyerah. `Return(True)` = lanjut, `Return(False)` = batal. Layar tampilan saja; tidak mengubah state |

Aturan pemakaian:

- **Bekukan (R4):** nama dan parameter di tabel ini tidak boleh diubah setelah milestone konsumennya mulai memakainya. Menambah boleh; mengganti nama merusak kode pemanggil dan save lama.
- **Konten hanya memanggil (R3):** folder `cases/` tidak mendefinisikan fungsi, layar, atau mekanik baru; ia hanya memakai tabel ini.
- **Konsumen membaca, tidak menghitung ulang (R2):** ambang, penalti, dan kondisi gerbang dihitung di modul pemiliknya; pemanggil hanya membaca `status_rasio` dan `status_takut`.
- `cek_ambang()` dipanggil hanya dari dalam mesin meteran itu sendiri (lewat `on_aksi_investigasi()`, `terapkan_penalti()`, `tambah_ketakutan()`, dan `tambah_rasionalitas()`), bukan dari layar, efek, atau skrip kasus.
- Contoh di 7.1–7.9 memakai antarmuka yang sama dengan tabel ini; bila sebuah contoh terlihat menyimpang, **tabel ini yang berlaku**.

### 7.11 Papan navigasi utama (ditambahkan 2026-12-02)

Papan navigasi adalah layar utama setelah prolog, bukan pengganti loop survei:

```renpy
# script.rpy
call c01_b0_penugasan
call c01_b1_briefing
call papan_navigasi("c01")

# cases/case01/data.rpy
init python:
    def_lokasi("c01_lobi", "Lobi Hotel", "c01_b2_lobi", (780, 470))
```

- Papan mengembalikan id lokasi, atau `PAPAN_BERKAS`/`PAPAN_ANALISIS`/`PAPAN_PESAN`/`PAPAN_KELUAR`.
- **Pindah lokasi = satu aksi investigasi** (`on_aksi_investigasi()` dipanggil sekali sebelum label lokasi), sesuai PRD §6 "pergantian area".
- Label babak lokasi tetap memakai `call investigasi_lokasi` dan harus `return`, bukan `jump`, supaya kendali kembali ke papan.
- Label lokasi yang sudah pernah dibuka wajib memakai flag (`c01_lobi_diperkenalkan`) agar dialog pembuka tidak terulang saat pemain kembali dari papan.
- Tombol Analisis nonaktif selama `ANALISIS[kasus]` belum terdaftar; data analisis menyusul di M9.7.
- V2 (2026-12-02) hanya mengubah tampilan papan: polaroid lokasi, buku dua halaman (analisis + status simpulan), perkamen berkas, ponsel, stempel progres, catatan tugas, dan denah hotel dari garis `Solid`. Tidak ada mekanik baru saat itu; `PAPAN_PESAN` dahulu membuka layar `pesan`.
- Sejak 2026-12-08 `PAPAN_PESAN` membuka konfirmasi menyerah, bukan riwayat pesan (lihat §7.12).

### 7.12 Jalur menghentikan kasus lewat ponsel (ditambahkan 2026-12-08)

Permintaan pemilik: riwayat pesan tidak lagi dibuka dari papan; menekan ponsel berarti melapor bahwa IHM tidak bisa menangani kasus. Jalur ini **bukan** penyelesaian kasus:

- `screen papan` tetap mengembalikan `PAPAN_PESAN` (nilai kawat rilis dipertahankan). `label papan_navigasi` membuka `screen konfirmasi_menyerah`, lalu bila dikonfirmasi memanggil label yang didaftarkan konten lewat `def_menyerah(kasus, label)`.
- Konfirmasi wajib: ponsel adalah tombol besar di layar sentuh; tanpa konfirmasi satu salah tekan mengakhiri permainan.
- Konten `cases/case01/b8_menyerah.rpy`: `c01_b8_menyerah_percakapan` (layar hitam, tanpa sprite, hanya suara telepon — pola `b7`) + `c01_b8_menyerah` (mencatat ending dan kembali ke menu utama lewat `renpy.full_restart()`).
- Ending dicatat sebagai id baru `c01_menyerah` lewat `catat_kasus_menyerah("c01")`; id lama tidak diganti. Tidak ada `screen laporan`, tidak ada laporan penyelesaian, dan koordinator menyatakan pencairan tidak diproses.
- Konsekuensi produk: PRD §7.6 menyatakan semua ending ditutup laporan kasus + pesan koordinator. Jalur ini adalah pengecualian yang disetujui pemilik 2026-12-08 dan dicatat di PRD §7.6.
- `screen pesan` + `riwayat_pesan` tetap ada karena masih dipakai prolog dan indikator panggilan; layar `pesan` tidak lagi punya pemanggil.
- Semua angka/teks tetap di tempatnya: tidak ada angka penyeimbang baru, jadi tidak ada perubahan `core/tuning.rpy`.

### 7.13 Kasus 2 — Kuyang di Kampung Banten (ditambahkan 2026-12-19)

Implementasi mengikuti `docs/superpowers/specs/2026-12-19-kasus2-design.md` dan `docs/superpowers/plans/2026-12-19-kasus2-implementation.md`. Semua isi ada di `cases/case02/`; mesin inti tidak berubah kecuali helper alur di `core/endings.rpy` dan `script.rpy`.

- **Data & babak:** `data.rpy` mendaftarkan 5 bukti (`c02_jejak_rapi`, `c02_ketukan_kaca`, `c02_cerita_sesepuh`, `c02_tanah_terganggu`, `c02_jasad_pisau_catatan`), 5 lokasi, hotspot kandang/kebun, firasat, analisis 2 simpul, kronologi `C02_KRONOLOGI_ITEMS`/`C02_KRONOLOGI_KUNCI`, 4 ending (`c02_baik`, `c02_netral`, `c02_buruk`, `c02_menyerah`), dan flag `c02_*`. Babak `b0`–`b9` memanggil API inti saja (`investigasi_lokasi`, `menu:`, `kronologi`, `analisis`, `selesaikan_kasus`, `catat_kasus_menyerah`). Karakter NPC `basuki`, `ibu_sari`, `kang_rudi` ada di `characters.rpy` (tanpa sprite).
- **Gate kebun (revisi dari spec):** kebun terbuka bila `semua_bukti_lokasi("c02_rumah_sesepuh")`. Syarat `hasil_analisis["c02"] == "benar"` dipindah ke hotspot `lubang_gali`, karena kombinasi `benar` memakai `c02_tanah_terganggu` dari kebun (gate lama = deadlock). Pemain menganalisis `c02_cerita_sesepuh` + `c02_tanah_terganggu` di papan, lalu `lubang_gali` muncul. Debrief kronologi + analisis + penyelesaian berjalan di balai setelah `c02_kebun_selesai`.
- **Tanpa soft-lock:** rumah warga dan rumah sesepuh boleh dikunjungi ulang sampai buktinya didapat. Rumah sesepuh terbuka setelah `c02_rumah_warga_selesai`; rumah warga menyimpan bukti `c02_ketukan_kaca` sampai opsi metodis dipilih.
- **Branch choice berulang (revisi 2026-12-20):** rumah warga (`b3_rumah_warga`) dan rumah sesepuh (`b4_rumah_sesepuh`) memakai tiga babak keputusan (`menu:` bercaption) seperti lantai atas kasus 1. Tiap babak menawarkan empat opsi tanpa label: satu metodis (`tambah_rasionalitas(RASIO_KEPUTUSAN_BENAR)`) dan tiga terburu-buru (`tambah_rasionalitas(-RASIO_KEPUTUSAN_SALAH)` dan `tambah_ketakutan(TAKUT_BRANCH)`), dengan posisi opsi metodis diacak per babak. Opsi metodis babak kedua ("detail ketukan" / "perbedaan kuyang asli dan kejadian ini") memberi bukti lokasi; bila terlewat, pemain mengulang wawancara saat kembali. Semua teks pemain kasus 2 dirapikan diksinya dan bebas em-dash.
- **Alur otomatis kasus:** `label start` memakai `kasus_berikutnya()` (`core/endings.rpy`): kasus pertama yang belum punya ending penyelesaian (bukan `_menyerah`) langsung dijalankan (`start_c01`/`start_c02`); bila semua selesai, `screen pilih_kasus` tampil. `screen_papan` menampilkan judul dan kode kasus dari satu tabel (`c01`/`c02`).
- **Audio:** dibuat sendiri (Ogg Vorbis mono 22.050 Hz, sintesis Python, tercatat di `assets-src/ASET-SUMBER.md`). Ambient per lokasi: `amb_malam_kampung.ogg` (kandang), `amb_rumah_malam.ogg` (rumah warga, versi dalam rumah), `amb_kebun_malam.ogg` (kebun). SFX: `sfx_ketukan_kaca.ogg` (saat opsi metodis rumah warga dipilih), `sfx_gali_tanah.ogg` (saat menggali), `sfx_pintu_ketuk.ogg` (ketuk pintu rumah warga/sesepuh). Semua lewat `mulai_dengung()`/`putar_suara()` di `core/fx.rpy`; ambient berhenti saat kembali ke papan lewat `hentikan_dengung()`.
- **Bahasa:** para warlok (Basuki, Ibu Sari, Kang Rudi) memakai basa Sunda lemes (wengi, henteu, parantos, abdi, kedah, terang, sanes, sareng, tiasa, ngartos, sumping); Zayn, Lily, Koordinator, narasi, dan firasat Lily tetap bahasa Indonesia.
- **Aset gambar:** latar kasus 2 (`bg_c02_*`) dan sprite NPC belum ada. Adegan memakai `Solid` token dan NPC tampil sebagai dialog karakter. Status ini tercatat di `MILESTONES.md` M10.
- **Komposisi sprite & penyelesaian:** adegan tanpa NPC (kandang `b2`, kebun `b5`, debrief analisis `b6`) memakai pola dua orang D-55/D-56 — Zayn di `spr_zayn_kanan`, Lily di `spr_lily_kiri`, non-pembicara memakai varian `_pudar`. Adegan yang menghadirkan NPC (briefing `b1` dengan Basuki, rumah Ibu Sari `b3`, rumah Kang Rudi `b4`, penyelesaian `b7` dengan Basuki/warga) tetap memakai pola NPC D-55: hanya pembicara IHM yang tampil bergantian di slot kanan (`spr_zayn_kanan`/`spr_lily_kanan`), NPC di kiri (sprite NPC belum ada). Jasad sudah digali di `c02_kebun_gali`, jadi menu `c02_b7_penyelesaian` tidak lagi menawarkan "Gali kuburan": pilihannya "Serahkan jasad untuk dikuburkan layak" (`pemakaman`), "Serahkan ke Basuki dan polisi" (`pengusiran`), dan "Tutup kasus" (`tutup`).
- **Verifikasi:** `lint` Ren'Py 8.5.3 bersih (0 error/warning) dan `tools/gen_tokens.py --check` OK. Jalur main lengkap belum diuji di Launcher/HP.

## 8. Aturan Sistem

### 8.1 Rollback dan penalti meteran

Ren'Py memungkinkan pemain membatalkan keputusan lewat rollback. Itu bisa menghapus penalti rasionalitas. Aturan berikut mengukuhkan keputusan A8 di bagian 2 (bukan Usulan):

- Setelah penalti diterapkan, panggil `renpy.block_rollback()` agar pemain tidak bisa mundur melewati titik itu.
- Rollback tetap bebas di dialog biasa.
- Save/load tetap bebas. Pemain yang memuat save lama memang memilih mengulang; itu bukan hal yang perlu dicegah.

### 8.2 Ukuran "terlalu lama menyelidiki TKP"

Diukur dengan **jumlah aksi investigasi** (`aksi_di_lokasi`), bukan waktu nyata. Alasannya: adil bagi pemain yang membaca pelan, deterministik untuk dites, dan tidak terpengaruh performa browser.

### 8.3 Ambang dan efek

`cek_ambang()` dipanggil setelah perubahan meteran:

| Kondisi | Efek (angka di `tuning.rpy`, aturan ditetapkan di `PRD.md` §15.2) |
|---|---|
| `rasionalitas <= RASIO_AMBANG_RENDAH` | Saat ambang tercapai: blackout sesaat (`tampil_blackout()`). Konten membaca `status_rasio` untuk dialog status. `opsi_analisis()` menyembunyikan opsi bertanda `~` saat status bukan `normal`, tetapi belum dipakai di kasus 1 |
| `ketakutan >= TAKUT_AMBANG_TINGGI` | Saat ambang tercapai: lampu berkedip (`kedip_lampu()`). Firasat memakai `teks_samar` bila konten menyediakannya. Konten membaca `status_takut` untuk dialog status |
| `rasionalitas == 0` atau `ketakutan == maks` | `tentukan_ending()` memprioritaskan ending buruk dengan alasan `meter`; overlay `fx_reaktif` rutin menyala |

### 8.4 UI meteran

- Dua bar, **tanpa label nama dan tanpa ikon karakter**, dibedakan **hanya lewat warna** (nilai warna di `design-token.json`).
- Posisi tetap di layar (rasionalitas selalu di satu sisi, ketakutan di sisi lain) agar tetap terbaca bagi pemain buta warna.
- Implementasi dengan `MeterBar` (subclass `BarValue` hanya-baca, `adjustable=False`) di `ui/screen_meters.rpy`, bukan `FieldValue`: `FieldValue` bisa diseret pemain dan menulis nilai meteran tanpa lewat `Meter.ubah()`/`cek_ambang()`. Arah isi berlawanan (rasionalitas dari kanan, ketakutan dari kiri) sebagai pembeda selain warna. Satu bar tidak perlu teks.

### 8.5 Audio

- Channel kustom untuk dengung listrik:

```renpy
init python:
    renpy.music.register_channel("ambient", mixer="sfx", loop=True)
```

- Volume terpisah: musik, SFX (termasuk ambient).
- Format audio dipilih yang ringan untuk web (Usulan: Opus atau Ogg).

## 9. Token Desain

- `design-token.json` adalah sumber kebenaran untuk warna, tipografi, jarak, dan ukuran target sentuh.
- `tools/gen_tokens.py` membaca JSON dan menghasilkan `game/ui/tokens.rpy` (konstanta Ren'Py untuk dipakai di screen dan style).
- File `tokens.rpy` **tidak diedit manual**; ubah JSON lalu jalankan generator.
- Generator hanya dijalankan saat development; build web tidak membutuhkannya.

## 10. Pipeline Aset

1. **Sumber mentah** (hasil generatif, varian, file kerja) disimpan di `assets-src/`, **di luar `game/`**, supaya tidak ikut build.
2. Kurasi dan edit manual (pencahayaan, tipografi antarmuka, pembersihan artefak) dilakukan di luar engine.
3. Hasil akhir diekspor ke **WebP**, ukuran akhir, ke `game/images/`.
4. Setiap aset generatif dicatat sumber dan versinya di repositori (kebijakan rinci di `GOVERNANCE.md`).
5. Cek bobot build secara berkala dan jaga tetap ringan.

## 11. Build, Uji, dan Rilis

### 11.1 Alur build web

1. Di Launcher, pilih **Web (Beta)** (bukan *Build Distributions*).
2. Jalankan **Build and Open in Browser** untuk uji cepat.
3. Untuk rilis: **Build Web Application**, lalu unggah `web.zip` ke itch.io dengan tipe proyek HTML.
4. Jika host menolak `game.zip`, dokumentasi menyarankan mengganti nama menjadi `game.data` dan menyesuaikan `index.html`.

### 11.2 Pengujian

| Jenis | Cara |
|---|---|
| Lint | Jalankan Ren'Py lint secara rutin |
| Uji logika mesin | **Dihapus 2026-12-07 atas permintaan pemilik** (game rampung): berkas `core/uji_*.rpy` beserta kerangka `uji_kerangka.rpy`, registry `UJI_MILESTONE`, dan label `uji_semua` tidak ada lagi di repo. Riwayat pengujian per milestone tetap tersimpan di git log dan tercatat sebagai riwayat di `MILESTONES.md`. Pengujian kini manual: jalur lengkap menuju 3 ending di Launcher/HP |
| Verifikasi cepat saat mengubah kode | `lint` (bukti dari `log.txt`, bukan status keluar) lalu jalankan jalur yang diubah secara manual di Launcher |
| Debug | Konsol dev (Shift+O). Menu debug §11.3 masih usulan dan belum ada di kode |
| Jalur lengkap | Selesaikan kasus 1 menuju masing-masing dari 3 ending |
| Meteran | Uji ambang dan pemicu ending buruk |
| Rollback | Pastikan penalti tidak bisa dihindari lewat rollback |
| Save/load | Simpan dan muat di tengah layar investigasi |
| Perangkat | Chrome desktop, Firefox, dan setidaknya satu browser HP |
| Playtest | Halaman itch.io privat atau terbatas password untuk penguji luar |

### 11.3 Debug tools (Usulan)

Menu debug (hanya developer) untuk: loncat ke babak, beri semua bukti, set nilai meteran, picu ending tertentu.

## 12. Risiko Teknis

| Risiko | Mitigasi |
|---|---|
| Build web (Beta) bermasalah di browser tertentu atau HP | Uji sejak awal; siapkan fallback build desktop untuk penguji |
| Glitch gambar karena tanpa preload di latar | Matikan progressive download untuk gambar; kompres aset |
| Batas jumlah file di itch.io | Gunakan `web.zip` hasil Build Web Application |
| Hotspot sulit disentuh di HP | Area sentuh besar; uji di layar kecil |
| Save di browser hilang | Beri tahu pemain di halaman itch.io |
| Tuning meteran terasa tidak adil | Semua angka di `tuning.rpy`; iterasi lewat playtest |
| Perubahan struktur `BUKTI`/`HOTSPOT` merusak save lama | Jangan ubah ID yang sudah dirilis; tambah, jangan ganti nama |

## 13. Pertanyaan Teknis Terbuka

1. ~~Versi Ren'Py pasti yang dikunci untuk proyek.~~ → **Selesai (M0.1, 2026-11-30): dikunci di 8.5.3**, dicatat sebagai keputusan A9. Proyek sudah di-lint dengan SDK 8.5.3 (`log.txt` mencatat build 8.5.3.26051504).
2. Apakah data kasus tetap di file `.rpy` (Usulan) atau dipindah ke JSON.
3. Format audio final untuk build web (sumber audio sudah diputuskan di PRD bagian 15: efek/ambient dibuat sendiri, musik bebas lisensi).
4. Perlu tidaknya build desktop paralel untuk penguji.
5. Tampilan layar sentuh: apakah memakai varian layar khusus atau satu layout adaptif.

## 14. Dokumen Terkait

Dokumen di `docs/` dirujuk dengan nama pendek; `PRODUCT.md`, `design-token.json`, dan `LICENSE` berada di **akar repositori**.

- `PRD.md` — kebutuhan produk
- `AGENTS.md` — panduan untuk agen/asisten AI
- `GOVERNANCE.md` — tata kelola proyek
- `MILESTONES.md` — tahapan dan target
- `DESIGN.md` — sistem desain dan token tampilan; turunan dari `design-token.json`, bukan sumber keputusan
- `PRODUCT.md` — ringkasan produk untuk pembaca luar (akar repositori)
- `design-token.json` — token desain UI (akar repositori)
- `LICENSE` — lisensi kode, GNU GPL v3 (akar repositori)

## 15. Riwayat Revisi

| Versi | Tanggal | Catatan |
|---|---|---|
| 0.44 | 2026-12-20 | **Branch choice kasus 2 diperpanjang + poles diksi.** `c02_b3_rumah_warga` dan `c02_b4_rumah_sesepuh` kini masing-masing memakai tiga babak keputusan ala lantai atas kasus 1: empat opsi per babak (1 metodis +RASIO_KEPUTUSAN_BENAR, 3 terburu-buru -RASIO_KEPUTUSAN_SALAH dan +TAKUT_BRANCH), posisi metodis diacak (b3: ke-3/1/4; b4: ke-2/4/1), bukti lokasi tetap diberikan opsi metodis babak kedua, dan wawancara bisa diulang bila bukti belum didapat (tanpa soft-lock). Seluruh teks pemain kasus 2 (`b0`-`b9`, `data.rpy`) dirapikan diksinya dan em-dash dihapus; ringkasan ending `c02_baik`/`c02_netral` diperbaiki (termasuk "pelaku ditangkap polisi"). ID bukti, hotspot, flag, dan ending tidak berubah. |
| 0.43 | 2026-12-20 | **Koreksi komposisi sprite kasus 2 setelah playtest.** Pola dua orang (Zayn kanan, Lily kiri) hanya untuk adegan tanpa NPC: `b2_kandang`, `b5_kebun`, `b6_analisis`. Adegan ber-NPC (`b1_briefing` dengan Basuki, `b3_rumah_warga` dengan Ibu Sari, `b4_rumah_sesepuh` dengan Kang Rudi, `b7_penyelesaian` dengan Basuki/warga) dikembalikan ke pola NPC D-55: satu `pembicara` IHM bergantian di slot kanan, NPC di kiri. Perubahan kontinuitas kuburan di `b7` tetap. |
| 0.42 | 2026-12-20 | **Kontinuitas kuburan kasus 2.** Menu `c02_b7_penyelesaian` tidak lagi meminta "Gali kuburan" padahal jasad sudah digali di `c02_kebun_gali`: opsi `pemakaman` menjadi "Serahkan jasad untuk dikuburkan layak", opsi `pengusiran` menjadi "Serahkan ke Basuki dan polisi", dan dialog/ringkasan `c02_netral` diselaraskan. ID `cara` dan ID ending tidak berubah. |
| 0.41 | 2026-12-20 | **Kronologi tidak overflow untuk banyak kartu.** `screen kronologi` memilih kisi dari jumlah item: <=3 item tetap satu baris kartu 568x320 (kasus 1); >3 item memakai kisi 4 kolom x 2 baris dengan kartu 426x200 dan slot 426x72 (kasus 2, 8 item), sehingga seluruh kartu dan slot muat dalam lembar 1920x1080. Diverifikasi lewat testcase + screenshot Ren'Py untuk kasus 2 (kosong dan terisi) serta kasus 1. |
| 0.40 | 2026-12-20 | **Papan per kasus + gerbang "selesaikan dulu".** `def_lokasi` mendapat argumen opsional `kasus` (default awalan id) dan `selesai`; `daftar_lokasi(kasus)` dan `papan_navigasi(kasus)` hanya memuat/menerima lokasi kasus itu, jadi `c01_lobi` tidak lagi bocor ke papan kasus 2. `lokasi_aktif(kasus)` menandai satu area terbuka pertama yang belum tuntas; `screen papan` menampilkan status "SELESAIKAN DULU"/"SELESAI" dan petunjuk tindak lanjut. Kasus 2: `c02_balai` tidak lagi didaftarkan sebagai area (briefing/debrief menjadi bagian cerita), area 1 = Kandang Ternak, gerbang Rumah Sesepuh memakai `semua_bukti_lokasi("c02_rumah_warga")`, dan semua hotspot Kebun (termasuk `lubang_gali`) langsung terbuka. **Alur debrief:** `def_debrief(kasus, label)` mendaftarkan debrief; saat semua area tuntas, Analisis di papan yang menyimpulkan `"benar"` langsung memanggil `c02_b6_analisis` (kronologi lalu penyelesaian) tanpa mengulang layar analisis. Kronologi yang ditunda kembali ke papan dan dapat dipicu lagi lewat Analisis. Tabel API §7.10 diperbarui. |
| 0.39 | 2026-12-19 | Bahasa kasus 2 diselaraskan ulang: hanya warlok (Basuki, Ibu Sari, Kang Rudi) yang memakai basa Sunda lemes; Zayn, Lily, Koordinator, narasi, dan firasat Lily tetap bahasa Indonesia. Kata "malam" dalam kalimat Sunda diganti "wengi". |
| 0.38 | 2026-12-19 | Kasus 2 diimplementasikan (§7.13): pohon §4 memuat `case02/`, `screen_arsip_tugas.rpy`, `screen_pilih_kasus.rpy`; gate kebun direvisi agar tidak deadlock; alur otomatis kasus + pilih kasus; audio kasus 2 (3 ambient per lokasi, 3 SFX) buatan sendiri; bahasa Sunda memakai basa lemes. Latar/sprite kasus 2 masih kosong (`Solid`, NPC tanpa sprite). |
| 0.37 | 2026-12-18 | Sinkronisasi dokumen dengan kode: §8.3 tabel ambang diselaraskan dengan perilaku nyata (`tampil_blackout()`, `kedip_lampu()`, `teks_samar`, prioritas ending buruk alasan `meter`; `opsi_analisis()` belum dipakai di kasus 1); §8.4 `FieldValue` diganti `MeterBar`; §11.2 baris debug tidak lagi menyebut menu debug yang belum ada; header merujuk `PRD.md` v0.9. |
| 0.36 | 2026-12-08 | **Pelat nama kembali jadi tab TERTUTUP - keputusan final pemilik atas rev 0.35 (2026-12-08: "tab tertutup biasa sih. jadi bentuknya persegi panjang utuh tanpa ada rusuk/garis yang terpotong").** Rev 0.35 sudah memindahkan pelat ke atas garis kotak, tetapi sisi atasnya sengaja dibiarkan terbuka; pemilik menilai bentuk itu tetap terbaca sebagai rusuk terpotong. (1) **Perubahan:** padding `namebox` kembali simetris di empat sisi (`NAMEPLATE_GARIS_TEPI` di atas, kiri, kanan, bawah), jadi pelat kini persegi panjang utuh dengan garis penuh di keempat sisi seperti tab arsip. `yanchor 1.0` + `ypos 0` tetap: tepi bawah pelat berimpit dengan garis atas kotak dialog, sehingga pelat duduk di atas kotak, bukan menggantung di bawahnya. (2) **Ketebalan garis 2px -> 3px.** Diukur pada matriks piksel tangkapan 775x435 (skala 0,40) dan 600x337 (skala 0,31): pita 2px kadang jatuh ke fase pembulatan yang menyusut ke 0-1 px dan sisi atas sempat tidak terlihat, sedangkan pita 3px selalu menyisakan minimal satu baris piksel di semua ukuran uji. `DIALOG_GARIS_TEPI` kotak dialog tetap 2px (tidak diubah). (3) **Yang tidak berubah:** `namebox_isi` (`SURFACE_ELEVATED` + padding 8px), warna garis `INK__400`, posisi horizontal `gui.name_xpos` 360, tinggi kotak dialog. Satu perubahan gaya global: berlaku untuk semua pembicara di semua adegan. (4) **Verifikasi:** `renpy test` sementara (dihapus sesudahnya) menangkap Zayn, Lily, Koordinator, Suhendra pada 1184x666, 775x435, dan 600x337, plus adegan prolog `c01_b0_penugasan` (Koordinator menugaskan Zayn dan Lily) pada 775x435. Keempat sisi garis terbaca di semua skala, tidak ada garis ganda, dan pelat tidak menutupi teks dialog. `lint` bersih, tanpa `errors.txt`. |
| 0.35 | 2026-12-08 | **Pelat nama duduk di ATAS garis kotak dialog - "terbalik" akhirnya selesai (laporan pemilik 2026-12-08: "kotak tag namanya masih terbalik, seharusnya yang ada garisnya yang di bawah").** (1) **Sebabnya bukan padding lagi:** rev 0.33 sudah menghapus pita garis di sisi atas pelat, tetapi pelat masih menempel dari ATAS kotak dialog (`ypos 0`, tanpa anchor). Tepi atas pelat karena itu persis berimpit dengan garis atas kotak dialog, sehingga yang terlihat tetap garis di ATAS pelat dan pelat terbaca sebagai kotak yang menggantung di bawah garis - persis cacat yang dilaporkan, dan terjadi pada keempat nama karena ini gaya global `style namebox`, bukan susunan per-nama. (2) **Perbaikan:** `style namebox` diberi `yanchor 1.0` (dengan `ypos gui.name_ypos` = 0). Tepi BAWAH pelat kini jatuh di tepi atas isi kotak, jadi pelat duduk di atas garis kotak: sisi bawahnya berimpit dengan garis atas kotak dialog (pita garis pelat 2px menutupi pita kotak yang sama, jadi tetap satu garis), sedangkan sisi atasnya benar-benar terbuka. Kiri/kanan/bawah tetap bergaris 2px, sisi atas tanpa pita - sama dengan keputusan rev 0.33, sekarang benar-benar terlihat. (3) **Yang tidak berubah:** `namebox_isi` (`SURFACE_ELEVATED` + padding 8px), `NAMEPLATE_GARIS_TEPI` 2px, `INK__400` sebagai warna garis, posisi horizontal (`gui.name_xpos` 360). Tidak ada perbaikan per-karakter: satu perubahan gaya berlaku untuk semua pembicara di semua adegan. (4) **Verifikasi:** `renpy test` sementara (dihapus sesudahnya) menangkap keempat nama - Zayn, Lily, Koordinator, Suhendra - pada 1184x666 (skala 0,62) dan 775x435 (skala 0,40): semuanya tanpa garis atas, garis kiri/kanan turun ke garis kotak, dan tidak ada garis ganda. Latar uji `INK__800` (`#1E2128`) sengaja dipakai karena sama dengan isi pelat (1.00:1) - kalau pelat masih menyisakan pita garis di atas, pita itu akan terlihat jelas di latar ini. `lint` bersih, tanpa `errors.txt`. (5) **Konsekuensi tata letak:** pelat kini menempati area di atas kotak dialog (sekitar 50px pada 1920x1080), bukan di dalam kotak. Kotak dialog dan teks dialog tidak bergeser. |
| 0.34 | 2026-12-08 | **Jalur menghentikan kasus lewat ponsel (permintaan pemilik).** Ponsel di papan tidak lagi membuka riwayat pesan: `PAPAN_PESAN` (nilai kawat rilis dipertahankan) sekarang membuka `screen konfirmasi_menyerah`, lalu memanggil label kasus yang didaftarkan lewat `def_menyerah(kasus, label)` (`MENYERAH` di `core/navigation.rpy`, pola `def_lokasi`). Konfirmasi wajib karena ponsel adalah tombol besar di layar sentuh. Konten baru `cases/case01/b8_menyerah.rpy`: percakapan telepon layar hitam tanpa sprite (pola `b7`) + pembungkus `c01_b8_menyerah` yang mencatat ending baru `c01_menyerah` lewat `catat_kasus_menyerah(kasus)` (`core/endings.rpy`; memblokir rollback) lalu `renpy.full_restart()`. **Tidak** ada `screen laporan`, laporan kasus berhasil, atau pencairan bayaran — pengecualian sadar terhadap PRD §7.6 yang dicatat di sana. `screen pesan` tidak lagi punya pemanggil, tetapi `riwayat_pesan` tetap dipakai prolog/indikator panggilan. Tabel API §7.10, pohon §4, dan §7.11/§7.12 diperbarui. `lint` bersih; uji jalur nyata dilakukan lewat Launcher/HP (tanpa berkas uji baru). |
| 0.33 | 2026-12-07 | **Pelat nama jadi tab bersisi atas terbuka (lanjutan laporan pemilik atas rev 0.32).** Setelah garis ditebalkan, pemilik melihat cacat bergeser: persegi pelat kini tampak "terbalik" - bergaris atas/kiri/kanan, tanpa garis bawah - dan terjadi pada keempat nama. Permintaannya jelas: sisi yang tanpa garis harus di ATAS. (1) **Diagnosis mekanisnya:** garis pelat digambar sebagai pita warna di belakang kertas, dan tiap pita adalah persegi terpisah yang disnap ke piksel perangkat. Pada skala 0,31 (jendela 600x337) pita bawah 2px menyusut ke 0 piksel dan hilang sama sekali (diukur per baris: kertas y251-265, lalu langsung latar y266 - tidak ada baris garis), sedangkan pita kiri/kanan selamat karena fase pembulatannya berbeda. Jadi ketebalan tetap bukan jaminan. (2) **Perbaikan yang dipakai:** padding `namebox` dibuat asimetris `(NAMEPLATE_GARIS_TEPI, 0, NAMEPLATE_GARIS_TEPI, NAMEPLATE_GARIS_TEPI)` - sisi atas tanpa pita, sehingga kertas pelat menempel langsung pada garis atas kotak dialog dan pelat membaca sebagai tab arsip, bukan kotak mengambang. Kiri, kanan, dan bawah tetap bergaris 2px. Teks kini berjarak 8px dari garis atas (dulu 10px); pelat 2px lebih pendek. (3) **Dua pendekatan lain dicoba dan dibuang:** (a) membangun pelat dari frame saudara kandung (kiri/isi/kanan lalu garis bawah) - `yfill` di dalam hbox membuat kotak pelat meledak setinggi kotak dialog (terlihat di tangkapan: garis samping memanjang sampai bawah layar); (b) `add Solid(...) yfill True` ditolak parser `add` ("not a keyword argument or valid child of the add statement"). (4) **Verifikasi:** jendela 775x435 (skala 0,40, ukuran bawaan di mesin ini) dan 1184x666 (0,62) untuk Zayn, Koordinator, Suhendra, Lily - semuanya tab terbuka dengan tiga garis lengkap; ditambah uji jalur nyata (peringatan -> MULAI BARU -> dialog Zayn di b0) yang menampilkan pelat yang sama; `lint` bersih, tanpa `errors.txt`. (5) **Batas yang diketahui:** di bawah skala ~0,35 sebuah garis 2px masih bisa dibulatkan hilang seluruhnya - kelas yang sama dengan garis kotak dialog, dan solusinya memperbesar jendela, bukan menambah ketebalan tanpa batas. |
| 0.32 | 2026-12-07 | **Pelat nama "L" (laporan pemilik: pelat Zayn/Koordinator/Suhendra hanya bergaris sebagian, pelat Lily rapi) - penyebabnya ketebalan garis, bukan susunan frame.** Cacat ini berhasil direproduksi dan diukur, bukan ditebak: `renpy test` kini dipakai dengan pernyataan `screenshot` (berkas uji sementara, dihapus sesudahnya), dan tangkapan 775x435 (skala 0,40 dari 1920x1080) menunjukkan "Lily" bergaris penuh sedangkan "Suhendra" kehilangan garis kanan - sama dengan gambar pemilik. (1) **Tiga hipotesis diuji dan gugur.** (a) Bingkai luar menghitung lebar dari frame dalam: susunan dibalik (frame pembungkus di luar, `window` di dalam) menghasilkan tangkapan yang **byte-identik** dengan versi lama - keduanya memang geometri yang sama (padding 1+8 vs 8+1), jadi bukan penyebab; perubahan itu dibatalkan. (b) `xfill`/`yfill` pada frame isi: pelat justru meledak selebar kotak dialog - dibatalkan. (c) Nama tertentu salah: keempat nama memakai `Character` yang sama. (2) **Penyebab sebenarnya:** Ren'Py membuat permukaan 1920x1080 lalu menyusutkannya ke ukuran jendela. Garis 1px menyusut di bawah satu piksel perangkat, dan tepi isi pelat yang pembulatan tata letaknya naik satu piksel menutup sisa garis itu. Karena lebar nama menentukan di mana tepi itu jatuh, cacatnya hanya muncul pada sebagian nama - persis pola yang dilaporkan. (3) **Perbaikan:** `NAMEPLATE_GARIS_TEPI` 1 -> 2 (sama dengan `DIALOG_GARIS_TEPI`), sehingga selalu tersisa minimal 1px yang tidak bisa tertutup. Diuji ulang pada dua skala: 775x435 (skala 0,40) dan 1184x666 (skala 0,62) untuk keempat nama - garis kiri, kanan, dan bawah lengkap; garis atas menyatu dengan garis atas kotak dialog seperti sebelumnya; `lint` bersih, tanpa `errors.txt`. Sisa inset pelat bertambah 1px (total 10px, bukan 9px) - bukan perubahan rancangan. Catatan metode: `screenshot "nama.png"` di testsuite menulis ke `tests/screenshots/`; `crop` pada pernyataan itu memakai koordinat permukaan penuh sehingga mudah keluar batas - memotong di luar Ren'Py (System.Drawing) lebih aman. |
| 0.31 | 2026-12-07 | **Menu permainan: temuan terakhir DIBATALKAN, dan sapuan ditutup dengan uji asap jalur nyata.** (1) Butir "`style button` di dalam `style frame` menu permainan = 1.00:1" ternyata **bukan** bug, sama seperti `quick_button` (rev 0.30). Yang dipakai menu permainan bukan `style button`: navigasi memakai `navigation_button` (isi `COMPONENT_BUTTON_BG` `#D97706` dengan teks `#0B0C0E`, hover `#FCD34D` - kontras tinggi, bukan bidang tak terlihat), dan konfirmasi memakai `confirm_button` (token yang sama). Tombol yang benar-benar memakai bidang `SURFACE` di atas `game_menu_outer_frame` `SURFACE` (1.00:1) adalah `page_button`, `radio_button`, `check_button`, dan `help_button` - dan di keempatnya bidang itu **bukan** satu-satunya penanda: teks diam `MUTED_FOREGROUND` 5.81:1 dan teks hover mewarisi `gui.hover_color` `PRIMARY` 5.82:1, jadi sorotan terbaca; untuk `radio_button`/`check_button` keadaan terpilih ditandai `gui/button/radio_selected_foreground.png` dan `check_selected_foreground.png` (dot/centang `#CC6600`, terukur 4.83:1 lawan `SURFACE`). Menambahkan bidang yang terlihat justru akan menjatuhkan teks hover amber ke 2.87:1 di atas `INK__600`. Selain itu **tidak ada satu pun `sensitive` di `screens.rpy`**, jadi tidak ada tombol mati yang tampak hidup di menu permainan - kelas cacat yang memicu rev 0.28 tidak ada di sini. Tidak ada perubahan kode; mengubahnya berarti membungkus sekitar 30 pemanggilan `textbutton` di preferensi/simpan/muat/bantuan dengan pola garis, tanpa kemungkinan verifikasi visual. Satu-satunya hal yang belum ideal adalah warna `#CC6600` pada aset dot tersebut (nilai lama, bukan token) - itu menunggu aset M10, bukan tambalan gaya. (2) **Uji asap jalur nyata** (bukan layar terisolasi): peringatan konten -> klik "Saya Mengerti & Lanjutkan" -> menu utama -> "MULAI BARU" -> narasi "Jakarta, 2023." lalu "Ponsel di meja bergetar..." lalu dialog Zayn "Hotel di Jakarta Barat..." - semuanya tergambar di layar say dengan garis tepi kotak dialog dan pelat nama baru, tanpa `errors.txt`; testcase PASSED, `lint` bersih. Sapuan "kotak hilang" dari rev 0.25 sampai 0.31 selesai: 5 perbaikan (kotak dialog + pelat nama, indikator telepon, slot analisis, tombol bukti, kartu kronologi, slot + panel basement) dan 2 temuan dibatalkan dengan angka (`quick_button`, menu permainan). |\n| 0.30 | 2026-12-07 | **Layar basement + satu cacat tambalan sendiri, dan satu temuan yang dibatalkan.** (1) `bawah_slot` - bidang slot urutan `SURFACE` `#14161A` di atas latar layar `BACKGROUND` `#0B0C0E` hanya 1.08:1, jadi slot tidak terbaca sebagai bidang padahal jumlah slot itulah yang memberi tahu berapa panel harus disusun; sekarang dibungkus `bawah_slot_garis` (`INK__600` `#434856` 2px, 2.14:1) dan teksnya diberi `yalign 0.5` supaya duduk di tengah slot 56px. (2) `bawah_panel_tombol` - `hover_background` `SURFACE_ELEVATED` hanya 1.12:1 di atas bidang diam padahal satu klik langsung menambah panel ke urutan putus; keadaan sekarang dibawa garis (`INK__600` diam 2.14:1, `INK__400` kursor 5.81:1), isi pindah ke `bawah_panel_isi` (`SURFACE`, teks `#D1D5DE` tidak pernah di atas warna terang), `ysize` -> `yminimum`. (3) **Cacat pada tambalan rev 0.27:** `analisis_bukti_isi` memakai padding vertikal 8px sementara tombolnya `yminimum` 48px, sehingga isi satu baris lebih pendek dari tombol dan lapis garis menyisakan **pita warna garis di bawah isi**; padding vertikal dinaikkan ke 12px (isi sekitar 52px, selalu lebih tinggi dari ambang sentuh 48px). Pola yang sama dipakai untuk `bawah_panel_isi` supaya tidak mengulanginya. (4) **`quick_button` DIBATALKAN sebagai temuan** (semula diperkirakan 1.00:1 lawan kotak dialog = bidang tak terlihat): umpan balik hover di sana **bukan** dari bidang melainkan dari warna teks - `quick_button_text` hanya mendefinisikan `idle_color` (`MUTED_FOREGROUND` `#8B92A3`, 5.81:1), `hover_color` diwarisi dari `style button_text` = `gui.hover_color` `PRIMARY` `#D97706` (5.82:1), jadi sorotan sudah terbaca. Menambahkan bidang yang terlihat justru **merusak** keterbacaan: amber `#D97706` di atas `INK__600` `#434856` hanya 2.87:1. Tidak ada perubahan, dan tidak akan diubah tanpa mengganti warna teks hover lebih dulu. Diverifikasi headless: `ruang_bawah_denah` lalu `ruang_bawah_listrik` dengan tiga panel diklik satu per satu (slot kosong -> terisi, `Periksa urutan` mati -> hidup) lalu `Keluar`; testcase PASSED, tanpa `errors.txt`; `lint` bersih. **Sisa terakhir:** `button` bawaan di menu permainan (`SURFACE` di atas `frame` `SURFACE` = 1.00:1) - sengaja belum disentuh karena `style button` dipakai banyak layar lain dan `frame` menu permainan berbagi warna yang sama; perlu keputusan desain, bukan tambalan gaya. |\n| 0.29 | 2026-12-07 | **Kartu kronologi (`kronologi_card`) - bingkai yang tidak pernah berbicara.** Teka-teki ini seluruh interaksinya mengklik kartu berurutan, tetapi bingkai 2px kartu duduk di **luar** tombol (frame pembungkus di `screen kronologi`), jadi warnanya tidak mungkin ikut keadaan tombol: hover hanya menggeser isi kertas `PAPER_ELEVATED` `#F7F3EA` -> `PAPER` `#EFE8D8` = **1.10:1** (tak terasa), dan kartu yang sudah dipakai (`sensitive item["id"] not in kronologi_urutan`) memakai `insensitive_background` yang **sama persis** dengan kartu yang masih bisa diklik - satu-satunya petunjuk "sudah dipakai" adalah lencana nomor urut. Perbaikan: kepemilikan bingkai dipindah ke tombolnya (`kronologi_card` = lapis luar bergaris, isi pindah ke `kronologi_card_kertas`), pola lapis-luar-garis yang sama dengan `dialog_garis` (rev 0.25) dan `analisis_slot_tombol` (rev 0.26). Keadaan: bisa dipakai `PAPER_BORDER` `#C4B79B` (1.62:1 lawan kertas layar), kena kursor `AMBER__700` `#92400E` (**5.81:1**, aksen "kartu ini bisa diambil"), sudah dipakai `PAPER` `#EFE8D8` (menyatu dengan layar, kartu turun rata). Isi kartu sengaja tetap `PAPER_ELEVATED` di semua keadaan supaya warna teks tidak berubah keterbacaannya saat disorot/dipakai (judul amber 6.40:1, isi ink600 8.24:1). Geometri dijaga identik: tombol 360x180 dengan padding 2 + kertas 356x176 padding (14,12) = angka bingkai pembungkus yang lama, jadi posisi kartu tidak bergeser. Diverifikasi headless: `screen kronologi` ditampilkan dua kali dengan data uji tiga kartu - sekali dengan satu kartu sudah dipakai (keadaan mati + lencana nomor) dan sekali kosong (semua kartu bisa dipakai) - lalu `Keluar` diklik; testcase PASSED, tanpa `errors.txt`; `lint` bersih. **Sisa di layar yang sama (belum diubah):** slot "URUTAN KAMU" memakai `PAPER_ELEVATED` untuk terisi dan `PAPER` untuk kosong = 1.10:1, dan `kronologi_button` hover `PAPER_BORDER` di atas `PAPER_ELEVATED` = 1.62:1; keduanya masih dibedakan oleh teksnya ("1. Judul" vs "1. —"). |\n| 0.28 | 2026-12-07 | **`survei_tombol` - tombol yang mati tampak hidup (paling merugikan dari temuan rev 0.25).** Gaya ini dipakai **16 tempat di 9 layar** (analisis, basement, berkas, laporan, papan, pesan, survei) dan tiga di antaranya mengunci tombol dengan `sensitive`: "Simpulkan" di layar analisis (`pilihan_lengkap()`), "Periksa pintu" (`kandidat is not None`) dan "Periksa urutan" (`len(urutan) == len(panel)`) di basement. Gaya itu tidak punya `insensitive_background` maupun `insensitive_color`, jadi tombol mati tampak **persis sama** dengan tombol hidup: pemain mengklik "Simpulkan" tanpa melengkapi slot bukti, tidak terjadi apa-apa, dan tidak ada satu pun petunjuk kenapa - dead-end yang menipu, kelas yang sama dengan cacat `analisis_bukti_tombol` (rev 0.27). Perbaikan membuat keadaan mati **semantik**, bukan sekadar lebih gelap: `insensitive_background None` (bidangnya hilang, yang tersisa hanya label) + `insensitive_color MUTED_FOREGROUND` `#8B92A3` (6.28:1 lawan `BACKGROUND`, 5.81:1 lawan `SURFACE`, jadi tetap terbaca). `None` dipilih, bukan warna latar, karena tombol ini dipakai di atas adegan bergambar (`screen_survei`), latar `BACKGROUND` (analisis), dan panel basement - hanya `None` yang benar di ketiganya. `hover_background` dinaikkan dari `SURFACE_ELEVATED` (delta 1.12:1 dari bidang diam, tak terasa) ke `INK__600` `#434856` (2.03:1; warna yang sama dengan garis diam slot analisis dan tombol bukti, jadi kosakata visualnya konsisten; teks `#D1D5DE` di atasnya tetap 6.21:1). **Peringkat urgensi temuan sisa** (diukur, bukan diurutkan sembarangan): (1) butir ini - satu-satunya yang menipu pemain, blast radius terluas; (2) `bawah_panel_tombol` + `bawah_slot` (hover 1.04-1.12:1, tanpa keadaan `selected` sehingga tidak menjebak); (3) `kronologi_card` (hover `PAPER` di atas `PAPER_ELEVATED` = 1.10:1, kartu tak bereaksi saat disorot pada teka-teki klik-berurutan); (4) `quick_button` (**1.00:1** lawan kotak dialog, tampil di setiap baris dialog tetapi tombolnya selalu aktif dan teksnya terang - murni kosmetik, paling sering terlihat); (5) `button` di menu permainan (1.00:1, jarang). `bawah_pintu` **bukan** temuan: `selected_background` `PAPER` `#F7F3EA` lawan diam `SURFACE` = 16.7:1, pintu tersinari jelas. Diverifikasi headless: empat layar dalam satu jalan - `analisis("c01")` tanpa slot terisi (Simpulkan mati), `analisis("c01")` dengan semua slot terisi (Simpulkan hidup), `ruang_bawah_denah` (Periksa pintu mati), `ruang_bawah_listrik` (Periksa urutan mati, Reset/Keluar hidup) - semua tergambar, tombol tutup diklik di tiap layar; testcase PASSED, tanpa `errors.txt`; `lint` bersih. |\n| 0.27 | 2026-12-07 | **Tombol daftar bukti di layar analisis (`analisis_bukti_tombol`) diperbaiki** - lanjutan rev 0.26, permintaan pemilik. Tiga cacat pada elemen yang sama. (1) Bidang `SURFACE` di atas latar `BACKGROUND` hanya 1.08:1, jadi bidangnya tak terlihat. (2) Keadaan mati tak bisa dibedakan dari keadaan hidup: `sensitive (analisis_slot_aktif is not None)` mematikan seluruh daftar selama belum ada slot aktif, tetapi tidak ada `insensitive_background` maupun `insensitive_color`, sehingga pemain mengklik tombol yang mati tanpa satu pun petunjuk. (3) `ysize` 48px padahal judul terpanjang ("Konfirmasi ruang listrik basement", 33 karakter) membungkus jadi dua baris pada lebar isi 396px, jadi baris kedua melimpah keluar bidang. Perbaikan mengikuti pola slot: isi pindah ke `analisis_bukti_isi` (SURFACE + padding 8), **garis tepi** yang membawa keadaan - diam `INK__600` (2.14:1 lawan latar), kena kursor `INK__400` (5.81:1), mati `INK__700` (1.48:1) - teks mati memakai `MUTED_FOREGROUND` `#8B92A3` (5.81:1 lawan isi, jadi tetap terbaca; mematikan tombol tidak boleh menyembunyikan informasi), dan `ysize` diganti `yminimum`. Isi kotak sengaja tetap SURFACE di semua keadaan: kalau isinya ikut menyala saat kursor di atasnya, teks `#D1D5DE` di atas `INK__400` jatuh ke 2.12:1 dan tak terbaca. Diverifikasi headless: layar ditampilkan **dua kali** - sekali tanpa slot aktif (seluruh daftar dalam keadaan mati) dan sekali dengan slot aktif serta satu slot terisi bukti - lalu `Keluar` diklik; testcase PASSED, tanpa `errors.txt`; `lint` bersih. |
| 0.26 | 2026-12-07 | **Slot analisis (`analisis_slot_tombol`) diperbaiki** - lanjutan temuan rev 0.25, dikerjakan atas permintaan pemilik. Dua cacat pada elemen yang sama. (1) Warna: bidang slot `SURFACE` `#14161A` di atas latar analisis `BACKGROUND` `#0B0C0E` hanya 1.08:1, dan sorotan slot aktif yang lama (`SURFACE_ELEVATED` `#1E2128`) hanya **1.04:1** di atas bidang diamnya - jadi status "slot aktif" praktis tak bisa dibedakan, padahal status itulah yang menentukan ke slot mana bukti berikutnya masuk. (2) Geometri: bidang dipatok `ysize` 48px sementara isi slot selalu dua baris teks (nama slot 24px + judul bukti atau "(belum dipilih)" 24px, jarak 4px) sekitar 62px, sehingga teksnya melimpah keluar bidang. Perbaikan: status dipindah ke **garis tepi** - `analisis_slot_tombol` menjadi lapis luar bergaris (`background` `INK__600` `#434856` = 2.14:1 lawan latar, `selected_idle_background` `INK__400` `#8B92A3` = 5.81:1), isi pindah ke `analisis_slot_isi` (SURFACE + padding 8) mengikuti pola bingkai tanpa aset yang sama dengan `dialog_garis` (rev 0.25); `ysize` diganti `yminimum` supaya target sentuh 48px tetap terjaga sementara bidang tumbuh mengikuti isinya. **Temuan tambahan yang belum diubah:** `analisis_pilihan_slot` dan `analisis_slot_kosong` dipakai `screen analisis` tetapi tidak pernah didefinisikan di berkas mana pun - keduanya mewarisi `style default` (Inter, 24px, `FOREGROUND`), jadi masih terbaca tetapi tidak mengikuti token gaya teks layar analisis. Diverifikasi headless: `call screen analisis("c01")` dengan slot pertama aktif dan terisi sebuah bukti, sehingga kedua keadaan garis tergambar dalam satu render, lalu tombol `Keluar` diklik - testcase PASSED, tanpa `errors.txt`; `lint` bersih. |
| 0.25 | 2026-12-07 | **Kotak dialog "hilang" di beberapa adegan (laporan pemilik) — sebabnya warna, bukan logika.** Kotak dialog memakai permukaan `#14161A`, dan latar adegan sementara memakai nilai yang sama atau berbeda satu langkah di ramp yang sama: `b1_briefing` dan `b4_basement` `INK__900` = `#14161A` (**1.00:1, kotak tak terlihat sama sekali** - persis dua adegan yang dikeluhkan), `b0_penugasan`/`b7_penutup` `INK__950` (1.08:1), `b2_lobi`/`b2_lantai_atas`/`b3_riset`/`b6_penyelesaian` `INK__800` (1.12:1). Dua kolisi lain yang setara: pelat nama `#1E2128` di atas kotak `#14161A` (1.12:1) dan indikator telepon `#1E2128` di atas latar `INK__800` (**1.00:1**). Karena tidak ada nilai di ramp tinta yang bisa memisahkan isi permukaan dari latar hanya lewat warna isi (maksimum 1.37:1 lawan `INK__700`), permukaan itu diberi **garis tepi** dengan pola yang sudah dipakai proyek untuk bingkai tanpa aset (`peringatan_kartu_garis`: lapis luar = warna garis, lapis dalam = warna isi): `dialog_garis` + `dialog_isi` di `screens.rpy` (garis 2px), `namebox` + `namebox_isi` (garis 1px), dan `panggilan_garis` + `panggilan_frame` di `screen_pesan.rpy` (garis 1px). Garis memakai `INK__400` `#8B92A3` - 5.81:1 lawan `#14161A`, 5.17:1 lawan `#1E2128`, 6.27:1 lawan `#0B0C0E` - bukan `TOKEN_SEMANTIC_COLOR_BORDER` `#2C303A` yang hanya 1.37:1; alasan dan angkanya sama dengan keputusan `meteran_track` (D-23), dan `DIALOG_GARIS_TEPI`/`NAMEPLATE_GARIS_TEPI` ditandai sebagai angka tanpa token (seperti `PERINGATAN_GARIS_TEPI`). `style window` tetap memuat warna isi karena gaya itu juga dipakai jendela kosong buatan mesin (`show_empty_window`) dan layar `input`, yang tidak lewat `screen say`. `dialog_isi` wajib `padding (0,0,0,0)` - `style frame` mewarisi `gui.frame_borders` 6px dan tanpa ini posisi teks dialog bergeser. Diverifikasi headless: jalur `say` dengan nama, narasi tanpa nama, lalu nama lagi, plus `screen panggilan` ditampilkan - tanpa `errors.txt`; `lint` bersih. **Hasil penelusuran yang sengaja belum diubah** (semua bidang tombol `SURFACE` di atas latar `BACKGROUND`, 1.08-1.12:1, teksnya terang `#D1D5DE` sehingga tetap terbaca dan belum dikeluhkan): `analisis_slot_tombol` (delta slot terpilih hanya 1.04:1), `analisis_bukti_tombol`, `bawah_slot`, `bawah_pintu`, `bawah_panel_tombol`, `survei_tombol`, `quick_button`, `papan_buku_halaman_stat`, dan `button` bawaan yang duduk di atas `frame` menu permainan (1.00:1). Memperbaikinya butuh membungkus tiap tombol dengan frame garis (bukan satu baris gaya), jadi dipisah ke pekerjaan sendiri. |
| 0.24 | 2026-12-07 | **Tuning meteran rasionalitas (debugging pemilik):** keluhan "memilih terburu-buru tidak terasa" sebabnya bukan logika, melainkan skala — meteran mulai 100 dan bar tidak menampilkan angka, jadi `RASIO_KEPUTUSAN_SALAH = 8` hanya menggeser 8% lebar bar. Nilai diubah: **terburu-buru −25** (seperempat bar) dan **metodis +10**. Efek pada scene lantai atas (3 titik keputusan): 3× terburu-buru → 25 (`rendah`, memicu blackout + opsi analisis menyempit), 2 terburu-buru + 1 metodis → 60, 1 terburu-buru + 2 metodis → 95, 3× metodis → 100 (mentok `RASIO_MAKS`, pemulihan saat penuh tidak terlihat — bukan bug). Pemulihan sengaja lebih kecil dari penalti. Diverifikasi headless: nilai akhir 25/95/100 sesuai hitungan, tanpa `errors.txt`; `lint` bersih. Tabel konstanta §6.3 dilengkapi dua baris `RASIO_KEPUTUSAN_*`. |
| 0.23 | 2026-12-07 | **`PRD.md` §7.4 disesuaikan dengan implementasi** (keputusan pemilik, rev PRD 0.8): analisis bukti menjadi babak 4 dan basement babak 5, gerbang basement = seluruh bukti area riset + simpulan `benar`; pohon berkas §4 dan tabel pengujian §11.2 ikut diperbarui. **Seluruh berkas uji internal dihapus** atas permintaan pemilik (game rampung): `core/uji_kerangka.rpy`, `uji_m2`…`uji_m8`, `uji_kronologi`, `uji_analisis`, `uji_basement`, `uji_penyelesaian`, `uji_penutup` + `.rpyc` — tidak ada lagi `UJI_MILESTONE` maupun label `uji_semua`; tidak ada kode lain yang merujuknya (diverifikasi dengan pencarian). Pengujian sejak sini manual: `lint` + jalur yang diubah di Launcher/HP. |
| 0.22 | 2026-12-07 | Penutupan M9 (keputusan pemilik): **M9.7 `b5_analisis` ditutup sebagai "tercakup oleh papan"** — babak analisis kasus 1 tetap hidup sebagai layar (`core/navigation.rpy` `PAPAN_ANALISIS` → `ui/screen_analisis.rpy` → `def_analisis("c01")`), tanpa `cases/case01/b5_analisis.rpy`, supaya `core/navigation` tidak perlu tahu urusan kasus. **Uji runtime tiga ending lengkap** (keputusan pemilik): alur `c01_b6_penyelesaian` → `screen laporan` → `c01_b7_percakapan` dijalankan headless untuk pilihan pemakaman (`c01_baik`), pengusiran (`c01_netral`), dan tutup kasus (`c01_buruk`) — semuanya lolos tanpa `errors.txt`, sehingga kriteria "kasus bisa dimainkan sampai 3 ending" terpenuhi di tingkat runtime. |
| 0.21 | 2026-12-07 | Penutup kasus 1 (M9.9, `b7_penutup`): setelah `call screen laporan` di b6, `c01_b7_penutup` menampilkan **layar hitam tanpa sprite, hanya dialog** (Solid `INK__950`, sama seperti prolog b0) berisi percakapan telepon koordinator dengan Zayn dan Lily, mencabang pada `laporan_terakhir["ending"]`; lalu `renpy.full_restart()` → **kembali ke menu utama**. Label dipisah (`c01_b7_percakapan` isi / `c01_b7_penutup` pembungkus) agar uji tidak mengakhiri sesi. **API baru `core/comms.rpy`**: `mulai_panggilan`/`akhiri_panggilan`/`bicara_telepon` (indikator `screen panggilan` ditahan sekali per percakapan, tidak berkedip). `uji_penutup` terdaftar `UJI_MILESTONE`; `lint` + `uji_semua` Total gagal 0; uji runtime percakapan tanpa `errors.txt`. |
| 0.20 | 2026-12-07 | Penyelesaian kasus 1 (M9.8, `b6_penyelesaian`): **setelah area 4 selesai cerita otomatis melanjutkan** — `c01_b4_basement` guard `if c01_basement_selesai: jump .selesai`, `.selesai` memanggil `c01_b6_penyelesaian` bila `c01_basement_selesai and not c01_kasus_selesai`; flag baru `c01_kasus_selesai` (`state.rpy`). Scene: percakapan Suhendra lagi (NPC, pola `pembicara`), laporan + kesimpulan Zayn dari `hasil_analisis`, `menu:` tiga `cara` (`pemakaman`/`pengusiran`/`tutup`) yang memengaruhi ending, `selesaikan_kasus` + `call screen laporan`. Ending `c01_baik`/`c01_netral`/`c01_buruk` didaftarkan di konten kasus (id stabil). Uji `uji_penyelesaian` terdaftar `UJI_MILESTONE`; `lint` + `uji_semua` Total gagal 0. Melanjutkan rev 0.19; **catatan canon PRD §7.4 (basement 4 sebelum analisis 5) masih perlu keputusan pemilik**. |
| 0.19 | 2026-12-07 | Gate basement diperketat (permintaan pemilik): `syarat=lambda: semua_bukti_lokasi("c01_ruang_arsip") and hasil_analisis.get("c01") == "benar"`; basement/area4 hanya terbuka ketika kesimpulan **benar**, bukan hanya menyelesaikan area 3. Tanpa deadlock: `ANALISIS["c01"]["benar"]` hanya memakai bukti `c01_ruang_arsip`; kesimpulan `benar` mengimplikasi area3. Regressi `uji_basement` (kosong / area3-saja / salah / sebagian / benar+area3 / area3 tak lengkap + benar); `uji_semua` Total gagal 0; `lint`. §7.4 basement + **PRD §7.4 menaruh basement(4) sebelum analisis(5); perlu keputusan pemilik**. |
| 0.18 | 2026-12-07 | Perbaikan bug render-time `screen_analisis`: `action Return(proses_analisis())` dievaluasi tiap restart_interaction, melempar `ValueError("Pilihan analisis belum lengkap.")` saat membuka layar sebelum slot lengkap. Ganti `SimpulkanAnalisis` (`core/deduction.rpy`, subclass `Action`, `__call__` memanggil `proses_analisis()` saat klik); `sensitive pilihan_lengkap()` menjaga kelengkapan; `screen_analisis` line Simpulkan → `SimpulkanAnalisis()`. Regressi `uji_analisis` (konstruksi tak mengevaluasi; klik menghasilkan `benar`, menutup sesi, menyimpan `hasil_analisis`); `uji_m7` utuh; headless render kosong + klik + hasil `benar`. `lint` + `uji_semua` Total gagal 0. |
| 0.17 | 2026-12-07 | Basement / area 4 (M9.6, `b4_basement`): lokasi keempat + scene; **mekanik gabungan disetujui pemilik: senter/gelap + cocokkan denah + matikan aliran listrik** - `core/basement.rpy` `evaluasi_denah()`/`evaluasi_urutan_listrik()` (pemilik tunggal) + `ui/screen_basement.rpy` (`ruang_bawah_denah`, `ruang_bawah_listrik`); konten kasus `BASEMENT_PINTU/DENAH_RESMI/RUANG_BENAR/PANEL/PANEL_KUNCI`; gate `semua_bukti_lokasi("c01_ruang_arsip")`; flag `c01_basement_diperkenalkan`/`c01_basement_selesai`; 1 bukti `c01_konfirmasi_ruang_listrik` (+ opsi sebagian Lokasi Jangkar); angka `TAKUT_BASEMENT_GELAP`/`TAKUT_BASEMENT_LISTRIK_SALAH` di `tuning.rpy`; `uji_basement` terdaftar `UJI_MILESTONE`; §7.4 diperbarui |
| 0.16 | 2026-12-07 | Perbaikan sprite fade: restore `with dissolve` pada `show spr_zayn_default`, `show spr_lily_default`, `hide zayn/lily/pembicara`, `pembicara`, dimming `*_pudar` di `b1_briefing`, `b2_lobi`, `b2_lantai_atas`, `b3_riset`; `scene with fade` tidak diubah. Jeda kotak dialog tetap dicegah: `window_show_transition`/`window_hide_transition=None`, `window_auto_hide` tanpa `menu`, `window_auto_show` + `menu-with-caption`, menu `kronologi`, dan menu bercaption. `say_attribute_transition` tidak dipakai karena sprite manual. Lint + `uji_semua` bersih. |
| 0.15 | 2026-12-07 | Visual `screen_kronologi` (M9.5): arah **"kertas arsip"** disetujui — panel `paper`, kartu `paper_elevated` + bingkai `paper_border`, judul dossier 44px + amber700 `#92400E`, slot urutan, `Periksa` amber700 + teks putih, `Reset`/`Keluar`, hapus hardcode; styles baru `kronologi_*`, token generated only; layout 3 kartu horizontal; **kontrak `Return`, `sensitive`, `SetVariable`, items, evaluasi tidak berubah**. Kontras WCAG dihitung; screenshot pixel tidak bisa dihasilkan di lingkungan headless (uji render `renpy test` tanpa `screenshot` lolos). |
| 0.14 | 2026-12-07 | Ruang Arsip (M9.5, `b3_riset`): lokasi ketiga + scene; **mekanik baru disetujui (R5): susun urutan kronologi** — `core/kronologi.rpy` `evaluasi_kronologi()` + `ui/screen_kronologi.rpy` + `kronologi_urutan`, konten kasus `KRONOLOGI_ITEMS/KUNCI`, `uji_kronologi` terdaftar `UJI_MILESTONE`; 2 bukti (`c01_arsip_hilang_2008`, `c01_denah_ruang_listrik`); gate `c01_lantai_atas_selesai`; `c01_ruang_arsip_diperkenalkan`; pembukaan basement `semua_bukti_lokasi("c01_ruang_arsip")` (menyusul M9.6); §7.4, pohon §4, tabel API §7.10 diperbarui |
| 0.13 | 2026-12-06 | Lantai atas (M9.4) diisi: `c01_b2_lantai_atas` memakai branch choice (`menu:`) — mekanik beda dari lobi — dengan `tambah_rasionalitas()` baru di `core/meters.rpy` (keputusan metodis naik, terburu-buru turun, konstanta `RASIO_KEPUTUSAN_BENAR/SALAH` di `tuning.rpy`); tanpa bukti baru (rantai babak 2 lengkap di lobi, PRD §7.5); §7.4 dan tabel API §7.10 diperbarui |
| 0.12 | 2026-12-06 | Pembukaan progresif lokasi (keputusan pemilik): `semua_bukti_lokasi()` di `core/gates.rpy`; `c01_lantai_atas` (stub) dibuka setelah semua bukti lobi terkumpul; lokasi bersyarat yang belum terbuka disembunyikan dari papan (polaroid terkunci dan `daftar_lokasi_terkunci()` dihapus); §7.6, tabel §7.10 diperbarui |
| 0.1 | 2026-11-29 | Draf awal arsitektur untuk MVP kasus 1 |
| 0.11 | 2026-12-02 | Papan V2 (permintaan pemilik): protokol `PAPAN_PESAN` membuka layar `pesan`; `daftar_lokasi_terkunci()` untuk polaroid terkunci; §7.10/§7.11 diperbarui. Tampilan papan menjadi meja investigasi (polaroid, buku dua halaman, perkamen, ponsel, stempel, denah) tanpa mekanik baru |
| 0.10 | 2026-12-02 | Papan navigasi utama (permintaan pemilik): pohon §4 memuat `core/navigation.rpy` dan `ui/screen_papan.rpy`; §7.10 menambah `def_lokasi`, `daftar_lokasi`/`periksa_label_lokasi`, dan `call papan_navigasi(kasus)`; §7.11 mencatat alur papan, biaya pindah satu aksi, dan kewajiban flag intro lokasi |
| 0.9 | 2026-12-01 | M8: pohon §4 memuat `ui/screen_laporan.rpy` dan `uji_m8.rpy`; §6.1 menambah `hasil_analisis` dan `laporan_terakhir`; §6.2 `ENDINGS` memuat teks koordinator dan teks per alasan; §7.10 `selesaikan_kasus(pilihan)` mendokumentasikan payload `{"kasus","cara"}`, pencatatan `persistent.endings`, pemisahan tampilan, dan baris `call screen laporan` |
| 0.8 | 2026-12-01 | Kandidat 5: label aksi hotspot tanpa-syarat divalidasi saat masuk `investigasi_lokasi`; di developer mode label hilang melempar `ValueError`. Aksi dan ketakutan baru dihitung setelah label terverifikasi. `uji_m3` mencakup label hilang, label valid, hotspot bersyarat, dan lokasi kosong |
| 0.7 | 2026-12-01 | M7 + kerangka uji: pohon §4 memuat berkas uji (`uji_kerangka.rpy`, `uji_m2..m7`); §7.10 baris `pesan/telepon` mendapat kontrak pemanggilan (hanya `$` dari label runtime); §11.2 mencatat `call uji_mN`/`call uji_semua`; baris `def_hotspot` disinkronkan dengan `HOTSPOT_ID_CADANGAN` yang kini menyertakan `lily` |
| 0.2 | 2026-11-29 | Selaraskan dengan `PRD.md` v0.5–0.6: hotel berhenti beroperasi (kru sisa; contoh hotspot `meja_penjaga`), bukti keluhan jadi arsip 2008, koordinator tanpa nama, sumber audio diputuskan |
| 0.3 | 2026-11-30 | D0.3: kontrak antarmuka inti dari `MILESTONES.md` bagian 5 disalin ke §7.10, dengan kolom Pemilik diubah dari nomor milestone menjadi nama modul; aturan beku (R4), pemakaian konten (R3), dan larangan menghitung ulang (R2) dicatat bersama tabel. Tidak ada nomor bagian lain yang bergeser |
| 0.6 | 2026-11-30 | M1.2: keputusan baru A10 — ukuran teks pemain dibuat sendiri (3 tingkat) karena Ren'Py 8.5.3 tidak punya preferensi ukuran teks bawaan; tempat mekanisme dan rencana pindah `default ukuran_teks` ke `core/state.rpy` saat M2 dicatat di A10 |
| 0.5 | 2026-11-30 | M0.1: versi Ren'Py dikunci di **8.5.3** — header Engine, keputusan baru A9, dan §13 butir 1 ditutup sebagai "Selesai"; proyek diverifikasi dengan `renpy.exe lint` pada SDK 8.5.3 (keluaran ke `log.txt`; satu-satunya keluhan `bg blck` berasal dari scaffold starter dan milik M0.4) |
| 0.4 | 2026-11-30 | D0.4: contoh §7.4, §7.5, dan §7.7 diperbaiki agar memakai kontrak §7.10 (`on_aksi_investigasi()`, `terapkan_penalti()`), bukan mengubah meteran langsung dari skrip kasus; penanda (Usulan) pada aturan ambang §6.3/§8.3, kebijakan rollback §8.1, dan firasat §7.5 diselaraskan dengan keputusan `PRD.md` §15.2 dan A8; §14 dan pohon struktur §4 dilengkapi `DESIGN.md`, `PRODUCT.md`, `LICENSE`, dan `game/font/`; §13 butir 1 dicatat versi terpasang 8.5.3 tanpa menjadikannya keputusan |
