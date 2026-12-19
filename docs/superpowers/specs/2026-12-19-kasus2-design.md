# Design Doc: Kasus 2 — "Kuyang di Kampung Banten"

**File:** `docs/superpowers/specs/2026-12-19-kasus2-design.md`  
**Status:** Approved — diimplementasikan 2026-12-19  
**Berdasarkan:** PRD v0.9, ARCHITECT v0.37, MILESTONES v0.4, AGENTS.md v0.5  
**Tanggal:** 2026-12-19

---

## 1. Ringkasan Kasus

| Item | Detail |
|---|---|
| **ID Kasus** | `c02` |
| **Judul Kerja** | "Kuyang di Kampung Banten" |
| **Latar Waktu** | 4 bulan setelah Kasus 1 (2023) |
| **Lokasi** | Kampung di Banten, dekat jalan utama |
| **Klien** | **Basuki** (Ketua RT) |
| **Entitas Dicurigai** | Kuyang (legenda Sunda) |
| **Kebenaran** | Bukan kuyang. Pelaku = **warga kampung sebelah** yang mencuri ternak & menakuti-nakuti warga dengan ketukan kaca. Korban (yang dikuburkan di kebun) = saksi yang menemukan pencurian, ditepis pisau, dikuburkan buru-buru. |
| **Twist** | Legenda kuyang dipakai sebagai *cover* oleh pelaku manusia. Kuburan ditemukan di kebun dekat kandang. |
| **Tema** | Manusia lebih seram dari hantunya; ketakutan kolektif dimanipulasi; keadilan lewat bukti fisik. |

---

## 2. Alur Babak (5 Lokasi + Balai Desa 2×)

| Babak | ID Lokasi | Nama | Label Scene | Mekanik | Gate Progresif |
|---|---|---|---|---|---|
| 0 | `c02_balai` | Balai Desa | `c02_b0_penugasan` → `c02_b1_briefing` | **Story** (briefing) | — |
| 1 | `c02_kandang` | Kandang Ternak | `c02_b2_kandang` | **Hotspot loop** | Buka setelah briefing |
| 2 | `c02_rumah_warga` | Rumah Warga Saksi | `c02_b3_rumah_warga` | **Branch choice** (wawancara) | Buka setelah **semua bukti kandang** terkumpul |
| 3 | `c02_rumah_sesepuh` | Rumah Sesepuh | `c02_b4_rumah_sesepuh` | **Branch choice** (perspektif berbeda) | Buka setelah rumah warga selesai |
| 4 | `c02_kebun` | Kebun / Kuburan | `c02_b5_kebun` | **Hotspot loop** | Buka setelah **semua bukti sesepuh**; analisis `benar` membuka hotspot `lubang_gali` |
| 5 | `c02_balai` | Balai Desa (Debrief) | `c02_b6_analisis` → `c02_b7_penyelesaian` → `c02_b8_penutup` | **Kronologi** (debrief) → Analisis → Penyelesaian → Penutup | Analisis di balai setelah kebun selesai |

> **Catatan:** Balai desa dipakai 2×: awal (briefing) & akhir (debrief + analisis + penyelesaian). `def_lokasi` hanya daftarkan sekali; label scene berbeda per kunjungan.
>
> **Revisi implementasi 2026-12-19:** gate kebun tidak lagi mensyaratkan analisis `benar`. Kombinasi `benar` memakai `c02_tanah_terganggu` yang baru didapat **di** kebun, jadi syarat itu membuat kebun tidak pernah bisa dibuka (soft-lock). Syarat analisis `benar` dipindah ke hotspot `lubang_gali` (pola sama dengan basement Kasus 1).

---

## 3. Rantai Petunjuk — 5 Bukti

