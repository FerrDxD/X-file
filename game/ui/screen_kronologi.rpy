## Layar urutan kronologi (M9.5). Displayable only (R3): pemain mengklik kartu
## untuk menyusunnya; evaluasi ada di `core/kronologi.rpy`, konten kasus.
## `Return(list(urutan))` bila lengkap + Periksa; `Return(None)` bila keluar.
## Tidak ada `threading`. Target sentuh ≥48px. Area klik persegi, konten kartu
## bisa bertabrakan aman; posisi penuh diserahkan ke screen ini.

screen kronologi(items, judul="Susun kronologi"):

    modal True

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1500
        ysize 800
        background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
        padding 24

        vbox:
            spacing 14

            text judul:
                style "say_label"
                xalign 0.5

            if kronologi_urutan:
                text _("Urutan kamu — klik kartu sesuai kejadian paling awal dulu."):
                    xalign 0.5
            else:
                text _("Klik kartu sesuai kejadian paling awal dulu."):
                    xalign 0.5

            ## Kartu yang belum dipakai bisa diklik; yang sudah dipakai mati.
            vbox:
                spacing 10
                for item in items:
                    textbutton item["judul"]:
                        style "choice_button"
                        yminimum 48
                        xsize 1200
                        xalign 0.5
                        action SetVariable(
                            "kronologi_urutan", kronologi_urutan + [item["id"]])
                        sensitive item["id"] not in kronologi_urutan

                    if item["teks"] is not None:
                        text item["teks"]:
                            xalign 0.5
                            xsize 1180
                            text_align 0.5

            ## Urutan yang kamu susun sejauh ini.
            if kronologi_urutan:
                vbox:
                    spacing 4
                    xalign 0.5
                    for i, pilihan in enumerate(kronologi_urutan):
                        text ("%d. %s" % (
                            i + 1,
                            [c["judul"] for c in items if c["id"] == pilihan][0])):
                            xalign 0.5

            hbox:
                spacing 12
                xalign 0.5

                textbutton _("Reset"):
                    style "choice_button"
                    xminimum 48
                    yminimum 48
                    action SetVariable("kronologi_urutan", [])

                if len(kronologi_urutan) == len(items):
                    textbutton _("Periksa"):
                        style "choice_button"
                        xminimum 48
                        yminimum 48
                        action Return(list(kronologi_urutan))

                textbutton _("Keluar"):
                    style "choice_button"
                    xminimum 48
                    yminimum 48
                    action Return(None)
