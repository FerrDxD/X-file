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
- primitive.color.amber.700 = #92400E (accent-on-paper / teks aksi di atas kertas; shade keluarga amber, bukan aksen kedua)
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
Amber500 #D97706 / paper #EFE8D8 = 2.61:1 (gagal 4.5:1 — alasan teks aksi memakai amber700)
Amber700 #92400E / paper #EFE8D8 = 5.81:1
Amber700 #92400E / paper50 #F7F3EA = 6.40:1
Ink600 #434856 / paper #EFE8D8 = 7.48:1
Ink400 #8B92A3 / paper #EFE8D8 = 2.55:1 (gagal — alasan halaman buku nonaktif memakai ink600)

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
D-23: Mekanisme non-warna yang diputuskan: posisi tetap (kiri atas vs kanan atas), bentuk pil (radius full 9999px), arah isi berlawanan (rasionalitas terisi kanan→kiri saat berkurang; ketakutan terisi kiri→kanan saat bertambah), dan stroke tepi 2px #8B92A3 (ink400, token `border/meter-edge`) agar tepi terpisah dari track #1E2128 — 5.17:1, dan 5.81:1 di meja #14161A. Warna #14161A yang tercatat sebelumnya tidak terlihat di atas track maupun meja, jadi diganti (lihat D-72).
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
A-07: Nilai zoom sprite (0.60 / 0.383), xalign (0.80 / 0.20), dan alpha pudar (0.6) adalah asumsi penempatan D-56 — tidak ada di design-token.json, akan disesuaikan pada build nyata.
A-08: Geometri & copy papan(kasus) V2 mengikuti implementasi, bukan asumsi desain; ukuran lama (polaroid 260×320, buku 520×360, perkamen 360×260, ponsel 220×420, stempel 180×180, sticky 300×200) dicabut. A-02 (kartu 340×480) tetap berlaku untuk layar `berkas`, tidak untuk meja papan.
A-09: Ponsel memakai shell ink800 dan layar ink950 mengikuti kode (`game/ui/screen_papan.rpy` baris 328–365), bukan shell kertas; keputusan ini membalik dev material sementara pada revisi WP-04.
A-10: Pemetaan tombol pad untuk aksi papan belum dikonfirmasi; copy hanya menamai mouse dan Enter.
A-11: Ring fokus dan urutan fokus tidak terbukti secara statis — mock tidak menggambar state fokus.
A-12: Durasi motion (angkat polaroid, balik halaman, animasi meter) belum ditetapkan.
A-13: Skala 125/150/200% belum dibangun; mock hanya 100%.
A-14: Nilai `amber.700 #92400E` dan `ink.400 #8B92A3` sudah ada di `design-token.json` sebagai primitive dan sudah ter-generate di `game/ui/tokens.rpy`; yang belum ada adalah peran semantik "accent-on-paper" dan "meter-edge". Kode dapat memakai primitive langsung (pola `TOKEN_PRIMITIVE_COLOR_INK__600`), promosi ke peran semantik dicatat sebagai pekerjaan token terpisah.
A-15: Track meter di implementasi ternyata dirender 50px tinggi, bukan 16px: `style bar` mewarisi `ysize gui.bar_size` (48px, `TOUCHTARGET_MIN`) sehingga frame track ikut tumbuh dan bar menutupi tepi bawah. Diukur dari tangkapan runtime Ren'Py 8.5.3, lalu diperbaiki dengan `ysize 12` pada `meteran_bar_rasio`/`meteran_bar_takut`: track 400×16, tepi 2px #8B92A3, isi 12px, di dalam kotak 400×32.
A-16: Selisih tipe mock vs implementasi yang terbaca dari berkas, bukan asumsi: isi buku 20px (`fontSize.sm`) di mock, 16px (`typography.caption`) di game; verdict simpulan 20px di mock, 34px (`fontSize.xl`) di game. Isi buku di kedua versi berada di bawah D-03 (badan minimal 24px) karena halaman buku hanya 228px — D-03 belum diamandemen untuk konteks ini, dan mock belum disamakan. Keputusan ukuran ada pada pemilik.

---