| # | ID Bukti | Judul | Lokasi | Deskripsi Singkat | Kategori Analisis |
|---|---|---|---|---|---|
| 1 | `c02_jejak_rapi` | Jejak Kaki Rapi di Kandang | `c02_kandang` | Jejak telapak kaki manusia (bukan hewan), pola teratur menuju pintu kandang, tidak acak seperti pencuri biasa. | **Lokasi Jangkar** (petunjuk arah) |
| 2 | `c02_ketukan_kaca` | Kesaksian Ketukan Kaca | `c02_rumah_warga` | Warga mendengar ketukan berulang di jendela kamar tidur malam hari, tinggi ±1.8m — tidak bisa dijangkau anak/hewan. Pelaku sengaja menakuti. | **Jenis Entitas** (bukan kuyang: kuyang tidak ketuk kaca) |
| 3 | `c02_cerita_sesepuh` | Cerita Sesepuh: "Bukan Kuyang" | `c02_rumah_sesepuh` | Sesepuh mengaku pernah lihat "orang" bukan "hantu" di malam hari; ciri-ciri kuyang tidak cocok (tidak terbang, tidak cari janin). Arahkan ke manusia. | **Jenis Entitas** (bukti kuat: manusia) |
| 4 | `c02_tanah_terganggu` | Tanah Terganggu di Kebun | `c02_kebun` | Tanah segar digali & ditimbun kembali dekat pohon tua, bau tanah basah kuat, posisi strategis dekat kandang. | **Lokasi Jangkar** (bukti fisik kuburan) |
| 5 | `c02_jasad_pisau_catatan` | Jasad + Pisau + Catatan Harian | `c02_kebun` (saat digali) | Jasad warga (korban saksi), luka tikam pisau di perut, pisau masih tertancam/tersimpan dekat tangan, catatan harian berisi observasi pencurian ternak & identitas pelaku (warga kampung sebelah). | **Jenis Entitas** + **Lokasi Jangkar** (bukti penutup) |

> **Canon:** Identitas korban **ditampilkan** (berbeda Kasus 1), pelaku **diketahui** (warga kampung sebelah), motif **jelas** (pencurian ternak + penutupan jejak).

---

## 4. Analisis — 2 Simpul

```renpy
def_analisis(
    "c02",
    [
        ("Jenis Entitas", ["c02_ketukan_kaca", "c02_cerita_sesepuh"]),
        ("Lokasi Jangkar", ["c02_jejak_rapi", "c02_tanah_terganggu"]),
    ],
    # BENAR: Entitas = Manusia (pelaku warga sebelah), Jangkar = Kuburan di kebun
    {
        "Jenis Entitas": "c02_cerita_sesepuh",
        "Lokasi Jangkar": "c02_tanah_terganggu",
    },
    # SEBAGIAN:
    [
        # Jangkar tepat, entitas hanya dari ketukan (lemah)
        {"Jenis Entitas": "c02_ketukan_kaca", "Lokasi Jangkar": "c02_tanah_terganggu"},
        # Entitas tepat, jangkar mundur ke jejak (gejala, bukan lokasi kuburan)
        {"Jenis Entitas": "c02_cerita_sesepuh", "Lokasi Jangkar": "c02_jejak_rapi"},
        # Entitas tepat, jangkar dari bukti penutup (adil: pemain konfirmasi di lokasi)
        {"Jenis Entitas": "c02_cerita_sesepuh", "Lokasi Jangkar": "c02_jasad_pisau_catatan"},
    ],
)
```

| Hasil | Kombinasi | Ending Tersedia |
|---|---|---|
| **Benar** | Entitas: `c02_cerita_sesepuh` + Jangkar: `c02_tanah_terganggu` | **Baik** (gali kuburan) |
| **Sebagian** | 3 kombinasi di atas | **Netral** (lapor tanpa gali / gali tidak lengkap) |
| **Salah** | Kombinasi lain | **Buruk** (penalti rasionalitas, tutup kasus) |

---

## 5. Firasat Lily (3 Tingkat per Lokasi, Bahasa Indonesia)

#### `c02_kandang` (Kandang Ternak)
1. "Tanah di sini... mengingat langkah kaki. Bukan kaki empat." / "Bau darah tua. Masih ada di ujung hidungku."
2. "Jangan lihat ke kandang. Lihat ke **arah** jejak itu pergi." / "Dia pergi ke belakang. Ke pohon tua."
3. "Ada yang dikuburkan di sana. Baru. Masih panas." / "Jangan gali sendirian. Zayn, pegang tanganku."

