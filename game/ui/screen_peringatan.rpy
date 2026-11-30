# Layar peringatan konten (FR-01, task M1.3).
#
# Semua warna dan ukuran di berkas ini dibaca dari game/ui/tokens.rpy — hasil
# tools/gen_tokens.py dari design-token.json. Tidak ada nilai warna/ukuran yang
# ditulis langsung (aturan M1.5 di MILESTONES.md).
#
# Peringatan ini tidak boleh dihapus atau dilemahkan (AGENTS.md bagian 7.2,
# PRD bagian 10). Interaksi pemain di layar ini sekaligus menjadi interaksi
# pertama yang membuat audio bisa berbunyi di build web (ARCHITECT bagian 3).
# Pola pemanggilan: ARCHITECT bagian 7.9.
#
# Catatan teknis: token berbentuk string ("48px") sementara sebagian properti
# Ren'Py butuh angka, jadi dipakai int(TOKEN_...[:-2]). Ekspresi ini dievaluasi
# saat layar/gaya dipakai, bukan saat berkas ini di-init — itu penting karena
# berkas ini diurutkan sebelum tokens.rpy pada prioritas init yang sama. Bila
# layar lain juga perlu angka dari token, helper bersama sebaiknya diusulkan
# sebagai berkas baru (perubahan arsitektur: MILESTONES R5/R8), bukan ditambal
# di setiap layar.

screen peringatan_konten():

    frame:
        background Solid(TOKEN_COMPONENT_CONTENT_WARNING_BG)
        xpadding int(TOKEN_COMPONENT_CONTENT_WARNING_PADDING[:-2])
        ypadding int(TOKEN_COMPONENT_CONTENT_WARNING_PADDING[:-2])
        xfill True
        yfill True

        vbox:
            xalign 0.5
            yalign 0.5
            spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])

            text "Peringatan konten":
                font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_DOSSIER
                size int(TOKEN_SEMANTIC_TYPOGRAPHY_TITLE[:-2])
                color TOKEN_COMPONENT_CONTENT_WARNING_ACCENT
                textalign 0.5

            text "Berkas Mistis menyentuh tema kekerasan seksual dan pembunuhan. Peristiwa itu hanya disiratkan lewat petunjuk dan kesaksian — tidak digambarkan secara langsung, tanpa kekerasan grafis. Meski begitu, nadanya berat, dan sebagian orang mungkin merasa terganggu.":
                font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
                size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
                color TOKEN_COMPONENT_CONTENT_WARNING_FG
                textalign 0.0

            # Catatan tempel: elemen berkas kasus (PRD bagian 11) dari token
            # component.sticky-note. 'text' tidak menerima background, jadi
            # latarnya dibuat oleh frame pembungkus.
            frame:
                background TOKEN_COMPONENT_STICKY_NOTE_BG
                xpadding int(TOKEN_COMPONENT_STICKY_NOTE_PADDING[:-2])
                ypadding int(TOKEN_COMPONENT_STICKY_NOTE_PADDING[:-2])

                text "Permainan ini ditujukan untuk pemain berusia 17 tahun ke atas.":
                    color TOKEN_COMPONENT_STICKY_NOTE_FG
                    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
                    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])

            text "Anda bisa keluar sekarang — belum ada kemajuan yang hilang karena permainan belum dimulai.":
                font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
                size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
                color TOKEN_COMPONENT_CONTENT_WARNING_FG
                textalign 0.0

            hbox:
                style_prefix "peringatan"
                spacing int(TOKEN_SEMANTIC_SPACING_SECTION[:-2])
                xalign 0.5

                textbutton "Lanjutkan":
                    action Return()

                # Keluar = kembali ke menu utama, bukan menghentikan proses.
                # Di build web Quit() bisa tidak berfungsi (ARCHITECT bagian 3),
                # sementara PRD bagian 10 hanya meminta "pilihan untuk keluar".
                textbutton "Keluar":
                    action MainMenu()


# Gaya tombol mengikuti style_prefix "peringatan" di atas. Semua nilai dari
# token. Padding-y memakai spacing 12px, BUKAN component.button.padding-y (8px),
# karena token tombol + font 20px hanya menghasilkan tinggi ±36px, di bawah
# target sentuh minimum 48px (PRD bagian 9, AGENTS.md bagian 5). Ketegangan dua
# token ini perlu diputuskan di design-token.json (M1.4); sampai itu, tinggi
# yang memenuhi target sentuh yang dipakai.
style peringatan_button is button:
    background TOKEN_COMPONENT_BUTTON_BG
    hover_background TOKEN_COMPONENT_BUTTON_HOVER_BG
    idle_color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])
                    xpadding int(TOKEN_COMPONENT_BUTTON_PADDING_X[:-2])
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])

style peringatan_button_text is button_text:
    color TOKEN_COMPONENT_BUTTON_FG
    hover_color TOKEN_COMPONENT_BUTTON_FG
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_COMPONENT_BUTTON_FONT_SIZE[:-2])