# Cahaya dan warna (28 Desember 2026)

Sumbernya kit Ricks: `RULEBOOK.md` aturan 34–36, `docs/07` bagian S2, `reference/kit-reports/lighting.md` dan `grade.md`. Dua laporan terakhir lama kelewat, padahal isinya angka dan resep.

## Aturan dari kit
- Keseluruhan terang: angka tengah sekitar 0,57 (siang).
- Bayangan kira-kira setengah terangnya bagian yang kena sinar, warnanya kebiruan. Jangan hitam, jangan cokelat.
- Minimal 4 keluarga warna per gambar. Jangan satu nada oranye.
- Putih harus putih. Langit biru jenuh.
- Gak pakai kurva film yang ngeredam warna.

## Kenapa episode 2 kelihatan kusam
- Kurva film di `engine.js` meredam warna, dan putih tokoh dikali 0,70 (`film/rupa.js`).
- Corak kotor di bahan (`nyata.js`) terlalu tebal.
- 86% warna layar cuma merah dan oranye.
- Bayangan sekitar 8 kali lebih gelap dari bagian terang.

## Setelan sekarang (dipilih user, 28 Desember 2026)
`CH` di `film-ep2/resto.js`: warna bersih (`nt:1`), langit pengisi kebiruan (`hi`), corak kotor 0,45, dinding hijau kebiruan (`tb:2`, yang lama `tb:0`). Gambar dari setelan ini **jangan** dilewatin `grade.make` lagi (`rakit.py` udah gak makai).
Cek angka: `python3 alat/ukur_warna.py nama=video.mp4`.

## Ray tracing (disimpan dulu, dipakai cuma kalau user berubah pikiran)
`alat/rt/`: ekspor satu saat dari three.js ke Blender Cycles, terus lampu gaya film (utama hangat, pinggir, langit). Dua gambar tes berhasil, 432–540 piksel, sekitar 1,5 menit per gambar di 2 inti CPU. Satu film penuh butuh GPU dan jembatan per gambar (kirim cuma benda yang berubah). Belum dibuat.

## Lengan gak nembus badan
`open/tabrak.js` memetakan bentuk luar badan dan kepala sekali, terus `rig()` di `open/rig.js` nyari arah siku yang bebas. Nyala kalau `c.R.tabrak` diisi (episode 2 di `dunia.js`). Episode 1 gak kena. Pengecek butuh paket `three-mesh-bvh`.