## 8. Sprite karakter (keputusan pemilik proyek 2026-12-06)
D-55: Penempatan sprite — IHM (Zayn, Lily) selalu di KANAN; NPC/klien/narasumber di KIRI. Tanpa NPC: Zayn kanan + Lily kiri tampil berdampingan. Dengan NPC: hanya pembicara yang tampil (Zayn/lily bergantian di slot kanan, fade dissolve), NPC di kiri; berlaku juga bila NPC lebih dari satu per kejadian. Koordinator tanpa sprite (kanon 7.1).
D-56: Ukuran sprite di layar 1920×1080 — tinggi ±85% layar (≈918px), kaki di dasar; zoom dihitung dari tinggi native (Zayn 1536px → 0.60; Lily 2400px → 0.383). Posisi: kanan xalign 0.80, kiri xalign 0.20, yalign 1.0; saat hanya berdua (tanpa NPC): Zayn xalign 0.80, Lily xalign 0.20, sprite non-pembicara dipudarkan alpha 0.6 (keputusan pemilik proyek 2026-12-06). Nilai zoom, xalign, dan alpha adalah asumsi penempatan, akan disesuaikan pada build nyata (masuk A-07).

---

## 9. Navigasi papan investigasi V2 (keputusan 2026-12-06)

Blok ini menggantikan blok navigasi WP-01 (D-55…D-70 / A-07…A-15) yang bertabrakan nomor dengan sprite (D-55/D-56). Isinya dinaikkan ke D-57…D-72 / A-08…A-14.
Sumber geometri & copy: implementasi `game/ui/screen_papan.rpy`, `game/ui/screen_meters.rpy`, `game/cases/case01/data.rpy`. Sumber warna & tipe: `design-token.json`.
Presedensi: (1) aturan terkunci, (2) token, (3) geometri implementasi, (4) penyimpangan hanya bila (1)/(2) memaksa dan menyebut aturan yang diperbaiki.
Mock: `design/berkas-mistis.figcraft`, frame `S02 papan(kasus)` 1920×1080, mode default 100%.
Master papan di `_components`: `Polaroid (Papan)` 360×300, `Buku (Analisis)` 492×340, `Sticky (Tugas)` 420×116, `Phone (Pesan)` 160×270, `Stamp (Kasus)` 250×110, `Perkamen (Berkas)` 440×118 — set baru, tidak menimpa master lama.

