# Berkontribusi ke Berkas Mistis

Terima kasih! Proyek ini **open source** dengan **maintainer tunggal** (`docs/GOVERNANCE.md`). Kontribusi kecil & terfokus dipersilakan; pemilik proyek memegang keputusan akhir atas produk, cerita, canon, arsitektur, rilis, lisensi, dan penerimaan kontribusi.

**Aturan lengkap ada di dokumen berikut — jangan duplikasi di sini.** Prioritas bila bertentangan: `docs/PRD.md` → `docs/ARCHITECT.md` → `docs/AGENTS.md` (`AGENTS.md` akar menunjuk `docs/AGENTS.md`).

- **`docs/AGENTS.md`** — aturan kerja agen AI & kontributor (konvensi kode, canon, konten, aset, lisensi, keamanan, checklist).
- **`docs/GOVERNANCE.md`** — siapa memutuskan apa, alur, kode etik (lihat juga `CODE_OF_CONDUCT.md`), kebijakan konten & aset, lisensi, keamanan.
- **`docs/PRD.md`** — keputusan produk & canon.
- **`docs/ARCHITECT.md`** — arsitektur teknis & kontrak.
- **`docs/MILESTONES.md`** — tahapan & "Selesai bila".
- **`docs/DESIGN.md`** + `design-token.json` — sistem desain; `game/ui/tokens.rpy` dihasilkan, **jangan edit manual**.
- **`SECURITY.md`** — laporan kerentanan.

---

## 1. Sebelum mulai

- Hormati `CODE_OF_CONDUCT.md`.
- **Canon tidak boleh diubah** lewat PR biasa; perubahan canon (premis, karakter, lingkup IHM, hal yang sengaja dibiarkan misteri, ending) harus lewat `docs/GOVERNANCE.md` bagian 4. Khususnya Kasus 1: pelaku tidak diketahui, identitas korban tidak ditelusuri, cara jasad di ruang listrik tidak dijelaskan — **jangan menambah jawaban**.
- **Kasus baru / penulisan cerita**: **diskusikan dulu dengan maintainer** (`docs/GOVERNANCE.md` bagian 5.1); menyentuh canon.
- Untuk perubahan besar: buka *issue* dulu menjelaskan masalah & usulan (`docs/GOVERNANCE.md` bagian 4).
- Cari / buka issue untuk perubahan yang direncanakan.

## 2. Prasyarat

- **Ren'Py SDK 8.5.3** (versi dikunci, keputusan A9; di luar repositori). Python hanya yang dibundel Ren'Py untuk build game; **Python 3** biasa untuk skrip di `tools/`.
- Teks pemain **bahasa Indonesia**.

## 3. Alur kontribusi

1. Baca `docs/AGENTS.md`, `docs/PRD.md`, `docs/ARCHITECT.md`.
2. Buat cabang kecil, kerjakan perubahan **kecil dan terfokus**; satu PR = satu tujuan.
3. Jalankan **lint** sebelum menyerahkan. *(Lint bersih diwajibkan.)*
4. Ajukan pull request berisi: **apa yang berubah, kenapa, cara mengujinya**, catatan sumber aset bila ada.
5. Maintainer meninjau; perubahan bisa diminta revisi atau ditolak. Tidak ada janji batas waktu (proyek satu orang).
6. Setelah diterima, digabung & dicatat di *changelog*.

## 4. Perintah

| Tujuan | Perintah (PowerShell Windows) |
| --- | --- |
| Jalankan game | Buka di **Ren'Py Launcher**, atau `renpy.exe <folder-proyek>`. |
| Lint | `renpy.exe <folder-proyek> lint` → `log.txt`. |
| Kompilasi cepat | `renpy.exe <folder-proyek> --compile`. |
| Build web | **Launcher → Web (Beta) → Build Web Application** → `web.zip`. *(tidak lewat CLI)* |
| Hasilkan token | `python tools/gen_tokens.py` (`--check` validasi). |
| Uji manual | Jalankan jalur yang diubah di **Ren'Py Launcher** atau build web. Berkas uji `uji_*.rpy` sudah dihapus 2026-12-07; tidak ada lagi `call uji_mX` maupun `uji_semua`. |

## 5. Kriteria penerimaan

