# Suara dan musik

## Narator
- **Lucan** (Lucan Rook) di ElevenLabs. Bos dermaga: **Adam**. Cari namanya lewat daftar suara.
- Setelan yang dipakai di dua episode: model `eleven_v4`, setelan bawaan, satu hasil. Tiap paragraf dibuka penanda gaya: `[energetic] [talking fast]`, `[tense]`, `[deadpan]`, `[amused]`, `[curious]`, `[mischievously]`.
- Harga: setengah kredit per huruf, penanda ikut dihitung. Minta harga dulu lewat `estimate_only`, dan `generations_count` harus 1 (bawaannya 2, jadi bayar dobel).
- Suara lain episode 2: bos = Adam, pelayan senior = Lord Alistair, pelanggan = Ann Hawes. Total 651 kredit.
- Penyusun kalimat buat episode baru: `alat/susun_suara.py`, daftarnya di `film/suara-ep2/daftar.json`.
- Satu rekaman buat seluruh naskah. Biaya episode 1: 618 kredit buat Lucan. Sebut biaya, tunggu OK.
- Jangan dipercepat atau diperlambat. Yang boleh diatur cuma jeda antar kalimat (`film/susun4.py`).
- Waktu tiap kata dicari gratis di mesin sendiri: `python film/sejajar.py rekaman.mp3 naskah.txt hasil.json`.

## Musik
- Dari Epidemic, lagu baru tiap video. Cek `catatan/log.md`.
- Jalan terus, berhenti mendadak sebelum BANG, masuk lagi pas hitungan, teredam pas penjelasan di air, kebuka lagi di akhir, selesai bareng kata terakhir.
- Pemasangnya `musik/susun_musik.py 9 4.5` (dijalanin dari folder `musik`).
- Lagu ngalah kalau ada kata yang ketutup.

## Efek suara
- Dari Epidemic. `musik/efek-epidemic.json` = 244 efek yang udah dicari, lengkap dengan nomornya. `dipakai_ep1` di atas 0 berarti kepakai.
- Kira-kira 8 bunyi per 10 detik. Kamera gerak dapat "wus", benda jatuh dapat bunyi bahannya.
- Efek ngalah kalau ada kata yang ketutup, kecuali BANG dan crunch.
- **Episode 2 pakai `alat/bunyi.py`**: tulis daftar bunyi dengan nomor efek dan waktunya, langsung jadi.
- Campuran episode 1 (`film/mix_utuh.py`) cara lama. Dia butuh dua folder efek gratis yang gak ada di repo, cuma buat contekan waktu dan volume. Hasil akhirnya udah disimpan di `musik/campuran-pitfall.wav`.

## Hak pakai
- Epidemic: channel YouTube user harus disambungin di akun Epidemic sebelum upload.
- Jangan unggah lagu atau efek mentahnya ke tempat umum.

## Cara ambil file asli dari Epidemic
- Link unduhannya cuma hidup sekitar 5 menit. Ambil per 20 efek, langsung unduh.
- Pakai sedikit efek tapi sering, jangan 97 efek beda. Tiap efek makan kuota pas diambil. Target episode 2: 25-30 efek.
- Pilih pakai file contoh dulu, ambil yang asli setelah user OK.