D-57: Rekonsiliasi D-29 — material D-29 tetap: bg surface #14161A, kertas di atas ink, border paper300 #C4B79B, tanpa bayangan, radius 0 pada plate. "Kartu dossier 340×480" (A-02) tidak dipakai di papan: papan adalah meja 1600×840, bukan kumpulan kartu. A-02 tetap berlaku untuk layar `berkas`.
D-58: Plate & zona papan — border paper300 #C4B79B @(150,110) 1620×860; kertas paper100 #EFE8D8 @(160,120) 1600×840; denah 12 garis paper300 alpha 0.35 di belakang semua objek. Zona: judul kiri atas, sticky kiri, buku kiri bawah, polaroid tengah, stempel kanan atas, perkamen tengah bawah, ponsel kanan bawah, tombol keluar di atas plate.
D-59: Polaroid lokasi aktif — 360×300 pada koordinat dari `def_lokasi`, isi diputar −2°; lembar paper300 offset (+10,+10) 350×290, kertas paper100 350×290, jendela foto ink900 #14161A (+12,+12) 326×196, tape amber300 #FCD34D (+145,−8) 60×16; nama lokasi Merriweather 34px paper100 di dalam foto; aksi 'Klik / Enter' Inter 16px paper900, hover amber700 #92400E. Jumlah polaroid = jumlah lokasi di data; `case01` hanya punya 1 (`Lobi Hotel` @780,470), jadi tepat 1 dan tidak ada lokasi karangan.
D-60: ~~Polaroid terkunci — kerangka kertas + jendela gelap (bukan ikon gembok, bukan aksen kedua). Aturan tetap untuk kasus dengan lokasi terkunci; tidak dibangun pada mock karena `case01` punya 0 lokasi terkunci.~~ Diusur oleh keputusan pemilik proyek 2026-12-06 (pembukaan progresif): lokasi bersyarat yang belum terbuka **disembunyikan** dari papan, tidak ditampilkan sebagai polaroid terkunci, supaya pemain tidak bisa menyimpulkan lokasi misteri dari lokasi yang terkunci. D-60 tidak dipakai lagi untuk papan.
D-61: Buku analisis — sampul paper300 492×340 @(196,458); halaman kiri 228×308 paper100 nonaktif, teks ink600 #434856 (7.48:1) Inter 20px, berisi "ANALISIS BUKTI" + "Pilih bukti, isi slot, lalu simpulkan." + "Belum tersedia."; crease paper300 4×308 @(440,470); halaman kanan 228×308 paper50 #F7F3EA, teks paper900 #1F1B16 Inter 20px, berisi "SIMPULAN" + "Belum ada simpulan." + "Simpulan dibuat lewat halaman analisis."
D-62: Perkamen berkas — tombol 440×118 @(780,812) paper100 dengan lembar belakang paper300 @(788,820) (offset +8,+8), padding 16×8; "BERKAS KASUS" Merriweather 34px paper900, "Bukti ditemukan: N" Inter 24px, aksi "Buka berkas →" Inter 16px bold amber700 #92400E (5.81:1; amber500 2.61:1 gagal).
D-63: Ponsel koordinator (objek meja) — perangkat ink: shell ink800 #1E2128 160×270 @(1570,640), layar ink950 #0B0C0E 136×180 (+12,+24), notch ink700 #2C303A, "PESAN" Merriweather 28px ink200 #D1D5DE (13.31:1), "1 catatan" Inter 20px ink400 #8B92A3 (6.28:1), aksi "Buka →" Inter 20px bold dan titik notifikasi amber500 #D97706 (6.14:1 di layar). Ponsel adalah perangkat diegetik, bukan plate UI: Paper-over-Ink tidak berlaku; D-33 (`screen pesan`) tetap.
D-64: Stempel kasus — plate crimson600 #DC2626 250×110 @(1456,155) diputar −6°, teks putih #FFFFFF (4.83:1): "C01" Merriweather 28px dan "2 BUKTI" 16px. Teks atau border crimson di atas kertas (3.96:1) tidak dipakai.
D-65: Catatan tugas — sticky amber300 #FCD34D 420×116 @(208,330); tab penanda crimson600 #DC2626 84×14 @(372,322); teks 16px paper900 (11.87:1) di interior 380×86 @(228,346): label "CATATAN TUGAS" + satu instruksi tugas.
D-66: Denah — 12 garis paper300 #C4B79B alpha 0.35, dekoratif (1.62:1 diterima sebagai tekstur, bukan informasi kritis), berada di belakang semua objek dan tidak menutupi meter.
D-67: Judul papan — rata kiri @x=208: "PAPAN INVESTIGASI" Merriweather 44px paper900 y=168; "Kasus 01 — Hotel Jakarta Barat" Merriweather 34px y=236; hint "Pilih polaroid untuk masuk — klik atau Enter." Inter 24px ink600 #434856 y=292. Rata kiri, bukan rata tengah.
D-68: Tombol kembali — (480,30) di mock dan implementasi, 155×48, bg ink900 #14161A, label ink200 #D1D5DE (12.32:1), radius 4. Implementasi sebelumnya menaruhnya di (40,30) sehingga tertimpa overlay meter (jalur terlihat overlap 147×16, kotak meter 147×30); kini disamakan ke 32px di kanan meter di `screen_papan.rpy`.
D-69: Input — papan dioperasikan mouse dan keyboard; Enter/Space mengaktifkan polaroid dan tombol. Tombol pad belum dipetakan (A-10), jadi copy hanya menamai "klik atau Enter" tanpa glyph pad.
D-70: Motion — mock statis tidak memuat transisi; aturan: angkat polaroid, balik halaman, dan animasi meter menghormati reduced-motion; durasi belum ditetapkan (A-12).
D-71: Skala — mock hanya 100%; 125/150/200% belum dibangun (A-13). Objek tidak boleh reflow: koordinat tetap terhadap frame 1920×1080, ukuran teks naik tanpa mengubah susunan.
D-72: Aksesibilitas — urutan baca: kembali → judul → subjudul → hint → sticky → polaroid → buku → perkamen → ponsel; meter read-only tidak masuk urutan fokus; semua target sentuh ≥48px (kembali 155×48, polaroid 360×300, halaman buku 228×308, perkamen 440×118, ponsel 160×270); tidak ada informasi yang hanya disampaikan lewat warna — meter dibedakan posisi, arah isi, dan stroke tepi 2px #8B92A3 (`border/meter-edge`, 5.17:1 di track).

---

