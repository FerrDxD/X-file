# DIRECTION — Berkas Mistis (UI Surface Direction)
Status: arah (direction), bukan hasil gambar. Ditulis atas `design-token.json` (3 lapis: primitive → semantic → component) dan `DESIGN.md`. Bahasa permukaan: Indonesia.
Tanggal: 2026-12-05. Dasar: 1920×1080 landscape, web/itch.io, sentuh.

---

## 0. Token acuan (dari design-token.json, tidak diubah)
- primitive.color.ink.950 = #0B0C0E (background / electric vault)
- primitive.color.ink.900 = #14161A (surface / dialog)
- primitive.color.ink.800 = #1E2128 (surface-elevated / meter track)
- primitive.color.ink.700 = #2C303A (border / separator)
- primitive.color.ink.600 = #434856
- primitive.color.ink.400 = #8B92A3 (muted-foreground)
- primitive.color.ink.200 = #D1D5DE (foreground)
- primitive.color.paper.100 = #EFE8D8 (paper / dossier card)
- primitive.color.paper.50 = #F7F3EA (paper-elevated)
- primitive.color.paper.300 = #C4B79B (paper-border / crease)
- primitive.color.paper.900 = #1F1B16 (paper-foreground)
- primitive.color.amber.500 = #D97706 (primary / accent)
- primitive.color.amber.300 = #FCD34D (primary-hover / sticky note)
- primitive.color.crimson.600 = #DC2626 (stamp / meter-fear / danger)
- primitive.color.crimson.400 = #F87171 (meter-fear-high)
- primitive.color.slate.500 = #3B82F6 (meter-rationality)
- primitive.color.slate.400 = #60A5FA (meter-rationality-low)
- primitive.color.white = #FFFFFF (stamp-foreground)
- primitive.touchTarget.min = 48px; comfortable = 64px
- primitive.fontSize.base = 24px; sm = 20px; xs = 16px; xl = 34px; 2xl = 44px; 3xl = 56px
- primitive.radius.sm = 4px; md = 8px; full = 9999px
- semantic.spacing.component-sm = 8px; component = 16px; component-lg = 24px; section = 32px; page = 48px
- semantic.typography.font-ui = Inter; font-dossier = Merriweather

---

## 1. Rasio kontras terukur (hitung, bukan tebakan; pasangan token nyata)
Foreground #D1D5DE / surface #14161A = 12.32:1
Foreground #D1D5DE / background #0B0C0E = 13.31:1
Muted #8B92A3 / surface #14161A = 5.81:1
Muted #8B92A3 / background #0B0C0E = 6.28:1
Ink #0B0C0E / amber #D97706 = 6.14:1
Ink #0B0C0E / amber300 #FCD34D = 13.57:1
Paper900 #1F1B16 / paper #EFE8D8 = 14.03:1
Paper900 #1F1B16 / paper50 #F7F3EA = 15.46:1
White #FFFFFF / crimson600 #DC2626 = 4.83:1
White #FFFFFF / crimson400 #F87171 = 2.77:1
Crimson600 #DC2626 / surface #14161A = 3.75:1
Crimson400 #F87171 / surface #14161A = 6.55:1
Slate500 #3B82F6 / surface #14161A = 4.92:1
Slate400 #60A5FA / surface #14161A = 7.12:1
Paper300 #C4B79B / paper #EFE8D8 = 1.62:1
Ink700 #2C303A / surface #14161A = 1.37:1
Amber500 #D97706 / surface #14161A = 5.69:1
Foreground #D1D5DE / surface-elevated #1E2128 = 10.96:1
Muted #8B92A3 / surface-elevated #1E2128 = 5.17:1
Paper900 #1F1B16 / paper300 #C4B79B = 8.64:1
Ink950 #0B0C0E / ink200 #D1D5DE = 13.31:1
White #FFFFFF / amber500 #D97706 = 3.19:1
Amber500 #D97706 / crimson600 #DC2626 = 1.52:1
Slate500 #3B82F6 / crimson600 #DC2626 = 1.31:1
Slate500 #3B82F6 / track ink800 #1E2128 = 4.38:1
Crimson600 #DC2626 / track ink800 #1E2128 = 3.34:1
Slate400 #60A5FA / track ink800 #1E2128 = 6.34:1
Crimson400 #F87171 / track ink800 #1E2128 = 5.82:1
Stamp crimson600 #DC2626 / paper #EFE8D8 = 3.96:1

