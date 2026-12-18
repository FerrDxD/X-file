# Berkas Mistis

<!-- Project logo/banner goes here. / Tambahkan logo atau banner proyek di sini. -->

**Berkas Mistis** adalah **visual novel horor investigasi berbahasa Indonesia** dengan **Ren'Py**. Kamu memerankan **Zayn Pagani**, staf lembaga swasta **Investigasi Hal Mistis (IHM)**, yang menyelidiki gangguan supranatural bersama rekannya **Lily (Lithia Safira)**. MVP = **satu kasus penuh** (hotel terbengkalai Jakarta Barat, ±2008 → 2023; 8 babak; **3 ending**), di-build **HTML5/browser** untuk **itch.io**, bisa dimainkan di PC maupun HP.

Supranatural, bukan kriminal; **logika bertemu firasat** — dua meteran selalu tampil, **rasionalitas** (Zayn) & **ketakutan** (Lily); manusia sering lebih seram dari hantunya; **misteri boleh tidak tuntas**. Lihat detail & canon di `docs/PRD.md`.

<!-- Screenshot in-game goes here. / Tambahkan tangkapan layar di sini. -->

## Getting started

| ❔ Saya ingin...                                  | 🚀 Yang harus dilakukan                                                                                                                                                                 |
| ------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 🎮 Memainkan game                                 | Bangun versi web (lihat perintah di bawah) lalu buka `web.zip`, atau jalankan proyek dari **Ren'Py Launcher** (8.5.3). Distribusi final: itch.io, gratis.                            |
| 🧑‍💻 Berkontribusi                                 | Baca [AGENTS.md](AGENTS.md) → [docs/AGENTS.md](docs/AGENTS.md), `docs/GOVERNANCE.md`, dan `docs/PRD.md`. Perubahan kecil & terfokus; lint bersih; **jangan ubah canon**.              |
| 📖 Memahami produk                                | [docs/PRD.md](docs/PRD.md) (keputusan produk, draf 0.9) → [PRODUCT.md](PRODUCT.md).                                                                                                     |
| ⚙️ Mengubah mekanik inti                          | [docs/ARCHITECT.md](docs/ARCHITECT.md); mesin di `game/core/`, angka penyeimbang hanya di `game/core/tuning.rpy`.                                                                       |
| 📚 Menambah kasus                                 | Folder baru `game/cases/caseNN/` + data; **mesin inti tidak perlu diubah**. Jaga canon.                                                                                                 |
| 🎨 Mengubah token/tampilan                        | Edit `design-token.json`, lalu `python tools/gen_tokens.py`. **Jangan edit `game/ui/tokens.rpy` manual.**                                                                               |

> **Bahasa & canon:** teks pemain berbahasa **Indonesia**. IHM swasta, lingkup supranatural, **koordinator tidak pernah muncul fisik**; Kasus 1 pelaku tidak diketahui, identitas korban tidak ditelusuri, cara jasad di ruang listrik tidak dijelaskan; tema sensitif (kekerasan seksual & pembunuhan) tidak eksplisit, tanpa gore, **peringatan konten wajib**. Lihat `docs/AGENTS.md` bagian 7.

### Prasyarat

- **Ren'Py SDK 8.5.3** (versi dikunci, keputusan A9; di luar repositori). Python hanya yang dibundel Ren'Py untuk build game; **Python 3** biasa untuk skrip di `tools/`.

### Perintah

| Tujuan          | Perintah (PowerShell Windows)                                                                                                                |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Jalankan game   | Buka proyek di **Ren'Py Launcher**, atau `renpy.exe <folder-proyek>` (Windows) / `renpy.sh <folder-proyek>`.                                  |
| Lint            | `renpy.exe <folder-proyek> lint` → keluaran ke `log.txt`.                                                                                     |
| Kompilasi cepat | `renpy.exe <folder-proyek> --compile` (di mesin headless, kompilasi lolos bila `*.rpyc` baru & tidak ada `errors.txt`; proses bisa menggantung di renderer). |
| Build web       | **Launcher → Web (Beta) → Build Web Application** → `web.zip`. *(build web tidak tersedia lewat baris perintah)*                              |
| Hasilkan token  | `python tools/gen_tokens.py` (`--check` untuk hanya validasi).                                                                                |

## Technical architecture

Ren'Py tanpa engine tambahan. State yang berubah wajib `default` (ikut save & rollback); konstanta definisi tidak diubah saat runtime; `game/ui/tokens.rpy` dihasilkan dari `design-token.json`.