## 10. Verifikasi (berkas ini sendiri)
Path: C:\berkas_mistis\docs\design\DIRECTION-berkas-mistis.md
Jumlah baris: 196
Daftar nomor D-xx yang ada: D-01…D-07 (7), D-20…D-56 (37: meteran, T1, T2, T3, sprite), D-57…D-72 (16: navigasi papan V2) — total 60 baris.
Daftar nomor A-xx yang ada: A-01…A-16 (16 baris).
Setiap baris D- membawa angka (hex, px, rasio kontras, atau jumlah).
Tiga kelompok yang diverifikasi: meteran D-20…D-27; T1 D-28…D-36, T2 D-37…D-45, T3 D-46…D-54; navigasi papan D-57…D-72.
Catatan penomoran: D-08…D-19 sengaja kosong agar rasio kontras tetap di bagian 1. Blok navigasi lama (D-55…D-70 / A-07…A-15) tidak dipakai karena bertabrakan dengan sprite; yang berlaku D-57…D-72 / A-08…A-14.
Catatan implementasi: mock mengikuti `screen_papan.rpy`; posisi Kembali dan kontras teks sudah disamakan di kode. Diverifikasi dengan Ren'Py 8.5.3: `lint` bersih (0 error/warning) dan layar papan dirender lewat testcase `renpy test` — tangkapan menunjukkan Kembali di x=480 dengan 32px jarak dari meter, track meter 400×16 bertopi 2px #8B92A3, dan meter overlay memang tampil di atas papan (default `suppress_overlay = False`; harness uji memaksanya True, jadi uji dijalankan dengan nilai itu dikembalikan). Dua GAP terbuka: peran semantik amber700 & meter-edge (A-14) dan motion (D-70). Rekonsiliasi 2026-12-06: D-59/D-61/D-62/D-63/D-64/D-67 diselaraskan ke mock S02 (copy polaroid "Klik / Enter" dan hint "klik atau Enter", ukuran teks buku/perkamen/ponsel 20/24px, posisi stempel @1456,155, stempel plate crimson solid + teks putih) setelah implementasi diarahkan ke mock.

---

## 11. Permukaan `berkas` — berkas kasus dibuka (keputusan 2026-12-06)

Arah untuk layar `berkas` (S04, FR-06/M3.3), 1920×1080, web/itch.io + sentuh, PC-first. Metafora: **map manila yang dibuka rebah di atas meja**, bukti sebagai entri indeks ber-tab yang dibaca satu kolom. Tiga pembeda terukur dari S02 (meja berkas, D-57…D-72) dan S05 (buku terbuka, D-61): siluet `berkas` **800×900 (0.89:1)** potret vs papan **1600×840 (1.90:1)** vs buku **492×340 (1.45:1)**; arah baca `berkas` **1 kolom 704px atas→bawah** vs papan **0 kolom (objek spasial)** vs buku **2 halaman 228px kiri→kanan**; objek `berkas` **0 objek berserak** vs papan **7 objek / 5 bahan**.

Dua bentrok terukur yang ditutup di sini:
- **(a) Judul tak terlihat.** `#1F1B16` di atas `#0B0C0E` = **1.14:1**. Cacatnya di PLAT, bukan di tinta: tinta yang sama di atas `#EFE8D8` = **14.03:1** (naik **12.31×**), tanpa satu warna baru. Judul pindah ke dalam kertas, y=168.
- **(b) Tabrakan meter overlay.** Kotak `(48,48) 400×32` dan `(1440,48) 400×32` tampil di setiap layar (`config.overlay_screens`, `screen_meters.rpy:123`); padding 48px lama menaruh judul tepat di bawah pita. Klerens baru: Tutup x **480–635** (32px dari meter kiri, 805px dari meter kanan), tab x **680–920** y **72–112** (**0 irisan**), plat y **120** (40px di bawah pita), judul y **168** (88px di bawah pita), ring Tutup berhenti y=**54** = tepi kotak 90%.

Presedensi: (1) aturan terkunci (D-57 Paper-over-Ink, One Accent, Touch 48), (2) token, (3) geometri implementasi, (4) penyimpangan hanya bila (1)/(2) memaksa.
Mock: `design/berkas-mistis.figcraft`, page `P3 Investigasi` (id 4) — 4 frame baru **S04a** (N=2 case01, default), **S04b** (N=0), **S04c** (N=1), **S04d** (High-Contrast mode, N=2), masing-masing 1920×1080, koordinat identik.
Master baru di `_components`: **`Baris Bukti (Berkas)` 704×214**. Master lama `Dossier Card` (15, 340×480 / A-02), `Stamp` (24, crimson), `Perkamen` (287, 440×118) — **0/3 dipakai ulang** untuk S04.

### Penutupan D-31

D-31 dikutip verbatim: *"D-31: berkas — dossier card paper #EFE8D8, fg paper-foreground #1F1B16 (14.03:1), border paper300 #C4B79B, radius sm 4px, padding component-lg 24px, typography headline 34px. State: default/hover/focus/terkunci."*

**D-74 — D-31 ditutup. Tetap (4):** paper `#EFE8D8`; fg `#1F1B16` **14.03:1**; border `#C4B79B`; radius **4px**.
**Dicabut (5):** (a) **headline 34px** — catatan keras: kode berjalan memakai `TOKEN_SEMANTIC_TYPOGRAPHY_TITLE` = **44px**, jadi 34px adalah angka dokumen yang tak pernah dieksekusi; yang ditetapkan **44px** (D-77); (b) **1 kartu = seluruh permukaan** → **1 plat 800×900** berisi N entri (D-75/D-80); (c) padding luar **24px** → padding dalam **48px** (24px tak membersihkan pita meter 32px); (d) **border per kartu** → border pindah ke lip map **816×8** + tab; entri **0 border**; (e) state **"terkunci"** → **0 baris dirender** (`daftar_berkas()` punya 1 predikat `id in bukti_ditemukan`, hanya mengembalikan bukti ditemukan — `evidence.rpy:20-21`). 4 state D-31 dipindah ke **2 kontrol**, bukan dibuang.
**A-02** separuh `berkas` (340×480) **dicabut**; plat **800×900** menggantikan. Separuh thumbnail save (200×120) tidak disentuh.