- Sesuai `docs/PRD.md`, `docs/ARCHITECT.md`, canon `docs/AGENTS.md`.
- **Lolos lint** & bisa dijalankan; diuji di build web bila menyentuh aset/layar.
- **Tidak merusak save lama**: ID bukti, hotspot, ending, flag, dan label lokasi yang sudah dirilis **tidak diganti nama**; yang sudah dirilis tidak dihapus.
- Mesin inti **tidak diubah** untuk menambah kasus; kasus baru = `game/cases/caseNN/`.
- **Sumber aset tercatat** & lisensinya jelas.
- Mengikuti pedoman konten (`docs/AGENTS.md` bagian 7) & `docs/GOVERNANCE.md` bagian 7.

## 6. Konvensi kode

- Indentasi **4 spasi**, tanpa tab. Teks ke pemain **Indonesia**; identifier mengikuti `docs/ARCHITECT.md`.
- **State yang berubah wajib `default`.** Konstanta definisi tidak diubah saat runtime.
- **Angka penyeimbang hanya di `game/core/tuning.rpy`.**
- **`game/ui/tokens.rpy` dihasilkan** dari `design-token.json`; ubah JSON lalu `python tools/gen_tokens.py`. Jangan edit manual.
- **Dilarang `threading` / `renpy.invoke_in_thread()`** (build web).
- **Tidak ada rahasia, kunci API, atau data pribadi** di repo.

## 7. Konten, canon & aset

- **Pedoman konten sensitif:** tema kekerasan seksual & pembunuhan **tidak eksplisit**, tanpa gore, korban diperlakukan manusia; **jangan menghapus/melemahkan peringatan konten**; tidak mengeksploitasi/merendahkan korban; tidak merendahkan agama/suku/kelompok; tidak ada gambar/data pribadi orang nyata tanpa izin (`docs/AGENTS.md` bagian 7; `docs/GOVERNANCE.md` bagian 7).
- **Koordinator IHM tidak pernah muncul fisik**, tanpa nama. **IHM swasta, lingkup supranatural.** Canon lengkap `docs/AGENTS.md`.
- **Aset**: tiap aset wajib **catatan sumber** (asal, alat/pembuat, tanggal, penyunting); aset mentah di `assets-src/`, hasil akhir **WebP** di `game/`; tidak memasukkan aset berhak cipta pihak lain tanpa lisensi jelas; catat di `assets-src/ASET-SUMBER.md`. Font pihak ketiga cek lisensi (tercatat OFL).
- **Aset generatif**: wajib **diungkapkan**, dikurasi ketat + diedit manual, catatan sumber, tidak meniru karya seniman hidup, tidak membuat wajah/kemiripan orang nyata (`docs/GOVERNANCE.md` bagian 8.2, 13).

## 8. Penggunaan AI

Kontributor boleh memakai asisten AI; **kontributor bertanggung jawab penuh** atas isi, kebenaran, kepatuhan lisensi, & kesesuaian canon. Konten yang **dihasilkan atau sangat dibantu AI** (aset & teks cerita terutama) **wajib diungkapkan** di PR. Agen AI mengikuti `docs/AGENTS.md`, termasuk larangan mengubah canon & menambah klaim lisensi. Maintainer boleh menolak kontribusi jelas tanpa tinjauan manusia (`docs/GOVERNANCE.md` bagian 13).

## 9. Asal-usul kontribusi (DCO, Usulan)

(Usulan) Gunakan **Developer Certificate of Origin (DCO)**: menyatakan kamu berhak menyumbangkan kontribusi & setuju dirilis di bawah lisensi proyek (mis. `git commit -s`). Lebih ringan daripada CLA (`docs/GOVERNANCE.md` bagian 5.4, 14). Status **(Usulan)/Belum diputuskan**.

## 10. Lisensi kontribusi

- **Kode** (Ren'Py `game/`, `tools/`): **GNU GPL v3** (`LICENSE`). Kontribusi kode baru otomatis GPL-3.0.
- **Cerita & aset**: lisensi **belum ditetapkan**; **jangan menambahkan klaim lisensi**, jangan mengubah `LICENSE`, jangan menambah header lisensi tanpa keputusan maintainer (`docs/GOVERNANCE.md` bagian 9, 14; `docs/AGENTS.md` bagian 13).
- Lihat `docs/GOVERNANCE.md` & `docs/AGENTS.md` bagian 13 untuk detail; bukan nasihat hukum.

---

Punya pertanyaan atau menemukan kontradiksi antar dokumen? **Tanya maintainer; jangan memilih sendiri** (`docs/AGENTS.md` bagian 11). Kanal kontribusi resmi **(Belum diputuskan)**; lihat `docs/GOVERNANCE.md` bagian 14.
