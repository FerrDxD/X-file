# Spec: Papan navigasi utama — V1

Status: disetujui pemilik proyek 2026-12-02 (empat keputusan dijawab langsung).

Acuan: `docs/PRD.md` §6–§7, `docs/ARCHITECT.md` §4/§7, `docs/DESIGN.md`, `navigation_utama.html` (referensi suasana saja).

## Objective

Menyediakan satu layar papan investigasi sebagai navigasi utama setelah prolog: pemain memilih lokasi, membuka berkas kasus, dan membuka analisis bukti dari satu tempat. Papan tidak menggantikan layar survei per lokasi; ia membungkusnya.

## Keputusan yang sudah dikonfirmasi

1. **Papan + survei per lokasi.** Klik lokasi membuka label babak lokasi, yang tetap memakai `call investigasi_lokasi`. Mekanik lama tidak diubah.
2. **Gaya mengikuti `DESIGN.md`.** Kertas di atas ink, tanpa bayangan, aksen Evidence Amber, font proyek (Merriweather/Inter). Mockup HTML hanya acuan tata letak, bukan palet/font.
3. **Pindah lokasi dihitung satu aksi investigasi.** `on_aksi_investigasi()` dipanggil sekali saat masuk lokasi, sesuai PRD (pergantian area dihitung).
4. **Mockup tidak lengkap** (terpotong di baris 161); tidak ditunggu. Papan dirancang dari token proyek.

## Ruang lingkup V1

- Layar `papan(kasus)` di `game/ui/screen_papan.rpy`.
- Registry lokasi + loop navigasi di `game/core/navigation.rpy`.
- Data lokasi lobby di `game/cases/case01/data.rpy`.
- Alur `label start`: prolog (b0 + b1) → `call papan_navigasi("c01")`.
- Lobby tidak mengulang dialog pembuka saat dikunjungi lagi (flag `c01_lobi_diperkenalkan`).

Di luar lingkup: node lokasi yang belum ada (lantai atas, riset, basement) tidak didaftarkan sebagai placeholder palsu; papan hanya menampilkan lokasi yang benar-benar bisa dibuka. Analisis tampil nonaktif sampai `ANALISIS["c01"]` didaftarkan (M9.7).

## Kontrak baru

`core/navigation.rpy` (init -40):

```python
def_lokasi(id, nama, label, posisi, syarat=None)
daftar_lokasi()
periksa_label_lokasi()
```

Konstanta protokol papan: `PAPAN_BERKAS`, `PAPAN_ANALISIS`, `PAPAN_KELUAR` (nilai kawat tetap `"berkas"`, `"analisis"`, `"keluar"`; `def_lokasi` menolak id itu).

`label papan_navigasi(kasus="c01")`:

- `PAPAN_KELUAR` → `return`.
- `PAPAN_BERKAS` → `call screen berkas`, lalu kembali ke papan.
- `PAPAN_ANALISIS` → `call screen analisis(kasus)`; bila layar mengembalikan `SURVEI_BERKAS`, buka berkas lalu kembali.
- id lokasi → `on_aksi_investigasi()`, `call expression LOKASI[id]["label"]`, lalu kembali ke papan.

## Struktur tampilan

- Latar ink; papan kertas 1600×840 dengan bingkai.
- Judul `PAPAN INVESTIGASI` + subjudul kasus.
- Kartu lokasi dari `daftar_lokasi()`: pin crimson, nama, status "Buka lokasi".
- Bar aksi bawah: Berkas Kasus, Analisis Bukti (nonaktif bila kasus belum terdaftar), Menu.
- Tombol kembali di kiri atas (keluar dari papan).
- Meteran tetap tampil lewat overlay `layar_meteran` yang sudah ada.

## Acceptance criteria

- [x] `def_lokasi` menolak id cadangan dan id ganda.
- [x] `periksa_label_lokasi()` gagal keras di developer mode bila label lokasi hilang.
- [x] Papan menampilkan lokasi dari data, bukan literal di layar.
- [x] Klik lokasi memanggil label babak dan menambah satu aksi investigasi.
- [x] Berkas bisa dibuka dari papan; analisis nonaktif selama `ANALISIS` kosong.
- [x] Prolog berakhir di papan, bukan langsung di lobby; lobby tidak mengulang intro saat kembali.
- [x] Lint bersih; smoke test headless membangun layar tanpa traceback.
- [ ] Uji visual di Launcher (ukuran kartu, keterbacaan, posisi tombol) — menunggu pemilik proyek; lingkungan agen headless.
- [x] Tidak menyentuh `.vscode/settings.json`, `main-menu.html`, `game/ui/tokens.rpy`.

## Risiko

| Risiko | Mitigasi |
|---|---|
| Layar baru dianggap mekanik baru (R5) | Sudah disetujui pemilik; kontrak dicatat di `ARCHITECT.md` 7.10 |
| Papan kosong karena baru satu lokasi | Tampilkan hanya lokasi nyata; jangan mengarang node |
| Intro lobby terulang | Flag `c01_lobi_diperkenalkan` di `core/state.rpy` |
| `ANALISIS` kosong saat tombol diklik | Tombol `sensitive (kasus in ANALISIS)` |
| Koordinat kartu bertabrakan saat lokasi bertambah | Posisi disimpan di data kasus; mudah disusun ulang |