#### `c02_rumah_warga` (Rumah Warga Saksi)
1. "Ketukan itu... sengaja. Bukan mainan." / "Dia tahu kami di dalam. Dia **mau** kami takut."
2. "Bukan kuyang. Kuyang tidak butuh ketuk pintu." / "Ini manusia. Pencuri. Tapi... takut ketahuan."
3. "Dia dari seberang. Rumahnya di ujung jalan." / "Kalau kau ikuti jejaknya, kau akan bertemu dengannya."

#### `c02_rumah_sesepuh` (Rumah Sesepuh)
1. "Banyak yang bilang kuyang. Tapi aku rasa... berbeda." / "Cahaya matanya manusia. Dingin, tapi manusia."
2. "Dia dari **seberang**. Bukan dari sini." / "Kuyang biasa berbunyi di atap dan melayang... ini bukan. Ini manusia."
3. "Pencuri ternak, lalu menakuti warga supaya tidak berani keluar." / "Catatan korban... masih ada. Di kebun. Baca."

#### `c02_kebun` (Kebun / Kuburan)
1. "Tanah di sini... menangis. Sedang, dalam-dalam." / "Ada yang dikuburkan buru-buru. Dia **masih punya cerita**."
2. "Gali. Tapi siap-terima apa yang kau temukan." / "Pisau... masih di tangan. Catatan... di sakunya."
3. "Korbannya bukan kuyang. Korbannya manusia. Sama seperti kita." / "Basuki harus tahu. Polisi harus tahu. Keadilan lewat bukti, bukan legenda."

#### `c02_balai` (Balai Desa - Debrief/Analisis)
1. "Semua jalannya mengarah ke sini. Ke kebun." / "Kuyang cuma cerita. Yang nyata... lebih kejam."
2. "Basuki harus tahu. Tapi... siapkah dia?" / "Jalan ke polisi... tapi bukti kami cukup."
3. "Selesai. Tapi bukan berarti tenang." / "Arwah korban... ikut pulang. Bersama Zayn."

> **Versi samar (ketakutan ≥ 70):** Otomatis dipakai oleh `firasat_selanjutnya()` — teksnya lebih kabur, tidak menambah info baru.
> **Bahasa:** seluruh firasat Lily (termasuk kasus 2) tetap **bahasa Indonesia**; hanya dialog warlok yang memakai basa Sunda lemes.

---

## 6. Hotspot & Branch Choice Detail

#### `c02_kandang` — Hotspot Loop (3 hotspot)
| ID Hotspot | Area (1920×1080) | Label Aksi | Bukti |
|---|---|---|---|
| `jejak_masuk` | (300, 400, 200, 150) | `c02_kandang_jejak_masuk` | `c02_jejak_rapi` |
| `pintu_kandang` | (800, 350, 180, 220) | `c02_kandang_pintu` | (flavor: goresan kuku/paku di pintu) |
| `sudut_pakan` | (1200, 500, 250, 180) | `c02_kandang_pakan` | (flavor: sisa pakan tercecer, tanda buru-buru) |

#### `c02_rumah_warga` — Branch Choice (4 opsi, 1 metodis)
> Posisi opsi metodis diacak per playthrough.

| Opsi | Tipe | Efek Meteran | Catatan |
|---|---|---|---|
| "Tanyakan detail ketukan: jam, tinggi, suara" | **Metodis** | `tambah_rasionalitas(10)` | Membuka detail: ketukan 3×, jam 02:00, suara kayu keras |
| "Tanya apakah dia lihat wujudnya" | Terburu-buru | `tambah_rasionalitas(-25)` + `tambah_ketakutan(TAKUT_BRANCH)` | Warga: "Gelap, cuma bayangan" |
| "Tanya apakah dia percaya kuyang" | Terburu-buru | `tambah_rasionalitas(-25)` + `tambah_ketakutan(TAKUT_BRANCH)` | Warga: "Dulu percaya, sekarang... ragu" |
| "Minta dia cerita dari awal malam itu" | Terburu-buru | `tambah_rasionalitas(-25)` + `tambah_ketakutan(TAKUT_BRANCH)` | Cerita panjang tapi tidak fokus bukti |

#### `c02_rumah_sesepuh` — Branch Choice (4 opsi, 1 metodis)

