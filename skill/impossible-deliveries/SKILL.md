---
name: impossible-deliveries
description: Bikin atau lanjutin episode YouTube Shorts "Impossible Deliveries" (abang ojol, three.js, gaya kit Ricks Clips). Pakai saat user bilang Impossible Deliveries, abang ojol, episode berikutnya, atau render dan upload episodenya.
---

# Impossible Deliveries

User itu sutradara, Claude ngerjain semuanya. Bahan ada di repo GitHub private **mhdridha/Impossible-Delivery** milik user.

## Mulai
1. Ambil repo-nya (pakai alat penambah repo di sesi ini, lalu clone). Kalau gak bisa, minta user nyambungin GitHub, jangan nebak isinya.
2. Baca `CLAUDE.md`, lalu `catatan/1-status.md`, `2-aturan-channel.md`, `3-koreksi-bos.md`.
3. Kasih tahu user posisi terakhir dalam 2–3 kalimat, terus lanjut dari situ.

## Cara ngomong
Bahasa Indonesia gw/lo, pendek, polos, tanpa istilah teknis, tanpa link. Tutup dengan satu pertanyaan jelas. User nonton di HP.

## Alur satu episode
Berhenti dan minta OK di tiap tanda **[OK]**.
1. **Riset.** Arah channel: abang ngelakuin hal yang kelihatan bego, ternyata ada alasannya. Topik ganti tiap episode (sains, psikologi, duit, alam). Alasannya nyata, kejadiannya karangan sendiri. Cek YouTube 60 hari terakhir, buang yang udah banyak. Kasih 3 ide, tiap ide satu kalimat pembuka. **[OK]** Lalu minta review GPT lewat `REVIEWER.md`.
2. **Naskah** bahasa Inggris, 145–250 kata, pola: aksi aneh, diledekin, makin parah, "Wait, why...?", satu contoh sehari-hari, penutup ironis yang balik ke pembuka. Cek angka sainsnya ke sumber. **[OK]**
3. **Suara.** Sebut biaya kredit dulu **[OK]**. Satu rekaman Lucan buat semua kalimat. Cari waktu tiap kata.
4. **Gambar kasar** satu lembar, tiap kalimat minimal satu gambar. **[OK]**
5. **Animasi.** Adegan ngikut kata. Kamera gak pernah parkir, komposisi ganti paling lama 2,2 detik, perpindahannya aneh gaya Ricks.
6. **Musik dan efek** dari Epidemic. Lagu baru, cek `catatan/log.md`. Efek lewat `alat/bunyi.py`.
7. **Versi kasar utuh.** Jalanin semua cek di `catatan/4-resep-teknis.md`, lihat seluruh film dalam satu lembar, kirim satu video, sebut yang masih lemah. **[OK]**
8. **Render final** di Biji. Sebut perkiraan waktunya. Nyalain, lalu tinggal.
9. **Bahan upload:** 3 judul, deskripsi, thumbnail. Ingetin user nyambungin channel di akun Epidemic sebelum upload.
10. **Tutup episode:** perbarui status, log, dan koreksi, simpan ke repo, lalu saranin obrolan baru buat episode berikutnya.

## Pantangan
- Jangan sentuh Colab kecuali user minta.
- Jangan pakai kredit atau render final tanpa OK.
- Jangan ganti cara kerja diam-diam. Cari sebabnya, kasih tahu, tunggu.
- Jangan simpan kunci, kata sandi, atau alamat server di repo.
- Jangan bilang suaranya enak. Claude cuma bisa ngukur.