### Geometri & lapisan

**D-75 — Plat.** Field `#0B0C0E` penuh 1920×1080; lip map `#C4B79B` **816×8 @(552,112)**; lembar `#EFE8D8` **800×900 @(560,120)**; radius **4px**; **0** shadow/gradien/blur/aset gambar. Siluet kertas/field **16.03:1**, lip/field **9.87:1** (keduanya ≥3:1). Padding dalam **48px** → area kosong x **608–1312**, y **168–972**.
**D-76 — Tab map.** Tab `#C4B79B` **240×40 @(680,72)** → y **72–112**, duduk tepat di atas lip. Label **"BERKAS · N"** Inter 700 **16px** uppercase `#1F1B16` di `#C4B79B` = **8.64:1**, tracking **2px (0.125em)**. String: "BERKAS · 0" (10), "BERKAS · 2" (10), "BERKAS · 12" (11); lebar teks ≤136px dari 240 → 0 truncate sampai 2 digit. Klerens **0px** dari pita meter (tab x 680–920, band 48–448/1440–1840 → 0 irisan), **45px** kanan Tutup, **520px** kiri meter kanan. **0 amber** di tab.
**D-77 — Header.** Judul **"Berkas Kasus"** Merriweather 300 **44px** `#1F1B16` di `#EFE8D8` = **14.03:1**, @(608,168), line **56px** → 168–224. Baris hitungan **dihapus** (hitungan hidup di tab D-76 → 0 string duplikat, 0 hero metric). Jarak judul→isi **32px** → viewport mulai y=**256**. **0 teks** lain langsung di atas ink.

### Tipe, entri, geometri N

**D-78 — Lantai tipe @1080.** Body/deskripsi/judul entri **24px = 2.222%**; label Tutup **20px = 1.852%**; tab **16px = 1.481%**; judul **44px = 4.074%**; target **48px = 4.444%**. PC XAG 101 (18/14/36/32) dilampaui +6/+6/+8/+16. Console 26/52 tidak diambil (A-17); mobile 72px tidak dipenuhi (A-19).
**D-79 — Anatomi entri (kartu indeks ber-tab), 214px.** Blok **704px @x=608**. Baris atas: judul bukti Inter 700 **24px** `#1F1B16` **14.03:1**, lebar maks **448px (≈36 karakter)** kiri; tab lokasi **240×28** kanan (x **1072–1312**), `#C4B79B`, label Inter 700 **16px** uppercase `#1F1B16` **8.64:1**, tracking 2px. Deskripsi Inter 400 **24px** `#1F1B16` **14.03:1**, line-height **1.5 = 36px**, lebar **704px**. Tinggi **34 + 12 + 4×36 + 24 = 214px** (4 baris konservatif). **0** fill kartu, **0** border entri, **0** hairline — pemisah = **32px kertas** (hairline 1.62:1 dilarang membawa informasi).
**D-80 — Geometri N.** Viewport **704×716 @(608,256)** → y 256–972. N=0 = kosong **122px** (D-81). N=1 = **214px**. N=2 (case01) = **214+32+214 = 460px** → 0 scrollbar. N=3 = **706px** → 0 scrollbar. N=4 = **952px** → scrollbar (overflow 236). N banyak = **214N + 32(N−1)**. Plat **(560,120) 800×900 tidak bergerak** di semua N.
**D-81 — Keadaan kosong (N=0).** @(608,256) lebar 704, **0 outline**. Judul "Belum ada bukti yang ditemukan." Inter 700 **24px** `#1F1B16` **14.03:1**, 31 karakter, 1 baris → 256–290. Gap 16 → panduan "Temukan bukti di lokasi, lalu buka berkas ini lagi." Inter 400 **24px** `#434856` **7.48:1**, 51 karakter, 2 baris → 306–378. Blok **122px**; sisa 594px kertas kosong = keadaan benar. **0 ikon, 0 placeholder, 0 amber.**
**D-82 — Gulir tanpa reflow.** Track dicat **12px @(1324,310) 12×662**; kotak sentuh **48px @(1312,310) 48×662** (mulai tepat di 1312 → 0px menutup teks). Thumb `#434856` di `#EFE8D8` = **7.48:1**, panjang min **96px**. Muncul saat isi > 716px (N≥4 @100%). **0** gulir horizontal, **0** reflow (kolom tetap 704).