| Opsi | Tipe | Efek Meteran | Catatan |
|---|---|---|---|
| "Tanyakan perbedaan kuyang asli vs ini" | **Metodis** | `tambah_rasionalitas(10)` | Sesepuh jelaskan: kuyang terbang, cari janin, suara "nguk-nguk" — ini tidak ada |
| "Tanya apakah dia pernah lihat pelaku" | Terburu-buru | `tambah_rasionalitas(-25)` + `tambah_ketakutan(TAKUT_BRANCH)` | "Cuma siluet. Tapi kaki... kaki orang." |
| "Tanya soal legenda kuyang di sini" | Terburu-buru | `tambah_rasionalitas(-25)` + `tambah_ketakutan(TAKUT_BRANCH)` | Legenda ada, tapi "belum pernah nyata" |
| "Minta nasihat: apa yang harus kami lakukan" | Terburu-buru | `tambah_rasionalitas(-25)` + `tambah_ketakutan(TAKUT_BRANCH)` | "Cari bukti. Jangan percaya cerita." |

#### `c02_kebun` — Hotspot Loop (3 hotspot)
| ID Hotspot | Area | Label Aksi | Bukti |
|---|---|---|---|
| `tanah_terganggu` | (600, 400, 200, 150) | `c02_kebun_tanah` | `c02_tanah_terganggu` |
| `pohon_tua` | (1000, 200, 180, 300) | `c02_kebun_pohon` | (flavor: tali bekas mengikat sesuatu di cabang) |
| `lubang_gali` | (700, 600, 220, 180) | `c02_kebun_gali` | `c02_jasad_pisau_catatan` (hanya muncul setelah analisis `benar` + gate kebun terbuka) |

> **Gate Kebun (revisi implementasi 2026-12-19):** `syarat=lambda: semua_bukti_lokasi("c02_rumah_sesepuh")`. Hotspot `lubang_gali` memakai `syarat=lambda: hasil_analisis.get("c02") == "benar"` dan baru muncul setelah pemain menganalisis `c02_cerita_sesepuh` + `c02_tanah_terganggu` di papan. Gate lama (`... and hasil_analisis.get("c02") == "benar"`) adalah deadlock karena `c02_tanah_terganggu` berasal dari kebun.

---

## 7. Kronologi (Debrief di Balai Desa)

**Mekanik:** `call screen kronologi(KRONOLOGI_ITEMS, ...)` → `evaluasi_kronologi(urutan, kunci)` — sama seperti Ruang Arsip Kasus 1.

```renpy
# Di data.rpy
KRONOLOGI_ITEMS = [
    ("ternak_hilang", "Ternak warga mulai hilang berturut-turut"),
    ("ketukan_mulai", "Ketukan kaca di rumah warga mulai terjadi"),
    ("warga_gelisah", "Warga gelisah, menyebut kuyang, minta bantu RT"),
    ("ihm_datang", "Zayn & Lily tiba, mulai investigasi"),
    ("jejak_ditemukan", "Jejak kaki rapi ditemukan di kandang"),
    ("sesepuh_bicara", "Sesepuh membuka suara: bukan kuyang, tapi manusia"),
    ("kuburan_ditemukan", "Tanah terganggu ditemukan di kebun"),
    ("jasad_ditemukan", "Jasad + pisau + catatan ditemukan saat digali"),
]

KRONOLOGI_KUNCI = ["ternak_hilang", "ketukan_mulai", "warga_gelisah", "ihm_datang", 
                   "jejak_ditemukan", "sesepuh_bicara", "kuburan_ditemukan", "jasad_ditemukan"]
```

- **Retry** bila salah (tidak ada soft-lock)
- **Keluar** tanpa bukti (`Return(None)`)
- Bukti sudah terkumpul dari lokasi sebelumnya; kronologi hanya **mengunci narasi** sebelum analisis.

---

## 8. Ending & Penyelesaian

