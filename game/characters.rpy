## Karakter Berkas Mistis.
##
## Suara dialog sudah ditetapkan pemilik proyek (docs/PRD.md bagian 5):
## Zayn profesional dan metodis; Lily peka dan intuitif. Latar belakang keduanya
## sengaja dibiarkan samar — terungkap lewat petunjuk, bukan penjelasan langsung.
##
## "Koordinator" TIDAK punya nama dan tidak pernah muncul secara fisik: hanya teks
## atau panggilan, sebelum atau sesudah kasus (docs/PRD.md bagian 4.2 dan 15.4;
## docs/AGENTS.md bagian 7.1). Jangan memberi sprite, nama, atau adegan tatap muka.
##
## Warna teks tidak ditentukan di sini: warna mengikuti token UI (M1.1,
## game/ui/tokens.rpy hasil generator), bukan ditulis langsung per karakter.

define z = Character("Zayn")          # Zayn Pagani: sisi metodis, memimpin analisis
define l = Character("Lily")          # Lithia "Lily" Safira: indra keenam, sumber firasat
define koordinator = Character("Koordinator")   # hanya teks/panggilan; tanpa sprite, tanpa nama
define suhendra = Character("Suhendra")         # klien kasus 1: pemilik hotel (PRD bagian 5)

## NPC kasus 2 (spec kasus 2 §9). Sprite belum tersedia; baris mereka tampil
## sebagai dialog karakter tanpa sprite.
define basuki = Character("Basuki")             # klien kasus 2: Ketua RT
define ibu_sari = Character("Ibu Sari")         # saksi ketukan kaca
define kang_rudi = Character("Kang Rudi")       # sesepuh kampung

## Sprite siap-pakai (M10.1). Berkas di game/images/sprite/ otomatis dinamai
## "sprite <nama>" oleh Ren'Py (folder ikut jadi bagian nama image), sehingga
## tidak cocok dengan konvensi spr_* (ARCHITECT bagian 4). Karena itu keduanya
## didefinisikan eksplisit dengan nama bersih. Sumber dan lisensi (CC-BY,
## diputuskan pemilik proyek 2026-12-06): assets-src/ASET-SUMBER.md bagian 2.
image spr_zayn_default = "sprite/spr_zayn_default.webp"
image spr_lily_default = "sprite/spr_lily_default.webp"
## Sprite NPC: Suhendra, klien kasus 1 (pemilik hotel). Dibuat sendiri oleh
## pemilik proyek; asal-usul dan lisensi dicatat di
## assets-src/ASET-SUMBER.md bagian 2.
image spr_suhendra_default = "sprite/spr_suhendra_default.webp"
## Sprite NPC kasus 2 (Basuki, Ibu Sari, Kang Rudi) belum tersedia; jangan
## menambah referensi image sampai asetnya ada.

## Penempatan sprite (keputusan pemilik proyek 2026-12-06, D-55/D-56):
## - IHM (Zayn, Lily) selalu di KANAN; NPC/klien/narasumber di KIRI.
## - Saat hanya Zayn + Lily (tanpa NPC): keduanya tampil, Zayn di kanan (0.97),
##   Lily di kiri (0.03); sprite yang BUKAN pembicara dipudarkan (alpha 0.6).
## - Saat ada NPC: hanya pembicara yang tampil (Zayn/lily bergantian di slot
##   kanan), NPC di kiri; fade antar pembicara.
## Slot kanan dipakai versi setengah badan: sprite besar, pinggang di atas
## dialog box, dan menempel di tepi kanan (xalign 0.97) supaya tengah kosong.
transform spr_zayn_kanan:
    xalign 0.97
    yalign 0.0
    yoffset 110        # kepala di y≈110, pinggang (±745px asli) di y≈795
    zoom 0.92          # 1536px * 0.92 ≈ 1413px
    alpha 1.0

transform spr_zayn_kanan_pudar:
    xalign 0.97
    yalign 0.0
    yoffset 110
    zoom 0.92
    alpha 0.6

## Lily tinggi aslinya 2400px, jadi zoom-nya lebih kecil supaya tinggi layarnya
## setara Zayn (≈1416px). Pinggang ≈48,5% dari tinggi → y≈797, masih di atas
## dialog box (y=802).
transform spr_lily_kanan:
    xalign 0.97
    yalign 0.0
    yoffset 110
    zoom 0.59          # 2400px * 0.59 ≈ 1416px
    alpha 1.0

## Lily di slot kiri (berdua dengan Zayn, tanpa NPC): cermin dari slot kanan —
## menempel tepi kiri (xalign 0.03) supaya tengah kosong, setengah badan.
transform spr_lily_kiri:
    xalign 0.03
    yalign 0.0
    yoffset 110
    zoom 0.59
    alpha 1.0

transform spr_lily_kiri_pudar:
    xalign 0.03
    yalign 0.0
    yoffset 110
    zoom 0.59
    alpha 0.6

## Slot kiri untuk NPC/klien. Sprite ditampilkan setengah
## badan: zoom 0.92 membuat tinggi 1536px menjadi ±1413px, lalu yalign 0.0 +
## yoffset 110 menaruh kepala di y≈110 dan pinggang (bawah kemeja, ±745px dari
## atas sprite) di y≈795 — tepat di atas dialog box (tinggi 278px, y=802).
## Sisa tubuh di bawah pinggang tertutup dialog box, sesuai kebiasaan visual novel.
transform spr_npc_kiri:
    xalign 0.03
    yalign 0.0
    yoffset 110
    zoom 0.92
    alpha 1.0