### Kontrol, keadaan, input, waktu

**D-83 — Tutup @(480,56) 155×48.** Fill `#14161A`, border **1px `#8B92A3` = 5.81:1** ke fill / **6.28:1** ke field (boundary dibawa border; fill/field hanya 1.08:1), label "Tutup" Inter 400 **20px** `#D1D5DE` = **12.32:1**. Klerens **32px** dari meter kiri (448→480), **805px** dari meter kanan, **8px** di atas lip (104→112), **56px** dari tepi atas. **155×48 = identik D-68.** Ring 2px mencapai y=54 = tepi kotak 90%, 0px keluar.
**D-84 — Keadaan berangka (5 + 2 pengecualian).** default: fill `#14161A`, border **5.81:1**, label **12.32:1**, 0 ring. hover: fill `#1E2128` (token `surface-elevated`), border **5.17:1**, label **10.96:1**, **150ms** (`duration.fast`). focus: ring **2px `#D97706` 6.14:1** ke field / **5.69:1** ke fill + underline **3px `#D97706` (155×3)** + label "▸ Tutup" (7) = **3 isyarat, bukan warna saja**; 0ms dwell. pressed: fill `#0B0C0E`, label **13.31:1**, instan. kosong: D-81. terkunci: 0 baris. disabled: 0 (Tutup selalu aktif). Baris bukti **0 state** (0 interaksi, D-96).
**D-85 — Input.** Tab/Shift+Tab memutar **2 focusable** (Tutup → scrollbar); Enter/Space = Return; ↑/↓ **36px**; PgUp/PgDn **716px**; Home/End; roda **3 baris**; drag **704×716**. Pad usulan (A-20). Ring **2px = 0.185%** tinggi; scroll-into-view **24px**. Urutan fokus 2 stop, 0 perangkap.
**D-86 — Waktu (ms).** Ack tekan visual **80ms** + audio **90ms** = **90ms ≤100ms** (r05). Hover **150ms**. Fokus **0ms**. Reveal authored **450ms** (`duration.slow`). Keluar **250ms** (`duration.normal`). Reduced motion **≤80ms** crossfade. Gulir 0ms (native). Ack (80/90) dan reveal (450) = **2 baris terpisah** (bm-25).
**D-87 — Keselamatan gerak.** 0 flash, 0 alternansi layar penuh, ≤3Hz, ramp luminans ≥400ms, 0 partikel/vignette animasi/drift/getar. Meter ketakutan boleh berubah (D-23/D-26) tapi **0 event** di permukaan baca ini. Reduced: 80ms atau instan, 0 translasi.
**D-88 — Skala 100/125/150/200.** 100%: plat (560,120) 800×900, body 24, judul 44, tab 240×40, Tutup 155×48, kolom 704. 125%: frame sama, body 30, judul 55, tab 240×50, Tutup 194×60, entri 258px, kolom 704 → daftar bergulir N≥3. **≥150% konversi** (framing tetap, plat melebar): plat **(72,180) 1776×846**, Tutup **(96,84) 233×72**, tab **(480,120) 360×60**, body 36, judul 66, kolom 1584 (≈66ch). 200%: plat **(96,204) 1728×822**, Tutup **(96,84) 310×96**, tab **(480,124) 480×80**, body 48 (4.444%), judul 88 (8.148%), kolom 1536 (≈48ch), target 96px. Invariant: 0 scroll dua sumbu; Tutup selalu di bawah pita meter (y≥84).
**D-89 — Safe area.** Kotak **93%** = x 67–1853, y 38–1042; **90%** = x 96–1824, y 54–1026; overscan **5% = 54px**. Semua chrome S04 di dalam 90% (ring Tutup menyentuh tepi 54). Mock **menggambar** kotak 90% sebagai overlay 1px. Pita meter y=48 **6px di luar 90%** — warisan D-24, cf-13 tetap OPEN.
**D-90 — Anggaran aksen.** **0 teks amber** di permukaan ini (amber500 di kertas **2.61:1** gagal; amber700 di tab `#C4B79B` **3.58:1** gagal — tak ada angka amber sah di kertas). Amber hanya di fokus: ring **812px²** + underline **465px²** = **1277px² = 0.0616%** dari 2.073.600px²; +bar gulir difokus 2696px² → **3973px² = 0.1916%**. Batas 10% → headroom **52×**. 0 crimson, 0 hue kedua.
**D-91 — Ledger kontras.** 22 pasangan dihitung, 0 diwarisi (tabel di bawah). Teks terendah yang benar tampil = **7.48:1** (metadata) dan **8.64:1** (tab). 2 pasangan gagal ditampilkan sebagai larangan: 1.14:1 dan 2.61:1.
**D-92 — Copy lock + batas karakter.** "Berkas Kasus" (12) · "BERKAS · 2" (10) / "BERKAS · 0" (10) / "BERKAS · 12" (11) · "Tutup" (5) / "▸ Tutup" (7) · "Belum ada bukti yang ditemukan." (31) · "Temukan bukti di lokasi, lalu buka berkas ini lagi." (51). Dari `case01/data.rpy`: judul bukti **"Buku keluhan lama" (17)**, **"Kehilangan 2008" (15)**, cap 36; deskripsi **123** dan **148** karakter, cap 148; tab lokasi **"LOBI HOTEL" (10)**, **"LANTAI ATAS" (11)**, cap 11. **0 string cerita baru, 0 nama bukti diubah, 2 bukti case01 tetap 2, 0 ID ditampilkan.**
**D-93 — Larangan material.** 0 glass/blur/drop shadow/gradien/border kiri berwarna/aksen kedua/crimson/aset gambar; 1 bahan (kertas di atas ink); radius plat 4px; 1 tab + 1 lip = satu objek map, bukan ornamen kedua.
**D-94 — Ekspansi +40%.** Deskripsi 148→208 karakter → 5 baris → entri 250px; N=2 = 532px <716 → 0 scrollbar; N=3 = 814px → scrollbar; N=4 = 1096px. 0 truncate, 0 clamp.
**D-95 — Mode High Contrast (r29), diukur di mode itu.** Field `#000000`; plat `#FFFFFF`; lip dihapus. Teks `#000000`/`#FFFFFF` **21:1**; tab entri `#FFFFFF` + border **2px `#000000`** (tanpa border = 1.00:1, kegagalan tercatat `derived-plates.csv` r3) + label 21:1; aksen `#92400E`/putih **7.09:1** (amber500/hitam **6.59:1** mode gelap). Tutup: fill `#000000` + border 2px `#FFFFFF` (21:1) + label putih 21:1. Fokus HC: ring 2px `#000000` + offset 2px `#FFFFFF`, dibalik di field → 21:1 dua sisi, 0 pasangan 1.00:1. Frame S04d belum dibangun (A-26).
**D-96 — Urutan baca + jalur non-visual.** 1 Tutup → 2 tab "BERKAS · N" → 3 judul → 4…N+3 tiap entri (judul → deskripsi → tab lokasi) → N+4 scrollbar. 0 ikon/tooltip/teka-teki spasial; isi = teks linear 1 kolom; fokus tak pernah disembunyikan gulir (24px margin). cf-08 PARTIAL karena self-voicing Ren'Py di web belum dibuktikan (A-21).
**D-97 — Momen authored (satu-satunya entrance).** Map "turun ke meja": plat bergerak **16px** + opacity 0→1 dalam **450ms ease-out** (`duration.slow`); 0 spring/bounce; judul/tab/entri 0 animasi. Reduced: 80ms crossfade, 0 translasi. Ack Tutup tetap 80/90ms.
**D-98 — Spec build FigCraft.** Page `P3 Investigasi` (id 4); **4 frame** 1920×1080 koordinat identik: S04a N=2 (case01, default), S04b N=0, S04c N=1, S04d HC N=2. Lapisan tingkat atas **7**: field, lip, plat, tab, judul, viewport, instans entri. **1 komponen baru** `Baris Bukti (Berkas)` **704×214** (tab + judul + deskripsi, 1 properti teks per field). 0 dari 3 master lama dipakai ulang. 0 aset gambar, semua Solid/frame/text.

