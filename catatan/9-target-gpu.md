# Mesin target: GPU RTX 6000 (arahan user, 27 Desember 2026)

Video mulai episode 2 dikerjain buat RTX 6000. Tenaganya harus kelihatan di gambar, bukan cuma bikin render lebih cepat.

**Belum pasti:** mesinnya di mana dan kapan boleh dipakai. Kalau itu Colab, larangan Colab di `CLAUDE.md` tetap berlaku sampai user bilang boleh.

## Yang dinaikin, urut dari yang paling kelihatan
1. **Gerak halus.** Episode 1 cuma 6 lapis per gambar, jadi kelihatan berlapis pas ngebut. Naikin ke 32-64.
2. **Cahaya.** Bayangan lembut, pantulan beneran di logam dan kuah, cahaya mantul antar benda.
3. **Benda utama dihitung beneran.** Episode 2: kuah sup sebagai cairan sungguhan, cipratan, uap.
4. **Bahan.** Bulu ayam, kain jaket, karat, dan kayu yang tetap tajam pas kamera dekat.
5. **Keramaian.** Lebih banyak figuran, masing-masing gerak sendiri.
6. **Ketajaman.** Gambar digambar 2x lebih besar, baru dikecilin ke 1080 x 1920.

## Batas alat sekarang
three.js di Chrome pakai GPU buat gambar biasa, tapi gak pakai inti khusus pelacak cahaya di kartu RTX. Itu cuma kepakai lewat perender kayak Blender Cycles. User dulu mutusin gak pakai Blender, jadi jangan ganti sendiri.

**Usulan:** satu adegan pendek dibikin dua versi (three.js maksimal lawan Blender), user yang milih. Belum di-OK.

## Aturan kerja
- Desain dan tes gerak tetap di mesin kecil pakai gambar kasar. GPU cuma dinyalain kalau adegannya udah siap.
- Ukur dulu: 10 gambar di setelan final, catat waktu dan memori, baru kasih perkiraan.
- Render bisa dilanjutin kalau putus, dan hasilnya langsung disimpan keluar dari mesin.
- GPU gak nolong cerita yang bingung. Naskah dan gambar kasar di-OK dulu.