| Ending | ID | Pemicu | `cara` di `selesaikan_kasus` | Hasil |
|---|---|---|---|---|
| **Baik** | `c02_baik` | Analisis `benar` + pilih **"Gali kuburan"** | `"pemakaman"` | Jasad ditemukan, polisi dipanggil, pelaku (warga sebelah) tertangkap, ternak berhenti hilang, ketukan berhenti. Zayn catat: "Keadilan lewat bukti, bukan legenda." |
| **Netral** | `c02_netral` | Analisis `sebagian` + pilih **"Lapor ke Basuki"** / Analisis `benar` + pilih **"Lapor tanpa gali"** | `"pengusiran"` | Basuki & warga gali bersama / lapor polisi tanpa bukti fisik penutup. Pelaku kabur / proses lama. Gangguan reda tapi rasa tidak tenang. |
| **Buruk** | `c02_buruk` | Analisis `salah` / pilih **"Tutup kasus"** / meteran ekstrem | `"tutup"` | Kasus ditutup. Pelaku bebas. Ternak terus hilang. Warga kehilangan kepercayaan IHM. |
| **Menyerah** | `c02_menyerah` | Ponsel di papan → konfirmasi | (via `catat_kasus_menyerah`) | Koordinator: "Kasus dihentikan. Tidak ada bayaran." Kembali ke menu utama. |

> **Label penyelesaian:** `c02_b7_penyelesaian` (mirip `c01_b6_penyelesaian`) → `call screen laporan` → `c02_b8_penutup` (telepon koordinator + `renpy.full_restart()`).

---

## 9. Karakter & Suara

| Karakter | Peran | Ciri Bicara |
|---|---|---|
| **Basuki** | Ketua RT, klien | Santai tapi bertanggung jawab. Warlok; seluruh dialognya basa Sunda lemes: "Muhun. Sampéan ti IHM, leres? Mangga calik heula." |
| **Warga Saksi (Ibu Sari)** | Saksi ketukan | Cemas, detail. Warlok; seluruh dialognya basa Sunda lemes: "Wengi iyeu ketukna parantos tilu kali. Abdi mah henteu percanten kana kuyang, tapi henteu terang naon iyeu." |
| **Sesepuh (Kang Rudi)** | Pengetahuan lokal | Bijak, lugu. Warlok; seluruh dialognya basa Sunda lemes: "Kuyang mah kasohor nguk-nguk dina hateup, ngayangan. Iyeu mah sanes. Iyeu jalma." |
| **Pelaku (Bapak Deden)** | Warga kampung sebelah (tidak muncul langsung) | Hanya lewat catatan harian & kesaksian. Egois, takut tertangkap. |

> **Bahasa (revisi 2026-12-19):** hanya warlok (Basuki, Ibu Sari, Kang Rudi) yang memakai **basa Sunda lemes** (wengi, henteu, parantos, abdi, kedah, terang, sanes, sareng, tiasa, ngartos, sumping, dan ragam hormat lain). Zayn, Lily, Koordinator, narasi, dan **firasat Lily** tetap **bahasa Indonesia**. Kata "malam" dalam kalimat Sunda ditulis **wengi**.

> Zayn: formal, prosedural. Lily: intuitif, merasa "berat" di kebun.

---

## 10. Flag & State Khusus Kasus 2

```renpy
default c02_balai_diperkenalkan = False
default c02_kandang_selesai = False
default c02_rumah_warga_selesai = False
default c02_rumah_sesepuh_selesai = False
default c02_kebun_diperkenalkan = False
default c02_kebun_selesai = False
default c02_analisis_selesai = False
default c02_kasus_selesai = False
```

---

## 11. Implementasi — File yang Dibuat (`game/cases/case02/`)

| File | Isi |
|---|---|
| `data.rpy` | `def_bukti`, `def_hotspot`, `def_firasat`, `def_analisis`, `def_lokasi`, `def_menyerah`, KRONOLOGI_ITEMS, KRONOLOGI_KUNCI |
| `b0_penugasan.rpy` | Pesan koordinator → Zayn & Lily (4 bulan setelah kasus 1) |
| `b1_briefing.rpy` | Briefing di balai desa dengan Basuki |
| `b2_kandang.rpy` | Hotspot loop kandang ternak |
| `b3_rumah_warga.rpy` | Branch choice wawancara Ibu Sari |
| `b4_rumah_sesepuh.rpy` | Branch choice obrolan Kang Rudi |
| `b5_kebun.rpy` | Hotspot kebun (kuburan) |
| `b6_analisis.rpy` | Kronologi di balai desa → `call screen analisis("c02")` |
| `b7_penyelesaian.rpy` | Pilihan ending (gali / lapor / tutup) → `selesaikan_kasus` → `call screen laporan` |
| `b8_penutup.rpy` | Telepon koordinator (cabang per ending) → `renpy.full_restart()` |
| `b9_menyerah.rpy` | Jalur menyerah (layar hitam, telepon koordinator, `catat_kasus_menyerah`, `full_restart`) |

