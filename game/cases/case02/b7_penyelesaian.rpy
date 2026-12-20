## Kasus 2 — Penyelesaian (spec kasus 2 §8, §11).
## Zayn melaporkan hasil analisis apa adanya ke Basuki, lalu pemain memilih
## cara penyelesaian. Jasad sudah ditemukan dan digali di kebun
## (c02_kebun_gali), jadi pilihan di sini bukan "menggali" lagi, melainkan
## cara menindaklanjuti temuan itu:
##   "pemakaman"  -> "Serahkan jasad untuk dikuburkan layak" (c02_baik bila analisis benar)
##   "pengusiran" -> "Serahkan ke Basuki dan polisi"          (c02_netral bila benar)
##   "tutup"      -> "Tutup kasus"                            (c02_buruk)
## Pemetaan akhir tetap milik core/endings.rpy (selesaikan_kasus): analisis
## salah/sebagian atau meteran ekstrem juga menentukan ending buruk/netral.
##
## Setelah laporan ditutup, penutup telepon koordinator dijalankan lewat
## c02_b8_penutup (mengakhiri sesi dan kembali ke menu utama).

label c02_b7_penyelesaian:
    scene expression Solid(TOKEN_PRIMITIVE_COLOR_INK__950) with fade
    "Balai desa pagi itu lebih ramai. Basuki sudah duduk di mejanya, dan beberapa warga berdiri di dekat pintu."

    show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
    show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
    z "Pak Basuki. Kami sudah menyelesaikan pemeriksaan."
    basuki "Kumaha? Naha éta kuyang?"
    z "Tidak. Yang mengetuk jendela dan mencuri ternak adalah orang. Warga kampung sebelah."

    $ hasil_c02_akhir = hasil_analisis.get("c02", "")

    if hasil_c02_akhir == "benar":
        z "Bukti mengarah ke manusia. Kuburan di kebun sudah kami buka, dan catatan korban menyebut nama pelakunya."
        basuki "Jadi... salah sahiji warga urang dikurebkeun di tukang imah Kang Rudi?"
        z "Ya. Karena dia melihat pencurian itu."
    elif hasil_c02_akhir == "sebagian":
        z "Simpulan kami baru sebagian. Bukti mengarah ke manusia, tapi belum semua simpul tertutup."
        basuki "Cekap kanggo naon?"
        z "Cukup untuk bertindak hati-hati. Belum cukup untuk memastikan semuanya."
    elif hasil_c02_akhir == "salah":
        z "Simpulan kami keliru. Saya tidak akan memaksakan jawaban yang tidak didukung bukti."
        basuki "Teras naon nu tiasa dilakukeun ku urang?"
        z "Saya akan sampaikan apa adanya. Maaf."
    else:
        z "Bukti kami belum cukup untuk menyimpulkan apa pun."
        basuki "Naon?"
        z "Saya mencatat itu apa adanya."

    show spr_zayn_default as zayn at spr_zayn_kanan_pudar with dissolve
    show spr_lily_default as lily at spr_lily_kiri with dissolve
    l "Pak Basuki. Warga berhak tahu, tapi jangan sampai main hakim sendiri."
    basuki "Abdi ngartos. Teras naon nu kedah urang lakukeun ayeuna?"
    hide zayn with dissolve
    hide lily with dissolve

    menu:
        "Apa keputusanmu?"

        "Serahkan jasad untuk dikuburkan layak":
            $ cara = "pemakaman"
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Kuburan di kebun sudah kami buka dan catat. Kami minta izin memindahkan jasadnya supaya bisa dikuburkan dengan layak; barang buktinya kami serahkan ke polisi."
            basuki "Upami kitu, abdi badé ngumpulkeun warga sareng ngahubungi pulisi. Jasadna kedah dikurebkeun kalayan pantes."
            hide zayn with dissolve
            hide lily with dissolve

        "Serahkan ke Basuki dan polisi":
            $ cara = "pengusiran"
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Kami serahkan temuan di kebun ke Bapak dan polisi. Pemindahan dan penguburan jasadnya kami biarkan menjadi keputusan pihak berwenang."
            basuki "Cekap kitu heula? Sahenteuna warga terang palakuna sanes hantu."
            hide zayn with dissolve
            hide lily with dissolve

        "Tutup kasus":
            $ cara = "tutup"
            show spr_zayn_default as zayn at spr_zayn_kanan with dissolve
            show spr_lily_default as lily at spr_lily_kiri_pudar with dissolve
            z "Kami menutup kasus ini tanpa menindaklanjuti temuan di kebun."
            basuki "Upami kitu abdi kedah ngabéjaan warga yén IHM henteu mendakan naon-naon."
            z "Ya. Saya mencatatnya apa adanya."
            hide zayn with dissolve
            hide lily with dissolve

    $ laporan = selesaikan_kasus({"kasus": "c02", "cara": cara})

    call screen laporan

    $ c02_kasus_selesai = True

    call c02_b8_penutup
    return