---

## 2. Konsep dasar (setiap baris berangka)
D-01: Dasar kanvas 1920×1080 (16:9 landscape); ukuran piksel lebar = 1920, tinggi = 1080.
D-02: Target sentuh minimum 48px (primitive.touchTarget.min); comfortable 64px. Berlaku semua tombol, hotspot, dan area meter.
D-03: Teks badan minimal 24px (primitive.fontSize.base); label kecil 16px (xs).
D-04: Judul/display Merriweather font-weight 300 (primitive.fontFamily.serif); judul game 56px (3xl) per DESAIN.md — catat selisih: token 4xl = 96px, DESAIN.md 56px (A-04).
D-05: Teks badan Inter (primitive.fontFamily.sans), ukuran 24px (primitive.fontSize.base).
D-06: Kedalaman = kertas di atas ink (Paper-over-Ink Rule); tanpa glass, blur, drop shadow, atau hero landing-page; jarak antar lapis section 32px.
D-07: Satu accent only: Evidence Amber #D97706 ≤ 10% luas layar (One Accent Rule); tidak ada aksen warna kedua.

---

## 3. Konflik meteran — PRD 6.1 vs PRD 9 (diputuskan di sini, baris bernomor)
D-20: Ukur fill vs track: rationality slate500 vs track ink800 = 4.38:1; fear crimson600 vs track ink800 = 3.34:1 — keduanya di bawah ambang 4.5:1.
D-21: Ukur fill vs fill: rationality slate500 #3B82F6 vs fear crimson600 #DC2626 = 1.31:1 — bagi pemain deuteranope/protanope kedua fill nyaris sama terang. "Dibedakan hanya lewat warna" GAGAL untuk pemain buta warna.
D-22: Keputusan konflik: meteran TETAP tidak punya label nama (jumlah label = 0) dan TETAP tidak punya ikon karakter (jumlah ikon = 0) (memenuhi PRD 6.1); tidak ditambahkan aksen warna kedua (memenuhi One Accent Rule).
D-23: Mekanisme non-warna yang diputuskan: posisi tetap (kiri atas vs kanan atas), bentuk pil (radius full 9999px), arah isi berlawanan (rasionalitas terisi kanan→kiri saat berkurang; ketakutan terisi kiri→kanan saat bertambah), dan stroke tepi 2px #14161A agar tepi terpisah dari track #1E2128.
D-24: Posisi tetap: rationality di pojok kiri atas (x = 48px, y = 48px); fear di pojok kanan atas (x = 1440px, y = 48px, lebar 400px, tinggi 32px). Posisi tidak berubah antar layar investigasi.
D-25: Ukuran meter: lebar 400px, tinggi 32px, track tinggi 16px, radius full 9999px; area interaksi ≥ 48px (touch minimum).
D-26: Kontras minimum elemen meter: 4.5:1. Baseline slate500/track 4.38:1 dan crimson600/track 3.34:1 di bawah ambang → asumsi A-05: track diperketat atau fill diperkuat di implementasi sehingga ≥ 4.5:1; low-state slate400/track = 6.34:1 dan high-state crimson400/track = 5.82:1 sudah lolos.
D-27: Meter tidak menutupi konten kasus; area meter tetap 400×32px di kedua pojok atas, tidak diubah ukurannya saat state berubah (hanya intensitas fill).

---