### Ledger kontras (22 pasangan, dihitung ulang — WCAG 2.2 relative luminance)

| # | Pemakaian | Pasangan | Rasio | Ambang | Status |
|---|---|---|---|---|---|
| A | judul lama (cacat) | `#1F1B16`/`#0B0C0E` | **1.14:1** | 4.5 | **GAGAL — dicabut** |
| B | judul + judul entri + deskripsi | `#1F1B16`/`#EFE8D8` | **14.03:1** | 4.5 | lolos |
| C | label tab (map + lokasi) | `#1F1B16`/`#C4B79B` | **8.64:1** | 4.5 | lolos |
| D | panduan kosong + thumb gulir | `#434856`/`#EFE8D8` | **7.48:1** | 4.5 | lolos |
| E | aksen teks (cadangan) | `#92400E`/`#EFE8D8` | **5.81:1** | 4.5 | cadangan, 0 px |
| F | amber di kertas | `#D97706`/`#EFE8D8` | **2.61:1** | 4.5 | **DILARANG** |
| G | ring fokus di field | `#D97706`/`#0B0C0E` | **6.14:1** | 3.0 | lolos |
| H | ring fokus di tombol | `#D97706`/`#14161A` | **5.69:1** | 3.0 | lolos |
| I | border Tutup | `#8B92A3`/`#14161A` | **5.81:1** | 3.0 | lolos |
| J | border Tutup di field | `#8B92A3`/`#0B0C0E` | **6.28:1** | 3.0 | lolos |
| K | label Tutup | `#D1D5DE`/`#14161A` | **12.32:1** | 4.5 | lolos |
| L | label Tutup di field | `#D1D5DE`/`#0B0C0E` | **13.31:1** | 4.5 | lolos |
| M | siluet kertas | `#EFE8D8`/`#0B0C0E` | **16.03:1** | 3.0 | lolos |
| N | siluet lip | `#C4B79B`/`#0B0C0E` | **9.87:1** | 3.0 | lolos |
| O | label hover | `#D1D5DE`/`#1E2128` | **10.96:1** | 4.5 | lolos |
| P | border hover | `#8B92A3`/`#1E2128` | **5.17:1** | 3.0 | lolos |
| Q | fill tombol vs field | `#14161A`/`#0B0C0E` | **1.08:1** | — | bukan boundary → border 1px wajib |
| T | HC teks | `#000000`/`#FFFFFF` | **21:1** | 4.5 | lolos |
| U | HC aksen | `#92400E`/`#FFFFFF` | **7.09:1** | 4.5 | lolos |
| V | HC aksen di hitam | `#D97706`/`#000000` | **6.59:1** | 4.5 | lolos |
| W | HC non-teks | `#FFFFFF`/`#000000` | **21:1** | 3.0 | lolos |
| Y | hairline di kertas | `#C4B79B`/`#EFE8D8` | **1.62:1** | 3.0 | **dilarang membawa informasi** → 0 garis |