---

## 12. Aset yang Dibutuhkan (M10)

| Aset | Jenis | Catatan |
|---|---|---|
| `bg_c02_balai.webp` | BG | Balai desa (siang & malam) |
| `bg_c02_kandang.webp` | BG | Kandang ternak (malam, redup) |
| `bg_c02_rumah_warga.webp` | BG | Ruang tamu rumah warga (malam, lampu kecil) |
| `bg_c02_rumah_sesepuh.webp` | BG | Ruang tamu sesepuh (siang, terang) |
| `bg_c02_kebun.webp` | BG | Kebun malam, pohon tua, tanah terganggu terlihat |
| `spr_basuki.webp` | Sprite | NPC kiri, baju batik/kemeja RT |
| `spr_ibu_sari.webp` | Sprite | NPC kiri, baju rumah, wajah cemas |
| `spr_kang_rudi.webp` | Sprite | NPC kiri, topi/peci, wajah bijak |
| `sfx_ketukan_kaca.ogg` | SFX | Ketukan keras di kaca (channel `sfx`) |
| `sfx_gali_tanah.ogg` | SFX | Suara gali tanah (channel `sfx`) |
| `amb_malam_kampung.ogg` | Ambient | Malam kampung: jangkrik, angin, jarak (channel `ambient`) |

> Semua gambar **WebP 1920×1080**, catatan sumber di `assets-src/ASET-SUMBER.md`.
>
> **Audio (diimplementasikan 2026-12-19):** `game/audio/ambient/amb_malam_kampung.ogg` (kandang), `amb_rumah_malam.ogg` (rumah warga, versi dalam rumah), `amb_kebun_malam.ogg` (kebun), `game/audio/sfx/sfx_ketukan_kaca.ogg` (diputar saat opsi metodis rumah warga dipilih), `sfx_gali_tanah.ogg` (saat menggali), `sfx_pintu_ketuk.ogg` (ketuk pintu rumah warga/sesepuh). Semua Ogg Vorbis mono 22.050 Hz buatan sendiri. Latar dan sprite kasus 2 belum dibuat (adegan memakai `Solid` token, NPC tanpa sprite).

---

## 13. Canon & Sensitivitas (Sesuai AGENTS.md §7)

- ✅ **Supranatural sebagai cover** — entitas asli = manusia (pelaku), sesuai "manusia lebih seram"
- ✅ **Pelaku diketahui** — beda Kasus 1, diizinkan (bukan aturan mutlak)
- ✅ **Identitas korban ditampilkan** — korban sebagai manusia (Ibu Sari teman warga)
- ✅ **Kekerasan tidak eksplisit** — luka tikam disiratkan lewat catatan & pisau, tanpa gore
- ✅ **Korban diperlakukan manusia** — catatan harian menunjukkan kehidupannya
- ✅ **Peringatan konten tetap** — sudah ada di splashscreen global
- ✅ **Koordinator tidak fisik** — hanya telepon
- ✅ **Bahasa:** Indonesia untuk Zayn, Lily, Koordinator, narasi, dan firasat Lily; para warlok (Basuki, Ibu Sari, Kang Rudi) memakai basa Sunda lemes.

---

## 14. Approval & Next Steps

**Approved:** 2026-12-19  
**Next:** Invoke `superpowers:writing-plans` → implementasi `game/cases/case02/`

---

## 15. Flow Otomatis & Pilih Kasus (Menu Utama)

### 15.1 Prinsip "Ngalir"
- **Pemain baru** → Klik "Mulai" → **Kasus 1** (c01)
- **Kasus 1 selesai** (ending Baik/Netral/Buruk, **bukan** Menyerah) → Kembali menu utama → Klik "Mulai" → **Kasus 2** (c02)
- **Kasus 2 selesai** → Kembali menu utama → Klik "Mulai" → **Kasus 3** (pasca-MVP), dst.
- **Semua kasus terselesaikan** → Klik "Mulai" → Tampil **Screen Pilih Kasus** (chapter select) untuk main ulang

