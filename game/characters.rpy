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