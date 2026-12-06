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
