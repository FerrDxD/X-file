## Layar survei lokasi (FR-05, M3.1). Setiap hotspot adalah tombol transparan
## dengan area koordinat 1920x1080 (gui.init di gui.rpy). Hanya hotspot yang lolos
## syarat yang tampil. Hasil dikembalikan lewat Return: id hotspot, "berkas"
## (buka layar berkas), "lily" (Tanya Lily), atau "keluar".

screen survei(lokasi):

    for h in daftar_hotspot(lokasi):

        button:
            area h["area"]
            style "survei_hotspot"
            action Return(h["id"])

    hbox:
        xalign 0.5
        yalign 1.0
        spacing int(TOKEN_PRIMITIVE_SPACING__4[:-2])

        textbutton _("Tanya Lily"):
            style "survei_tombol"
            action Return("lily")

        textbutton _("Berkas"):
            style "survei_tombol"
            action Return("berkas")

        textbutton _("Kembali"):
            style "survei_tombol"
            action Return("keluar")


style survei_hotspot is button:
    background None
    hover_background TOKEN_COMPONENT_HOTSPOT_HOVER_BG

style survei_tombol is button:
    background Solid(TOKEN_SEMANTIC_COLOR_SURFACE)
    hover_background Solid(TOKEN_SEMANTIC_COLOR_SURFACE_ELEVATED)
    ysize int(TOKEN_PRIMITIVE_TOUCHTARGET_MIN[:-2])
    xpadding int(TOKEN_PRIMITIVE_SPACING__6[:-2])
    ypadding int(TOKEN_PRIMITIVE_SPACING__3[:-2])

style survei_tombol_text is button_text:
    font TOKEN_SEMANTIC_TYPOGRAPHY_FONT_UI
    size int(TOKEN_SEMANTIC_TYPOGRAPHY_BODY[:-2])
    color TOKEN_SEMANTIC_COLOR_FOREGROUND
    hover_color TOKEN_SEMANTIC_COLOR_FOREGROUND
