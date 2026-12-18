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

## Penempatan sprite (keputusan pemilik proyek 2026-12-06, D-55/D-56):
## - IHM (Zayn, Lily) selalu di KANAN; NPC/klien/narasumber di KIRI.
## - Saat hanya Zayn + Lily (tanpa NPC): keduanya tampil, Zayn di kanan (0.80),
##   Lily di kiri (0.20); sprite yang BUKAN pembicara dipudarkan (alpha 0.6).
## - Saat ada NPC: hanya pembicara yang tampil (Zayn/lily bergantian di slot
##   kanan), NPC di kiri; fade antar pembicara.
## Tinggi sprite ±85% layar (≈918px dari 1080); zoom dihitung dari tinggi native.
transform spr_zayn_kanan:
    xalign 0.80
    yalign 1.0
    zoom 0.60          # 1536px * 0.60 ≈ 921px
    alpha 1.0

transform spr_zayn_kanan_pudar:
    xalign 0.80
    yalign 1.0
    zoom 0.60
    alpha 0.6

transform spr_lily_kanan:
    xalign 0.80
    yalign 1.0
    zoom 0.383         # 2400px * 0.383 ≈ 919px
    alpha 1.0

transform spr_lily_kiri:
    xalign 0.20
    yalign 1.0
    zoom 0.383
    alpha 1.0

transform spr_lily_kiri_pudar:
    xalign 0.20
    yalign 1.0
    zoom 0.383
    alpha 0.6

## Slot kiri untuk NPC/klien. Zoom dikalibrasi untuk sprite setinggi 1536px
## (1024x1536, sama dengan sprite Zayn dan Suhendra); sesuaikan bila sprite
## NPC baru punya tinggi native berbeda.
transform spr_npc_kiri:
    xalign 0.20
    yalign 1.0
    zoom 0.60          # 1536px * 0.60 ≈ 921px
    alpha 1.0