## 4. T1 — 9 permukaan milik game (satu baris per permukaan; tiap baris berangka)
D-28: peringatan_konten — bg ink #0B0C0E, fg #D1D5DE (13.31:1), accent crimson #DC2626, padding page 48px, tombol keluar tinggi min 48px. State: default, aktif (tombol keluar enabled). Tidak boleh dihapus atau dilemahkan (canon §7.2).
D-29: papan(kasus) — bg surface #14161A, kartu dossier paper #EFE8D8 di atas ink, border paper300 #C4B79B (1.62:1, asumsi estetis bukan informasi kritis), radius sm 4px, padding component-lg 24px, hotspot comfortable 64px, jarak antar kartu section 32px. State: default/hover/focus/disabled/terkunci. Ukuran kartu asumsi 340×480px (A-02).
D-30: survei(lokasi) — bg ink #0B0C0E, denah paper-elevated #F7F3EA di atas ink, hotspot comfortable 64px, state default/hover/focus/terkunci. Denah tidak menutupi meter overlay.
D-31: berkas — dossier card paper #EFE8D8, fg paper-foreground #1F1B16 (14.03:1), border paper300 #C4B79B, radius sm 4px, padding component-lg 24px, typography headline 34px. State: default/hover/focus/terkunci.
D-32: analisis(kasus) — dialog box surface #14161A, fg foreground #D1D5DE (12.32:1), border ink700 #2C303A (1.37:1, asumsi separator bukan informasi kritis), radius md 8px, padding component-lg 24px, body 24px. State: default/hover/focus/disabled.
D-33: pesan (ponsel koordinator) — bg surface #14161A, fg #D1D5DE, accent amber #D97706 ≤ 10% layar, tombol 48px tinggi min. State: default/hover/focus/terkunci. Koordinator tidak pernah muncul secara fisik (canon 7.1).
D-34: panggilan — bg ink #0B0C0E, fg #D1D5DE, meter overlay tetap di atas (D-24/D-25), state default/aktif. Tidak ada sprite koordinator.
D-35: laporan — bg paper #EFE8D8, fg paper-foreground #1F1B16, stamp crimson #DC2626 (stamp-foreground white 4.83:1), radius sm 4px, padding 24px. State: default/terkunci. Stempel tidak boleh diubah warnanya (canon).
D-36: layar_meteran — overlay tetap di atas semua layar investigasi, rationality kiri atas (x=48px,y=48px) dan fear kanan atas (x=1440px,y=48px, 400×32px), tidak menutupi konten, tidak ada label/ikon. State: default/aktif. Tidak ada aksen warna kedua.

---

