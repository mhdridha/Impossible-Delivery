# Status (28 Desember 2026)

## Episode 1: selesai, tinggal upload
- Video final: `episode-1/video-final.mp4`, 1080 x 1920, 60,6 detik.
- Judul, deskripsi, thumbnail: `episode-1/upload.md` dan `episode-1/thumbnail.jpg`.
- Lagu: Pitfall, Arthur Benson (Epidemic). Efek: 72 efek dari file asli Epidemic.

## Yang nunggu user
1. Pilih judul. Saran utama: The Pizza Box That Beat a Bank Vault.
2. Sambungin channel YouTube di akun Epidemic, **sebelum** upload.
3. Upload. Habis itu catat tanggal dan hasilnya di `catatan/log.md`.

4. Putusin: ganti dua kalimat biar lebih jelas ("It's a delivery. To the ocean floor." dan "...it gets crushed."), atau biarin.
5. Nama channel baru, soalnya niche udah melebar.

## Kelemahan yang udah diketahui
- Kamera masih kalem di detik 5–7 (papan taruhan) dan 41–42 (kapal Pancake).
- Pas gerak paling cepat, gambar kelihatan berlapis kalau di-pause. Kalau mau lebih halus, naikin N dari 6 ke 10 (waktu render ikut naik).
- Teks "Pancake." nimpa tulisan PANCAKE di kapal, detik 41,8.
- Naskah di Claude Docs "Naskah Impossible Deliveries" masih versi lama. Yang benar ada di `catatan/6-episode-1.md`.

## Episode 2
Sup digantung di roller coaster, topik sains. Naskah dikunci, suara selesai (64,2 detik, `film/suara-ep2/`).

**Versi bergerak kasar selesai, 64,2 detik, udah dikirim ke user. Nunggu OK dia.** User minta jalan tanpa nunggu review gambar dari GPT (28 Desember).

Kode di `film-ep2/`:
- `gerak.js` = semua 40 adegan bergerak (kamera, tokoh, kereta). Waktu tiap adegan di `waktu.json`, gerak mulut di `mulut.json`.
- `cair.js` = kuah dan kopi beneran cair. `barang.js` = mangkuk dibelah, yo-yo, meja kecil. `resto`, `tokoh`, `dunia`, `mobil`, `jalur` = tempat, pemain, dan jalur dari hitungan.
- Render: `bash alat/render_kasar.sh ../film-ep2/gerak out/k1 3 .36 2 30 [adegan,adegan]`. Gabung: `python3 film-ep2/rakit.py out/k1 suara.mp3 hasil.mp4 720`.
- Biji: foldernya `/srv/pelabuhan/ep2`. Jatah memorinya 6 GB, jadi paling banyak 3 proses. 5 proses langsung mati semua. Di sini lebih cepat tanpa `cepat.env`.

**Cahaya baru (usulan, nunggu OK user):** setelannya di `CH` paling atas `film-ep2/resto.js`. Matahari per lajur di latar, latar diredupin, garis terang di pinggir tokoh, bayangan gak sehitam dulu. Video kasar yang udah dikirim masih cahaya lama. Habis OK: render ulang kasar semua adegan.

Yang masih lemah:
- Belum ada lagu dan efek suara.
- Gambar masih pecah karena ukuran render kecil.
- Loncatan kuah dilebihin dari hitungan biar kelihatan kartun. Mangkuk gantungnya pas hitungan.
- Pemandangan luar mobil (adegan kopi) masih polos.

Habis OK: efek + lagu Epidemic, tes 10 gambar di L4 buat hitung waktu dan biaya, baru render final. Soal Colab ditunda user, tanya lagi pas mau render final.
