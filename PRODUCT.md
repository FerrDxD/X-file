# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Pemain utama:** penikmat visual novel dan horor Indonesia yang menyukai misteri berbasis petunjuk; bermain di PC maupun HP lewat browser, tanpa instalasi.
- **Situasi bermain:** sesi 30–60 menit per tamat; sebagian besar pemain bermain lewat layar sentuh, jadi UI harus nyaman untuk sentuh maupun mouse.
- **Kontributor sekunder (konteks repo):** proyek open source; kontributor manusia dan agen AI bekerja mengikuti `docs/AGENTS.md` dengan aturan canon dan konten yang sama.

## Product Purpose

**Berkas Mistis** adalah visual novel horor investigasi berbahasa Indonesia (engine Ren'Py, MVP di-build HTML5 untuk itch.io). Pemain memerankan **Zayn Pagani**, staf lembaga swasta **Investigasi Hal Mistis (IHM)**, yang menyelidiki gangguan supranatural bersama rekannya **Lily (Lithia Safira)**.

Keberhasilan MVP: satu kasus lengkap yang tamat sampai salah satu dari 3 ending tanpa error di browser PC dan HP; loop inti (penugasan → briefing → survei → wawancara → riset → analisis → penyelesaian → laporan → pencairan bayaran) dan duo Zayn–Lily (metode vs firasat) terbukti; seluruh petunjuk kasus dapat ditemukan; mudah dibagikan untuk playtesting lewat tautan.

## Positioning

Mekanisme yang tidak bisa ditiru tetangga sekelasnya:

- **Supranatural, bukan kriminal.** Gaya investigasi ala *Criminal Case*, tetapi yang diselidiki bukan kasus pidana — IHM hanya menangani hal supranatural, tanpa otoritas resmi, hanya menenangkan entitas.
- **Logika bertemu firasat.** Dua meteran yang selalu terlihat — **rasionalitas** (Zayn, mulai penuh, berkurang saat salah) dan **ketakutan** (Lily, mulai kosong, bertambah tiap aksi investigasi di lokasi dan setiap kali "Tanya Lily" dipakai) — memaksa pemain menyeimbangkan bukti dan indra keenam.
- **Manusia sering lebih seram dari hantunya.** Akar horor adalah ketidakadilan dan rahasia; **misteri boleh tidak tuntas** (pelaku, identitas korban, dan cara jasad ditempatkan sengaja tidak pernah dijawab).
- **Show, don't tell.** Latar belakang karakter dan organisasi tersamar, terungkap lewat petunjuk kecil.

## Operating Context

- **Loop inti:** Penugasan → Briefing → Survei lokasi (point-and-click) → Wawancara → Riset → Analisis bukti → Penyelesaian → Laporan kasus → Pencairan bayaran. Kasus baru = folder baru di `game/cases/caseNN/` tanpa mengubah mesin inti.
- **Kasus 1 (MVP):** hotel terbengkalai di Jakarta Barat, dijual sebagai aset mati sejak 2008; adegan "sekarang" tahun 2023; 8 babak; 5 butir rantai petunjuk menutup 2 simpul analisis; 3 ending (Baik / Netral / Buruk).
- **Distribusi:** itch.io, **gratis** (opsi *bayar sesukanya* bisa menyala kapan saja tanpa mengubah build); build via Launcher Ren'Py → Web (Beta) → `web.zip`.
- **Batasan web:** tanpa threading; tanpa preload latar; file >50MB tidak di-cache; audio baru berbunyi setelah interaksi pertama — **layar peringatan konten sekaligus berfungsi sebagai interaksi awal**; UI nyaman untuk layar sentuh.
- **Alur kontribusi:** PRD.md (keputusan produk) → ARCHITECT.md (teknis) → AGENTS.md (cara kerja); perubahan kecil, lint bersih, tidak ada ID rilis yang diganti nama.

## Capabilities and Constraints

**Fungsional (MVP, lihat PRD §8):** peringatan konten; menu utama; dialog dengan pilihan; briefing; investigasi point-and-click per lokasi; berkas kasus (bukti/kesaksian); wawancara dengan opsi terbuka berdasarkan bukti; tombol "Tanya Lily"; gerbang progres berbasis jumlah bukti; layar analisis bukti; penyelesaian + 3 ending; laporan kasus; save/load/rollback/skip/auto; meteran ganda tanpa label nama (dibedakan warna: biru `#3B82F6` rasionalitas, merah `#DC2626` ketakutan); layar telepon/pesan koordinator; efek meteran terhadap gameplay (angka di `tuning.rpy`).

**Canon yang mengikat kerja apa pun (tidak boleh dilanggar):**
- IHM swasta, lingkup hanya supranatural, tanpa otoritas resmi.
- Koordinator IHM **tidak pernah muncul fisik** — hanya teks/telepon, tanpa nama ("Koordinator").
- Latar Zayn dan Lily samar; suara Zayn profesional/metodis, Lily peka/intuitif.
- Kasus 1: pelaku tidak diketahui, identitas korban tidak ditelusuri, cara jasad di ruang listrik tidak dijelaskan.
- Tema sensitif (kekerasan seksual & pembunuhan): tidak eksplisit, tanpa gore, korban diperlakukan manusia, peringatan konten tidak boleh dihapus.
- Bahasa teks ke pemain: **Indonesia**.

**Teknis:** engine Ren'Py tanpa engine tambahan; state yang berubah wajib `default`; konstanta definisi tidak diubah saat runtime; angka penyeimbang hanya di `game/core/tuning.rpy`; `game/ui/tokens.rpy` dihasilkan dari `design-token.json` (jangan diedit manual); aset siap-build WebP 1920×1080 di `game/`, mentah/generatif di `assets-src/`.

**Kontrol:** target sentuh minimum 48px, tanpa ketergantungan keyboard; lanskap 16:9 (usulan).

- **Fakta produk yang belum diputuskan:** tidak ada — seluruh pertanyaan PRD §15 sudah ditutup (draf 0.7). **Lisensi cerita dan aset belum ditetapkan** (hanya kode GPL-3.0 via `LICENSE`); jangan mengklaim lisensi lain. Selain itu **pilihan font final masih asumsi** di `design-token.json` (lisensi dan ketersediaan diperiksa sebelum M10, `MILESTONES.md` bagian 8).

## Brand Commitments

- **Nama:** Berkas Mistis; lembaga **IHM (Investigasi Hal Mistis)**; karakter Zayn Pagani & Lithia "Lily" Safira; koordinator tanpa nama.
- **Bahasa & suara:** semua teks pemain berbahasa Indonesia; nada menghormati tema sensitif — tidak meremehkan, tidak menjadikan kekerasan sebagai hiburan.
- **Arah yang sudah mengikat (PRD §11, dicatat tanpa dikembangkan di sini):** UI bertema **berkas kasus** (kertas, stempel, catatan tempel, peta denah), tipografi dikerjakan manual bukan generatif; ilustrasi = generatif terkurasi + edit manual untuk konsistensi antar-ruangan.
- **Meteran:** tanpa label nama dan tanpa ikon karakter; dibedakan hanya warna biru/merah di posisi tetap (keputusan §15.3, tercatat di `design-token.json`).

## Evidence on Hand

- **Dokumen:** `docs/PRD.md` (draf 0.7, seluruh §15 diputuskan), `docs/ARCHITECT.md` (0.5), `docs/AGENTS.md` (0.5), `docs/GOVERNANCE.md` (0.4), `docs/MILESTONES.md` (0.4), `docs/DESIGN.md` (turunan token, berbahasa Inggris sambil keputusan bahasa dokumentasi di `GOVERNANCE.md` bagian 14 masih terbuka).
- **Token UI:** `design-token.json` (3 lapis, sudah berisi warna meteran, tema kertas, touch target) → `game/ui/tokens.rpy` (hasil generator).
- **Kode:** scaffold Ren'Py awal (`game/script.rpy` masih starter default), `game/gui/` berisi aset GUI default Ren'Py + varian `phone/`; belum ada konten kasus, karakter, atau cerita.
- **Aset:** **belum ada** latar, sprite, dan audio buatan proyek (`game/images/` dan `assets-src/` belum ada). Tiga font sudah tersimpan di `game/font/` (Inter, JetBrains Mono, Merriweather) — **SIL Open Font License 1.1**, asal dan hash tercatat di `assets-src/ASET-SUMBER.md`, dipakai tanpa suntingan; atribusi OFL wajib ikut saat rilis. Semua aset generatif harus bercatatan sumber (`GOVERNANCE.md`).
- **Ketiadaan yang wajib dipertahankan:** tidak ada testimonial, angka playtest, press, atau performa yang boleh diklaim; belum ada umpan balik playtest. (`DESIGN.md` sudah ada di `docs/` sebagai dokumen turunan `design-token.json`, bukan sumber keputusan.)

## Product Principles

1. **Supranatural, bukan kriminal** — lingkup IHM tidak pernah meluas untuk kemudahan cerita.
2. **Logika bertemu firasat** — setiap fitur memperkuat gesekan metode Zayn vs indra keenam Lily.
3. **Manusia lebih seram dari hantunya** — horor berakar pada ketidakadilan dan rahasia.
4. **Misteri boleh tidak tuntas** — beberapa pertanyaan sengaja dibiarkan terbuka; jangan pernah mengisinya.
5. **Show, don't tell** — kebenaran karakter dan organisasi tersampaikan lewat petunjuk, bukan penjelasan.

## Accessibility & Inclusion

- Kontrol nyaman untuk **mouse dan layar sentuh**; target sentuh ≥48px; tanpa ketergantungan keyboard; mendukung lanskap HP dan PC.
- Pengaturan: kecepatan teks, ukuran teks, volume terpisah (musik/SFX), skip teks terbaca.
- Meteran hanya dibedakan warna → pilih warna kontras tinggi dan posisi layar tetap agar terbaca bagi pemain buta warna (usulan, sudah diarahkan token biru/merah + latar gelap).
- **Peringatan konten wajib di awal** dengan pilihan keluar; tidak boleh dihapus atau dilemahkan.
