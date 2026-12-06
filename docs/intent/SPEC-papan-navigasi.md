# Spec: Papan navigasi utama — V2

Status: V1 disetujui pemilik proyek 2026-12-02 (empat keputusan dijawab langsung). V2 diimplementasikan 2026-12-02 memakai kebebasan yang diberikan pemilik ("bebas deh, silakan mulai"); V2 hanya mengubah tampilan dan menambah satu pintu masuk ke layar pesan yang sudah ada. Pembukaan progresif 2026-12-06 (keputusan pemilik): lokasi bersyarat yang belum terbuka **disembunyikan** dari papan sampai syaratnya terpenuhi — polaroid terkunci dan `daftar_lokasi_terkunci()` dihapus.

Acuan: `docs/PRD.md` §6–§7, `docs/ARCHITECT.md` §4/§7, `docs/DESIGN.md`, `navigasi_utama.html` (referensi suasana saja).

## Objective

Menyediakan satu layar papan investigasi sebagai navigasi utama setelah prolog: pemain memilih lokasi, membuka berkas kasus, dan membuka analisis bukti dari satu tempat. Papan tidak menggantikan layar survei per lokasi; ia membungkusnya.

## Tambahan V2 — meja investigasi

V1 menampilkan kartu sticky-note dan bar tombol. V2 menggantinya dengan objek di atas meja, semuanya dari `Solid`/`frame` tanpa aset:

- **Polaroid lokasi**: satu polaroid per lokasi dari `daftar_lokasi()`, posisi dari data kasus; klik membuka label lokasi. Lokasi bersyarat yang belum terbuka **disembunyikan** dari papan sampai syaratnya terpenuhi (pembukaan progresif, keputusan pemilik proyek 2026-12-06); tidak ditampilkan sebagai polaroid terkunci, supaya pemain tidak bisa menyimpulkan lokasi misteri dari lokasi yang terkunci.
- **Buku dua halaman**: halaman kiri membuka `screen analisis` (nonaktif selama `ANALISIS[kasus]` kosong); halaman kanan hanya membaca `hasil_analisis` ("Belum ada simpulan"/Benar/Sebagian/Salah).
- **Perkamen berkas**: membuka `screen berkas`; menampilkan jumlah bukti yang sudah ditemukan.
- **Ponsel pesan**: membuka `screen pesan` yang sudah ada lewat `PAPAN_PESAN`; menampilkan jumlah catatan dan titik amber bila ada pesan.
- **Stempel progres**: stempel crimson berisi "C01" dan jumlah bukti.
- **Catatan tugas**: sticky note berisi pengingat mekanik (bukan teks cerita).
- **Denah hotel**: garis `Solid` samar di kertas sebagai latar, bukan gambar.
- **Tanpa bayangan**: tumpukan kertas memakai lembar `paper-border` yang digeser; rotasi kecil hanya pada isi visual, area sentuh tombol tetap persegi.

Protokol baru: `PAPAN_PESAN = "pesan"` di `core/navigation.rpy` (masuk `PAPAN_ID_CADANGAN`); loop papan memanggil `call screen pesan`. Tidak ada mekanik baru.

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

Di luar lingkup: node lokasi yang belum ada (lantai atas, riset, basement) tidak didaftarkan sebagai placeholder palsu; papan hanya menampilkan lokasi yang terdaftar, dan lokasi bersyarat disembunyikan sampai terbuka. Analisis tampil nonaktif sampai `ANALISIS["c01"]` didaftarkan (M9.7).

## Kontrak baru

`core/navigation.rpy` (init -40):

```python
def_lokasi(id, nama, label, posisi, syarat=None)
daftar_lokasi()
periksa_label_lokasi()
```

Konstanta protokol papan: `PAPAN_BERKAS`, `PAPAN_ANALISIS`, `PAPAN_PESAN`, `PAPAN_KELUAR` (nilai kawat tetap `"berkas"`, `"analisis"`, `"pesan"`, `"keluar"`; `def_lokasi` menolak id itu).

