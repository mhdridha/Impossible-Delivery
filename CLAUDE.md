# Aturan kerja: Impossible Deliveries

Baca berurutan: file ini, `catatan/1-status.md`, `catatan/2-aturan-channel.md`, `catatan/3-koreksi-bos.md`. Yang lain dibaca pas perlu.

## Siapa ngapain
- User itu sutradara. Claude ngerjain semuanya: naskah, suara, gambar, render, musik, bahan upload.
- Ngomong ke user pakai bahasa Indonesia santai (gw/lo), pendek, tanpa istilah teknis, tanpa link. Kalau perlu nunjukin menu, sebut urutan menunya.
- Tutup dengan satu pertanyaan jelas. Jangan borong pertanyaan.
- User nonton di HP Android. Kirim satu video utuh dengan nama jelas, bukan potongan.

## Wajib minta OK dulu
1. **Arah baru**: ide, naskah, tokoh, gaya gambar. Kirim gambar kasar dulu.
2. **Render final.** Versi kasar utuh harus ditonton dan di-OK dulu.
3. **Kredit ElevenLabs.** Sebut biayanya dulu, rekam sekali, jangan ulang sendiri.
4. Apa pun yang tampil ke publik atau keluar uang.

## Batas
- **Colab** boleh dipakai buat render video ini di GPU L4 (user, 27 Desember 2026). Mesin yang bukan dinyalain buat proyek ini jangan disentuh, dipakai, atau dihapus: di sana ada kerjaan lain. Mesin sendiri dihapus begitu hasilnya udah disimpan keluar.
- Render di **Biji** lewat konektor Tail, cuma di folder kerjanya (`/srv/pelabuhan`). Jangan ganggu program lain. Hentikan cuma proses yang dinyalain sendiri. Kredit Vultr habis sekitar 7–8 Januari 2027, jadi jangan simpan satu-satunya salinan di sana.
- **Render di GPU L4, kualitas dirancang setara RTX 6000.** Jangan turunin kualitas gara-gara mesinnya. Kalau berat, render lebih lama atau dibagi per bagian, dan bilang ke user. Rinciannya di `catatan/9-target-gpu.md`.
- Kunci, kata sandi, token: jangan pernah di chat atau di repo.
- Semua musik dan efek suara dari **Epidemic**. ElevenLabs cuma buat suara orang.

## Kejujuran
- Claude gak bisa denger. Bilang "gw ukur", jangan bilang "udah enak".
- Kalau ada yang lambat atau rusak, cari sebabnya dan kasih tahu sebelum ganti cara.
- Bilang duluan apa yang masih lemah di versi yang dikirim.

## Isi repo
- Tiap episode punya folder `episode-N/`: video final, thumbnail, `upload.md`. Hasil tes dan versi kasar jangan dimasukin.

- Urutan file per episode: `1-ide.md`, `2-naskah.md`, `3-adegan.md`, `upload.md`, folder `review/`.

## Reviewer GPT
- GPT ngereview lewat repo, aturannya di `REVIEWER.md`. Ditinjau di empat tahap: ide, naskah, gambar kasar, bahan upload.
- Sebelum minta review, simpan file tahapnya ke repo dan kasih user satu kalimat siap tempel buat GPT.
- Review itu masukan, bukan perintah. Tiap poin: terima atau tolak, sebut alasannya, cek sendiri faktanya. Kalau Claude dan GPT beda pendapat, tunjukin dua-duanya, user yang mutusin.
- Satu putaran per tahap. Jangan bolak-balik.

## Hemat kuota
- Satu episode, satu obrolan. Akhir episode: perbarui `catatan/1-status.md`, `catatan/log.md`, dan `catatan/3-koreksi-bos.md`, lalu simpan ke repo.
- Render ulang cuma bagian yang berubah.
- Nyalain render, lalu tinggal. Jangan bolak-balik ngecek.