### Asumsi A-17…A-26

- **A-17** — Lantai console XAG 101 26px body/52px large tidak diambil; judul 44 < 52, body 24 < 26. Pemilik: tech lead. Syarat: SKU console dikonfirmasi.
- **A-18** — D-68 menaruh Kembali papan di **y=30** (24px di luar kotak 90%=54, 7.8px di luar 93%=37.8); S04 memakai y=56. D-68 tidak diubah di sini. Temuan lintas-permukaan, pemilik: lead (pemilik S02).
- **A-19** — XAG 101 mobile-400DPI 72px tidak dipenuhi. Pemilik: producer. Syarat: matriks target.
- **A-20** — Peta pad belum diuji; 0 glyph di copy. Pemilik: tech lead.
- **A-21** — Self-voicing / screen reader Ren'Py di web belum dibuktikan (cf-08 PARTIAL). Pemilik: UI lead.
- **A-22** — Angka plat 800×900 / 816×8 / 240×40 dan 47ch/58ch adalah angka mock, bukan hasil render. Menggantikan A-02 untuk `berkas`. Pemilik: Thalia → Ophelia. Syarat: S04a dibangun, screenshot diukur.
- **A-23** — Tab lokasi bergantung `LOKASI[lokasi]["nama"]`; `def_bukti` tak memvalidasi `lokasi` (kunci salah = KeyError). Pemilik: systems design.
- **A-24** — Baris hitungan dihapus & dipindah ke tab (keputusan rupa). Pemilik: Thalia. Syarat: pass copy.
- **A-25** — Tracking 0.12em (2.88px) untuk blok >2 baris (bm-23) belum terbukti bisa dieksekusi `text` Ren'Py. Pemilik: UI engineer. Fallback: 0 tracking + line-height 1.5.
- **A-26** — Frame **S04d (HC) sudah dibangun** — id **417**, 2 instance entri (426/432); pasangan HC (21:1 / 7.09:1 / 6.59:1) kini punya piksel bukti di kanvas (terverifikasi audit Inglis: S04d audit 96, 0 live temuan). Sisa: HC masih literal `#FFFFFF`/`#000000` (belum ada variable mode High Contrast — HB/Color hanya Light/Dark), jadi kontras HC terverifikasi dengan hitung tangan, dan **re-audit runtime** `design.audit` pada mode HC beneran masih perlu dikonfirmasi saat mode HC diekspos sebagai variable mode. Pemilik: Ophelia → tech lead.

Jumlah blok ini: **26 baris D-73…D-98 · 10 baris A-17…A-26**. Setiap baris D memuat ≥1 angka.