`label papan_navigasi(kasus="c01")`:

- `PAPAN_KELUAR` → `return`.
- `PAPAN_BERKAS` → `call screen berkas`, lalu kembali ke papan.
- `PAPAN_PESAN` → `call screen pesan`, lalu kembali ke papan.
- `PAPAN_ANALISIS` → `call screen analisis(kasus)`; bila layar mengembalikan `SURVEI_BERKAS`, buka berkas lalu kembali.
- id lokasi → `on_aksi_investigasi()`, `call expression LOKASI[id]["label"]`, lalu kembali ke papan.

## Struktur tampilan

- Latar ink; papan kertas 1600×840 dengan bingkai dan garis denah samar.
- Judul `PAPAN INVESTIGASI` + subjudul kasus, stempel progres "C01"/jumlah bukti, dan catatan tugas.
- Polaroid lokasi dari `daftar_lokasi()` di atas denah; lokasi bersyarat yang belum terbuka disembunyikan (pembukaan progresif, 2026-12-06).
- Buku dua halaman (analisis + status simpulan) di kiri bawah.
- Perkamen berkas di kanan bawah; ponsel pesan di sisi kanan.
- Tombol kembali di kiri atas (keluar dari papan).
- Meteran tetap tampil lewat overlay `layar_meteran` yang sudah ada.

## Acceptance criteria

- [x] `def_lokasi` menolak id cadangan dan id ganda.
- [x] `periksa_label_lokasi()` gagal keras di developer mode bila label lokasi hilang.
- [x] Papan menampilkan lokasi dari data, bukan literal di layar.
- [x] Klik lokasi memanggil label babak dan menambah satu aksi investigasi.
- [x] Berkas bisa dibuka dari papan; analisis nonaktif selama `ANALISIS` kosong.
- [x] V2: polaroid lokasi aktif/terkunci, buku dua halaman, perkamen berkas, ponsel pesan, stempel progres, catatan tugas, dan denah dibangun dari token; tanpa aset dan bayangan.
- [x] V2: ponsel membuka layar `pesan` lewat `PAPAN_PESAN`; pesan/berkas/analisis kembali ke papan.
- [x] V2: simpulan terakhir ditampilkan dari `hasil_analisis`, tidak dihitung ulang oleh layar.
- [x] Prolog berakhir di papan, bukan langsung di lobby; lobby tidak mengulang intro saat kembali.
- [x] V1: lint bersih; smoke test headless saat V1 membangun layar tanpa traceback.
- [x] V2: lint bersih (34 layar, analisis layar lolos).
- [x] 2026-12-06: pembukaan progresif — `semua_bukti_lokasi()` di `core/gates.rpy`, `c01_lantai_atas` (stub) terbuka setelah semua bukti lobi, lokasi bersyarat yang belum terbuka disembunyikan dari papan, lint bersih.
- [ ] V2: uji runtime headless — renderer `dummy`/`sw` berhenti di inisialisasi pada lingkungan agen 2026-12-02; menunggu mesin pemilik.
- [ ] Uji visual di Launcher (ukuran polaroid, keterbacaan, posisi objek dan area sentuh) — menunggu pemilik proyek; lingkungan agen headless.
- [x] Tidak menyentuh `.vscode/settings.json`, `main-menu.html`, `game/ui/tokens.rpy`.

## Risiko

| Risiko | Mitigasi |
|---|---|
| Layar baru dianggap mekanik baru (R5) | Sudah disetujui pemilik; kontrak dicatat di `ARCHITECT.md` 7.10 |
| Papan kosong karena baru satu lokasi | Tampilkan hanya lokasi nyata; jangan mengarang node |
| Intro lobby terulang | Flag `c01_lobi_diperkenalkan` di `core/state.rpy` |
| `ANALISIS` kosong saat tombol diklik | Tombol `sensitive (kasus in ANALISIS)` |
| Koordinat kartu bertabrakan saat lokasi bertambah | Posisi disimpan di data kasus; mudah disusun ulang |
