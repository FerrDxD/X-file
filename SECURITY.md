# Kebijakan Keamanan

## Status

Lihat `docs/GOVERNANCE.md` bagian 10. **Kanal pelaporan keamanan/privasi belum ditetapkan** (`docs/GOVERNANCE.md` bagian 14 butir 3). `[KONTAK KEAMANAN — TETAPKAN SEBELUM DIRILIS]`. **Jangan mengarang kontak;** pemilik proyek mengisinya. Pemilik proyek **tidak menjamin** waktu respons; proyek dikelola satu orang (`docs/GOVERNANCE.md` bagian 2).

---

## Lingkup & model ancaman (ringkas)

**Berkas Mistis** adalah **visual novel web (HTML5/Ren'Py)** yang berjalan di browser. **Bukan layanan online**: secara bawaan **tidak ada backend, tidak mengumpulkan data pribadi pemain, tidak ada analitik/pemberi pelacakan**. Save & *persistent* disimpan di **penyimpanan lokal browser** pemain; data bisa hilang bila data situs dihapus (`docs/GOVERNANCE.md` bagian 10). **Jangan menambahkan analitik/pemberi pelacakan tanpa keputusan maintainer.** **Jangan meng-commit rahasia, kunci API, kredensial, atau data pribadi** (`docs/AGENTS.md` bagian 14; `docs/GOVERNANCE.md` bagian 10).

## Apa yang kami anggap kerentanan

Bila proyek menyajikan build web atau alat yang menjalankan kode, keamanan tetap relevan. Contoh area yang kami pedulikan:
- **Eksekusi kode / injeksi skrip** dari konten yang tidak dipercaya (teks cerita, aset, `web.zip`, JSON token, kontribusi).
- **XSS / injeksi** di build web Ren'Py atau `docs`.
- **Kebocoran data pribadi / rahasia / kunci** di repo, build, log, atau komit; kebocoran penyimpanan lokal.
- **Pemanipulan save/persistent** yang membocorkan data atau merusak integritas (bukan perlindungan anti-cheat; kompatibilitas save: ID tidak diganti nama).
- **Penulisan ulang riwayat / perubahan file build** tanpa otorisasi; **denial of service** trivial pada alat di `tools/`.
- Kerentanan pada **dependensi** Ren'Py / pustaka pihak ketiga; periksa pemberitahuan lisensinya saat build rilis (`docs/GOVERNANCE.md` bagian 9 butir 5). Build web **tidak** mendukung threading.

**Bukan kerentanan:** konten horor/tema sensitif yang disengaja; hal yang sengaja dibiarkan misteri (pelaku/korban/jasad Kasus 1); peringatan konten wajib yang tidak boleh dihapus.

## Cara melaporkan

**Jangan buka issue publik untuk kerentanan yang belum diperbaiki.** Laporkan **secara pribadi** ke kanal keamanan resmi di `[KONTAK KEAMANAN — TETAPKAN]` (`docs/GOVERNANCE.md` bagian 10). Kanal **belum ditetapkan**; pemilik proyek harus mengisi sebelum repositori dipublikasikan. Jangan mempublikasikan rincian eksploitasi di issue/diskusi publik. Jika menemukan **rahasia/kunci** yang ter-commit, jangan salin; laporkan & minta rotasi.

**Sertakan** (bila aman untuk dibagi):
- Deskripsi kerentanan & **dampak**; **langkah reproduksi** (versi Ren'Py 8.5.3, OS, browser, bagian `game/`/`docs`, versi build).
- Bukti konsep minimal; **tanpa data pribadi/rahasia**; jangan menyertakan data pribadi orang lain.
- Saran perbaikan opsional.

## Komitmen pelapor & pemilik

- **Kerahasiaan & tidak ada pembalasan** (dokumen ini tidak menjamin melampaui yang tertulis di GOVERNANCE; tidak ada jaminan hukum; bukan nasihat hukum). Laporan yang baik-maksud kami hargai.
- Kami meminta waktu wajar untuk memverifikasi & memperbaiki; pengungkapan terkoordinasi dianjurkan.
- **Jangan melakukan tindakan kehancuran/hukum**; jangan mengeksploitasi pihak lain; uji hanya pada penyiapan sendiri.
- Laporan **keamanan** bukan kode etik — lihat `CODE_OF_CONDUCT.md`. Pelanggaran kode etik dilaporkan via kanal kode etik, bukan keamanan.

## Lisensi & atribusi

Kode **GPL-3.0** (`LICENSE`); cerita & aset lisensi belum ditetapkan; font pihak ketiga **OFL 1.1** attribution wajib (`docs/GOVERNANCE.md` bagian 9; `assets-src/ASET-SUMBER.md`; `docs/AGENTS.md` bagian 13). Tidak ada perubahan hukum lisensi lewat laporan keamanan. Bukan nasihat hukum.

## Riwayat

Tidak ada kanal pelaporan resmi ditetapkan saat ini. Sebelum rilis publik, pemilik proyek harus memutuskan kontak keamanan (`docs/GOVERNANCE.md` bagian 14 butir 3) dan mengaktifkan mekanisme privat (mis. GitHub Private Security Advisories) — **keputusan pemilik**, bukan diklaim di sini.