| Directory          | ℹ️ Description                                                                                                                                                                                                 |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `game/core/`       | Mesin inti: `meters.rpy`, `investigation.rpy`, `firasat.rpy`, `gates.rpy`, `evidence.rpy`, `deduction.rpy`, `navigation.rpy`; `tuning.rpy` satu tempat angka. Berkas uji `uji_*.rpy` sudah dihapus 2026-12-07; pengujian kini manual lewat Ren'Py Launcher. |
| `game/cases/caseNN/` | Data & naskah kasus. `case01/` kasus MVP: `data.rpy`, `b0_penugasan`, `b1_briefing`, `b2_lobi`, `b2_lantai_atas`. Kasus baru = folder baru tanpa ubah mesin.                                                  |
| `game/ui/` + `game/screens.rpy` | Layar & style; `screen_papan`, `screen_survei`, `screen_analisis`, `screen_pesan`, `screen_meters`, dll. `game/ui/tokens.rpy` hasil generator.                                                         |
| `game/images/`, `game/audio/`, `game/font/` | Aset siap-build **WebP 1920×1080**; sprite `spr_zayn_default`/`spr_lily_default`; font **Inter, JetBrains Mono, Merriweather (OFL 1.1)**; setiap aset wajib catatan sumber.                                  |
| `game/script.rpy`, `game/characters.rpy`, `game/options.rpy`, `game/gui.rpy` | Titik masuk, karakter (`z`, `l`, `koordinator`, `suhendra`), preferensi/window, GUI.                                                                                                                         |
| `assets-src/`      | Aset mentah & hasil generatif (**di luar build**); catatan sumber `assets-src/ASET-SUMBER.md`.                                                                                                               |
| `design-token.json`, `tools/` | Sumber tunggal token (3 lapis) + `gen_tokens.py`; skrip bantu. **Jangan edit `game/ui/tokens.rpy` manual.**                                                                                                  |
| `docs/`            | `PRD.md`, `ARCHITECT.md`, `AGENTS.md`, `GOVERNANCE.md`, `MILESTONES.md`, `DESIGN.md`, `design/DIRECTION-berkas-mistis.md`, `intent/`.                                                                        |
| `design/`          | Berkas FigCraft `berkas-mistis.figcraft` (desain referensi).                                                                                                                                                 |

To learn more, read [docs/ARCHITECT.md](docs/ARCHITECT.md).

**Batasan web:** tanpa threading; tanpa preload latar; file >50MB tidak di-cache; audio baru berbunyi setelah interaksi pertama; UI nyaman untuk sentuh (target ≥48px) maupun mouse; lanskap 16:9. Detail di `docs/ARCHITECT.md` bagian 3 & `docs/AGENTS.md` bagian 9.

**Status:** MVP dalam pengerjaan (draf produk 0.9; milestone `docs/MILESTONES.md` draf 0.4). Belum ada klaim playtest/press; berkas uji `uji_*.rpy` sudah dihapus 2026-12-07, jadi pengujian kini manual (lint + jalur yang diubah di Ren'Py Launcher). Belum diuji penuh di build web Launcher dari lingkungan ini.

## Links

### Community

- **Repositori:** `https://github.com/FerrDxD/X-file`.
- **Kontribusi & tata kelola:** [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [docs/AGENTS.md](docs/AGENTS.md) (aturan kerja agen & kontributor), `docs/GOVERNANCE.md`, `docs/PRD.md`, `docs/ARCHITECT.md`. Prioritas bila bertentangan: `PRD.md` → `ARCHITECT.md` → `AGENTS.md`.
- Bahasa teks pemain **Indonesia**; kontributor dari luar dipersilakan mengikuti aturan canon. *(Tidak ada tautan Discord/forum eksternal yang resmi.)*

### Development Roadmap

- [docs/MILESTONES.md](docs/MILESTONES.md) — urutan pengerjaan M0…M12, status, dan "Selesai bila".
- `docs/PRD.md` bagian 15 — keputusan terbuka produk/teknis/aset (draf 0.9).

## License

- **Kode:** **GNU GPL v3** (`LICENSE`, GPL-3.0). Proyek ini open source.
- **Cerita & aset:** **lisensi terpisah & belum ditetapkan** — kode ber-GPL-3.0 **tidak** otomatis melisensikan teks cerita atau aset; jangan mengklaim lisensi lain. Kontribusi kode baru otomatis GPL-3.0.
- **Font:** **Inter, JetBrains Mono, Merriweather** di `game/font/`, **SIL Open Font License 1.1**, atribusi wajib ikut saat rilis (sumber/hash di `assets-src/ASET-SUMBER.md`). Aset lain perlu catatan sumber & lisensi jelas (`docs/GOVERNANCE.md`).
- Lihat `docs/GOVERNANCE.md` bagian 9 & 13 untuk detail.
