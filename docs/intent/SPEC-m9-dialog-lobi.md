# Spec: Dialog lobi kasus 1 — V1

Status: proposed (disusun sesuai permintaan berurutan 1-2-3; menunggu koreksi bila ada)

Source intent: `docs/intent/m9-dialog-lobi.md`

## Assumptions

1. V1 hanya mencakup **lobi**, bukan lantai atas; lantai atas menyusul setelah dialog lobi terpasang.
2. Kru sisa **tanpa label nama**; dialog mereka disampaikan lewat narasi. Keputusan pemilik proyek: mereka karakter latar.
3. Dua bukti PRD §7.5 menjadi hasil percakapan lobi: buku keluhan (`2008–2013`) dan cerita kru tentang kehilangan ±2008.
4. Firasat lobi memakai 3 entri berurutan, masing-masing punya `teks_samar` untuk ketakutan tinggi.
5. Koordinat hotspot bersifat sementara, mengikuti kanvas 1920×1080 dan batas minimum token; ditetapkan di `data.rpy` setelah label aksi final.

## Objective

Menulis dialog antar-karakter babak lobi kasus 1 lebih dulu, lalu mendaftarkan bukti, hotspot, dan firasat di `data.rpy` berdasarkan dialog tersebut. Pemain memerankan Zayn bersama Lily, mewawancarai kru sisa, dan memperoleh dua petunjuk pertama tanpa mengubah kontrak inti atau kanon.

Success criteria tertuang di bagian **Success Criteria**.

## Tech Stack

- Ren'Py **8.5.3** (versi dikunci; `docs/AGENTS.md` §4).
- Bahasa Indonesia untuk semua teks pemain; identifier mengikuti `docs/ARCHITECT.md` §4.
- Tanpa dependensi baru, tanpa threading, tanpa shader/efek berat.

## Commands

Perintah terverifikasi di mesin ini (Windows, SDK di luar repositori):

```powershell
# Lint — wajib sebelum menyerahkan perubahan
& 'C:\Users\Hype GLK\Downloads\renpy-8.5.3-sdk\renpy.exe' 'C:\berkas_mistis' lint

# Kompilasi cepat (headless: bukti keberhasilan = *.rpyc baru + tanpa errors.txt/traceback.txt)
& 'C:\Users\Hype GLK\Downloads\renpy-8.5.3-sdk\renpy.exe' 'C:\berkas_mistis' --compile

# Smoke test headless memakai label sementara dan warp (lihat Testing Strategy)
$env:SDL_VIDEODRIVER='dummy'; $env:RENPY_RENDERER='sw'; `
  & 'C:\Users\Hype GLK\Downloads\renpy-8.5.3-sdk\renpy.exe' `
    --warp 'game/<label-sementara>.rpy:2' 'C:\berkas_mistis' run
```

Build web tetap manual lewat Launcher (`Web (Beta) → Build Web Application`).

## Project Structure

| Lokasi | Isi |
|---|---|
| `game/cases/case01/b2_lobi.rpy` | Label `c01_b2_lobi` + label aksi hotspot + dialog lobi (baru) |
| `game/cases/case01/data.rpy` | `def_bukti`, `def_hotspot`, `def_firasat`, `def_analisis` kasus 1 (baru, menyusul dari dialog) |
| `game/characters.rpy` | Tidak berubah: kru sisa tanpa label nama, dialog lewat narasi |
| `game/script.rpy` | Merangkai `call c01_b2_lobi` setelah briefing (satu baris) |
| `docs/intent/` | Intent, spec, plan, dan todo M9 lobi |

Dilarang menambah fungsi atau layar baru di `cases/`. Registrasi memakai API inti yang sudah ada.

## Code Style

Contoh pola yang dipakai (`docs/ARCHITECT.md` §7.4 sudah menjadi acuan):

```renpy
label c01_lobi_buku_keluhan:
    z "Buku keluhan lama, dari jaman hotel masih buka. Hampir semuanya soal lampu dan hawa dingin."
    $ temukan_bukti("c01_keluhan_tamu")
    return
```

Konvensi: indentasi 4 spasi; label `c01_b2_lobi`, `c01_lobi_<objek>`; ID bukti `c01_<deskripsi>`; pemanggilan API inti hanya lewat statement `$` saat runtime; teks narator tanpa nama; warna/ukuran tidak ditulis langsung di dialog.

## Testing Strategy

- **Lint:** wajib, tanpa error.
- **Smoke test headless:** label sementara di `game/` memanggil `c01_b2_lobi` dengan `config.skipping = "fast"`, lalu menulis penanda ke file dan `renpy.quit()`. Bukti lulus = penanda ada dan `traceback.txt` tidak ada. Berkas sementara dihapus setelah uji.
- **Validasi hotspot:** `periksa_label_hotspot("c01_lobi")` harus lolos dalam developer mode — semua label aksi tanpa syarat harus ada.
- **Manual:** jalankan di Launcher, pastikan alur briefing → lobi → klik bukti → berkas kasus menampilkan judul/deskripsi dari dialog. Build web dan HP masuk M11, bukan V1 ini.

## Boundaries

- **Always:** ikuti PRD §7.5 dan canon `docs/AGENTS.md` 7.1–7.2; dialog mendahului data; lint sebelum selesai; tanpa petunjuk eksplisit soal pelaku, korban, atau cara jasad ditempatkan.
- **Ask first:** mengubah daftar petunjuk PRD, menambah mekanik atau kontrak `def_*`, menambah aset berlisensi belum jelas, mengganti ID yang sudah dirilis.
- **Never:** konten seksual eksplisit atau gore grafis; menyentuh `.vscode/settings.json`, `main-menu.html`, atau `game/ui/tokens.rpy`; mengedit kontrak inti; menambah fungsi/layar baru di `cases/`.

## Success Criteria

- [x] `game/cases/case01/b2_lobi.rpy` memuat dialog lobi yang bisa dimainkan dari `c01_b2_lobi`.
- [x] Label aksi hotspot memanggil `temukan_bukti()` untuk `c01_keluhan_tamu` dan `c01_kehilangan_2008`.
- [x] `game/cases/case01/data.rpy` mendaftarkan kedua bukti, hotspot lobi, dan 3 firasat lewat `def_*` yang sudah ada, tanpa mengubah tanda tangan fungsi.
- [x] `periksa_label_hotspot("c01_lobi")` lolos di developer mode.
- [x] Lint bersih dan smoke test headless tanpa traceback.
- [ ] Alur briefing → lobi → berkas kasus terbukti bisa dimainkan di Launcher. *(Menunggu uji manual pemilik proyek; lingkungan agen headless.)*

## Out of Scope (Deferred)

- Lantai atas dan wawancara lanjutan — menyusul setelah lobi.
- Riset, basement, analisis, penyelesaian, penutup — M9.5–M9.9.
- Aset final, audio, build web, dan uji HP — M10/M11.
- Mekanik baru atau perubahan kontrak inti — butuh persetujuan terpisah (R5).

## Open Questions

- Tidak ada. Keputusan pemilik proyek: kru sisa tanpa label nama, dialog lewat narasi.