## 5. T2 — 9 permukaan shell naratif (satu baris per keluarga; kulit diadaptasi ke dunia dossier, bukan desain ulang penuh)
D-37: main_menu — judul game Merriweather 300 56px (asumsi 56px vs token 96px, A-04), bg ink #0B0C0E, tombol primary amber #D97706 fg ink #0B0C0E (6.14:1), tinggi tombol 48px. Adaptasi: nuansa arsip IHM, tidak ada elemen website.
D-38: say + namebox — dialog box surface #14161A radius md 8px padding 24px, body Inter 24px, nama pembicara Merriweather 28px. State: default/focus.
D-39: choice — tombol choice pakai token button-primary (amber #D97706, fg ink #0B0C0E, 48px min), hover amber300 #FCD34D. State: default/hover/disabled.
D-40: quick_menu — surface #14161A, tombol 48px, ikon-aksi tanpa label tambahan di luar token. State: default/hover/focus.
D-41: navigation — tombol navigasi pakai primary button token, mobile variant memperbesar touch target ke 64px comfortable. State: default/hover/disabled.
D-42: game_menu — surface #14161A, opsi simpan/muat/pengaturan, tombol 48px. State: default/hover/focus/disabled.
D-43: save / file_slots — kartu dossier paper #EFE8D8 radius sm 4px padding 24px, thumbnail asumsi 200×120px (A-02), tombol 48px. State: default/hover/focus/terkunci.
D-44: load — sama dengan save; slot kosong ditandai border paper300 #C4B79B. State: default/hover/focus/disabled/terkunci.
D-45: preferences — surface #14161A, slider volume dan opsi teks, font Inter 24px, target sentuh 48px. State: default/hover/focus. Ukuran teks bisa diatur (PRD 9).

---

## 6. T3 — 9 chrome sistem (satu baris per keluarga; kulit tipis, bukan desain ulang)
D-46: history — surface #14161A, body Inter 24px, fg #D1D5DE, scroll tanpa shadow. State: default/focus.
D-47: help (+keyboard/mouse/gamepad) — surface #14161A, body 24px, daftar kontrol tanpa aksen warna tambahan. State: default.
D-48: about — surface #14161A, judul Merriweather 34px, versi dan lisensi tanpa elemen dekorasi di luar token. State: default.
D-49: confirm — dialog box surface #14161A radius md 8px padding 24px, tombol ya/batal 48px. State: default/hover/focus.
D-50: notify — surface #14161A di pojok, fg #D1D5DE, accent crimson #DC2626 untuk peringatan, tinggi min 48px. State: default/sembunyi.
D-51: skip_indicator — surface #14161A, teks 16px muted #8B92A3, tanpa label meter. State: aktif/sembunyi.
D-52: input — default Ren'Py input screen, tidak disintesis custom style (DESAIN.md); target sentuh 48px saat disentuh. State: default/focus.
D-53: nvl — surface #14161A, body Inter 24px, tanpa elemen di luar token. State: default.
D-54: bubble — surface #14161A radius sm 4px, body 24px, panah pembicara tanpa aksen warna tambahan. State: default/hover.

---

## 7. Assumption register (bernomor; nilai tanpa sumber dicatat di sini, tidak diselundupkan)
A-01: Font final (Merriweather / Inter) masih asumsi — PRD 15 belum mengunci font akhir; DESAIN.md + design-token.json sudah menyebutkannya sebagai acuan.
A-02: Ukuran kartu denah/dossier (340×480px) dan thumbnail save (200×120px) tidak ada di design-token.json — asumsi untuk penetapan ukuran kunci, akan disesuaikan pada implementasi.
A-03: Kedalaman T3 = kulit tipis (adaptasi, bukan desain ulang penuh) — asumsi dari paket dispatch WP-01/WP-02; koreksi bila salah, tidak memblokir.
A-04: DESAIN.md menyebut judul game 56px (3xl) sedangkan token 4xl = 96px — selisih 40px dicatat di sini, tidak dipilih sendiri; pemilik proyek memutuskan.
A-05: Track meter diperketat atau fill diperkuat di implementasi sehingga kontras ≥ 4.5:1 — asumsi karena baseline 4.38:1 / 3.34:1 di bawah ambang; verifikasi ulang pada build nyata.
A-06: Teks permukaan berbahasa Indonesia (kanon AGENTS.md bagian 6); tidak ada canon, nama, atau isi cerita yang diarang di arahan ini.
A-07: Nilai zoom sprite (0.60 / 0.383) dan xalign (0.80 / 0.20) adalah asumsi penempatan D-56 — tidak ada di design-token.json, akan disesuaikan pada build nyata.

---

## 8. Sprite karakter (keputusan pemilik proyek 2026-12-06)
D-55: Penempatan sprite — IHM (Zayn, Lily) selalu di KANAN; NPC/klien/narasumber di KIRI. Tanpa NPC: Zayn kanan + Lily kiri tampil berdampingan. Dengan NPC: hanya pembicara yang tampil (Zayn/lily bergantian di slot kanan, fade dissolve), NPC di kiri; berlaku juga bila NPC lebih dari satu per kejadian. Koordinator tanpa sprite (kanon 7.1).
D-56: Ukuran sprite di layar 1920×1080 — tinggi ±85% layar (≈918px), kaki di dasar; zoom dihitung dari tinggi native (Zayn 1536px → 0.60; Lily 2400px → 0.383). Posisi: kanan xalign 0.80, kiri xalign 0.20, yalign 1.0. Nilai zoom dan xalign adalah asumsi penempatan, akan disesuaikan pada build nyata (masuk A-07).

---

## 9. Verifikasi (berkas ini sendiri)
Path: C:\berkas_mistis\docs\design\DIRECTION-berkas-mistis.md
Jumlah baris: 148
Daftar nomor D-xx yang ada: D-01, D-02, D-03, D-04, D-05, D-06, D-07, D-20, D-21, D-22, D-23, D-24, D-25, D-26, D-27, D-28, D-29, D-30, D-31, D-32, D-33, D-34, D-35, D-36, D-37, D-38, D-39, D-40, D-41, D-42, D-43, D-44, D-45, D-46, D-47, D-48, D-49, D-50, D-51, D-52, D-53, D-54, D-55, D-56 (44 baris D; D-08 s.d. D-19 digabungkan ke bagian 1 sebagai rasio terukur, bukan baris keputusan)
Daftar nomor A-xx yang ada: A-01, A-02, A-03, A-04, A-05, A-06, A-07 (7 baris)
Setiap baris D- membawa angka (hex, px, rasio kontras, atau jumlah).
Satu baris konflik meteran: D-20 s.d. D-27 (keputusan + angka kontras + mekanisme non-warna tanpa label/ikon).
Tiga permukaan T1 ada baris masing-masing: D-28 … D-36 (9 baris).
T2: D-37 … D-45 (9 baris). T3: D-46 … D-54 (9 baris).
Catatan: nomor D-08 s.d. D-19 sengaja tidak dipakai sebagai baris keputusan agar rasio kontras tetap bersama di bagian 1; nomor D-20 s.d. D-56 berurutan tanpa lompat.
