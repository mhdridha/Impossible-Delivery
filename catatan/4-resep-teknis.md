# Resep teknis

## Pasang
```
npm install            # three 0.188, puppeteer-core
pip install opencv-python-headless numpy scipy pillow librosa pocketsphinx
gcc -O3 -march=native cloud.c -o cloud -lm     # cuma kalau mau bikin awan baru
```
Butuh Google Chrome di `/usr/bin/google-chrome` dan ffmpeg. Semua perintah dijalanin dari folder utama repo.

## Cara filmnya jalan
- Adegan ditulis di three.js, digambar satu-satu di Chrome tanpa layar. Satu gambar = N gambar kecil yang dirata-rata (blur gerak, fokus, bayangan halus).
- `film/utuh.js` = daftar adegan. `film/peta.json` = jam film: durasi, awal-akhir tiap adegan, waktu tiap kata. Adegan ngikut suara, bukan sebaliknya.
- `KT('kata',2)` = kapan kata itu diucapkan kedua kalinya. Pakai ini buat aksi, jangan angka mati.
- Adegan: a–f pembuka, x–y saingan dan masuk mata, B laut gelap, n1–n6 cerita kotak kedua sampai kapal, m1–m2 BANG kedua dan ketiga, Q C D E F G penjelasan.
- Kamera: `film/enam.js` (laut gelap), `film/tiga.js` (bos, kotak baja, kardus). Tiap kamera = tabel titik, baris pertama waktu.
- Tiap adegan harus bisa digambar acak urutannya. Kalau ada sisa dari adegan lain, hasilnya gemetar.

## Perintah
| Mau apa | Perintah |
|---|---|
| Coba gambar diam | `alat/coba.sh mata,x,y,sun "x:12.3,12.6" coba 8 230` |
| Render bagian | `mesin/bagian.sh out/tes 3 .4 "x:11.9,13.2:mata,x,y,sun:3"` |
| Render utuh kasar | `mesin/film.sh out/kasar 3 .4 28.08` (sekitar 20 menit di Biji) |
| Render final | `mesin/film.sh out/final1 6 1 28.08` (1 jam 45 menit di Biji) |
| Kecilin buat diunduh | `python mesin/kecilkan.py out/kasar out/kasar.tar` |
| Gabung jadi video | `SUARA=musik/campuran-pitfall.wav python film/join_utuh.py out/final1 out/episode-1.mp4` |

Nama file yang ada kata `kasar` digabung cepat, selain itu kualitas penuh.

Kelompok adegan (SETS): a–f = `hook`; x, y = `mata,x,y,sun`; B, m1, m2, Q, C, E, F, G = `gelap,dark`; D = `kelas,dock`; n1–n6 = `dok`. Ekor B mulai detik 28,08 = `gelap,dark,dok`.

## Cek wajib sebelum ngirim
1. Lihat satu lembar gambar dari seluruh film, bukan cuma bagian yang diubah.
2. `python alat/getar.py out/xxx` di bawah 3%, kecuali pas BANG.
3. `python alat/qa_motion.py video.mp4`: semua lolos kecuali potongan langsung.
4. `python alat/volume_hp.py video.mp4`: celah antar kata sekitar -13 (10%) dan -17 (5%), sama kayak Ricks.
5. `python alat/kata_ketutup.py campuran.wav`: gak ada kata di bawah 2.
6. Volume akhir -14 LUFS, puncak di bawah -2.

## Jebakan yang pernah kena
- Biji pakai penggambar llvmpipe. Setelan di `cepat.env` bikin jauh lebih cepat. Muat dulu sebelum render, pakai `LP_NUM_THREADS=2`.
- Perintah ke Biji mati sekitar 215 detik. Kerjaan panjang pakai job latar belakang.
- Unduh dari Biji sekitar 0,6 MB per detik. Kecilin gambarnya dulu, atau gabung videonya di Biji.
- Kamera di atas 3,1 meter dekat dermaga ketabrak bendera.
- Helm putih dekat kamera bikin silau.

## Pelajaran dari render final episode 1
- Waktu nyata: 1.849 gambar, 1 jam 55 menit di Biji (18:29 sampai 20:24).
- Gabungan mentahnya 458 MB. Kompres dua putaran ke 11,5 Mbps jadi 86 MB, pas buat HP dan GitHub (batas 100 MB per file). Setelan dua putaran harus sama persis, jangan nambah `-g` cuma di putaran kedua.
- Alur: `mesin/final.sh` di Biji, kompres di Biji, unduh, lalu pasang suara dengan `-c:v copy` dan `loudnorm=I=-14:TP=-2:LRA=11`.