### 15.2 Helper di `core/endings.rpy`
```renpy
init python:
    def daftar_kasus_selesai():
        """Return list kasus yang sudah punya ending penyelesaian (bukan menyerah), urut numeric."""
        selesai = set()
        for e in persistent.endings:
            if e.startswith("c") and "_" in e and not e.endswith("_menyerah"):
                selesai.add(e.split("_")[0])  # "c01", "c02"
        return sorted(selesai, key=lambda x: int(x[1:]))

    def kasus_berikutnya():
        """Return ID kasus pertama yang BELUM selesai, atau None kalau semua selesai."""
        semua_kasus = ["c01", "c02"]  # tambah c03 dst pasca-MVP
        selesai = daftar_kasus_selesai()
        for k in semua_kasus:
            if k not in selesai:
                return k
        return None  # semua selesai

    def label_start_kasus(case_id):
        """Map case_id ke label start."""
        return {
            "c01": "start_c01",
            "c02": "start_c02",
        }.get(case_id, "start_c01")
```

### 15.3 `label start` di `script.rpy`
```renpy
label start:
    $ next_case = kasus_berikutnya()
    if next_case:
        jump expression label_start_kasus(next_case)
    else:
        # Semua kasus selesai → tampilkan pilih kasus
        call screen pilih_kasus
        $ chosen = _return
        if chosen:
            jump expression label_start_kasus(chosen)
        else:
            jump start  # kembali ke menu (kalau batal)

label start_c01:
    call c01_b0_penugasan
    call c01_b1_briefing
    call papan_navigasi("c01")
    return

label start_c02:
    call c02_b0_penugasan
    call c02_b1_briefing
    call papan_navigasi("c02")
    return
```

### 15.4 Screen `pilih_kasus` (`game/ui/screen_pilih_kasus.rpy`)
- Hanya muncul kalau `kasus_berikutnya() == None`
- Menampilkan daftar kasus yang tersedia + ending yang sudah didapat
- Tombol "Kembali ke Menu" untuk batal

---

## 16. Galeri Ending

### 16.1 Akses
- Tombol **"Galeri Ending"** di menu utama (selalu terlihat)
- Bisa dibuka kapan saja, tidak tergantung progress

### 16.2 Tampilan (`game/ui/screen_galeri_ending.rpy`)
- **Header per kasus:** "Kasus 1: Hotel Jakarta Barat" / "Kasus 2: Kuyang di Kampung Banten"
- **Grid 4 ending per kasus:** Baik, Netral, Buruk, Menyerah
- **Status visual:**
  - ✅ **Tercapai:** ● biru (`#3B82F6`), teks laporan/koordinator terlihat
  - ❌ **Belum:** ○ muted (`#434856`), teks "Belum dibuka"
- **Data diambil dari:** `persistent.endings` + registry `ENDINGS` di `core/endings.rpy`

### 16.3 Registry `ENDINGS` Perlu Diperluas (di `core/endings.rpy` / `data.rpy` kasus)
Setiap ending entry butuh field tambahan untuk galeri:
```renpy
def_ending("c02_baik", {
    "judul": "Keadilan Lewat Bukti",
    "teks_laporan": "Zayn melaporkan: jasad ditemukan, pelaku tertangkap...",
    "teks_koordinator": "Baik. Bayaran dicairkan. 'Keadilan lewat bukti, bukan legenda.'",
    "alasan": "pemakaman",
    "cara": "pemakaman",
})
```
Field `teks_laporan` & `teks_koordinator` dipakai galeri untuk preview.

---

## 17. File Tambahan untuk Flow & Galeri

| File | Deskripsi |
|---|---|
| `game/core/endings.rpy` | Tambah helper `daftar_kasus_selesai`, `kasus_berikutnya`, `label_start_kasus`; perluas `def_ending` dengan field `teks_laporan`, `teks_koordinator` |
| `game/script.rpy` | Ubah `label start` jadi flow controller; tambah `label start_c01`, `label start_c02` |
| `game/ui/screen_pilih_kasus.rpy` | Screen chapter select (muncul pas semua kasus selesai) |
| `game/ui/screen_galeri_ending.rpy` | Screen galeri ending (akses dari menu utama) |
| `game/screens.rpy` | Tambah tombol "Galeri Ending" di menu utama |