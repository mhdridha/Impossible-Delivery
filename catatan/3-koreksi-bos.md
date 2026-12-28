# Koreksi dari bos

Semua ini pernah kejadian. Jangan diulang.

| Yang salah | Yang benar |
|---|---|
| Nentuin tema dulu baru riset | Riset niche dulu, baru tema |
| Cerita asing (berang-berang pakai parasut) | Pakai hal yang orang udah kenal, kayak kotak pizza |
| Abang diam, motor gak jalan | Motor beneran jalan, badan ikut gerak |
| Gerakan kaku, cuma getar | Gerak pakai berat badan: ancang-ancang, lepas, mendarat |
| Lompat dari atas kapal | Datang dari jalan, parkir, baru lompat. Harus masuk akal |
| Warna pucat | Cahaya terang dan berwarna |
| Aksi ngebor tanpa megang bor | Tangan megang bor |
| Diam-diam ganti cara karena server lambat | Cari sebab lambatnya, kasih tahu, baru putusin |
| Ngirim potongan 12 detik | Kirim video utuh |
| Brankas nyangkut di air dan gemetar | Cek tiap adegan utuh. Sisa adegan lama harus disembunyiin |
| Kamera diam di detik 20–33 | Pecah jadi beberapa sudut dengan perpindahan beda |
| Dua suara narator beda di satu video | Rekam semua kalimat dalam satu rekaman |
| Musik gak kedengeran di HP | Ukur volume musik seperti speaker HP, bukan speaker besar |
| Ngasih link | Kasih urutan menu |
| Jawaban kepanjangan dan teknis | Pendek dan polos |
| Penonton gak ngerti siapa ngapain dan kenapa (episode 1 gak pernah bilang ini pengiriman) | Tujuan dan bahaya jelas dalam 10 detik pertama |
| Semua episode soal order makanan | Topik ganti tiap episode, kayak Ricks |

## Yang dia suka
- Pembuka dengan aksi aneh, kamera masuk ke mata, tampilan matahari rendah, suara Lucan, lagu Pitfall.
- **Barang putih jangan ikut bersinar** (28 Desember 2026). User nanya kenapa ada cahaya kuning di ayam dan tokoh lain. Sebabnya batas pendar terlalu rendah dan matahari terlalu oranye. Pendar cuma buat lampu, api, dan percikan. Cek ayam dan topi koki tiap ganti cahaya.
- **Kontras dan cahaya episode 2 (28 Desember 2026).** User: kontrasnya belum pas, kayak gak ada cahaya. Hasil ukur (`alat/ukur_cahaya.py`): bagian gelap hampir hitam (2% tergelap di angka 5, Ricks 10–15), bagian terang gak nyampe putih (0,4% layar, Ricks 2–4%), dan tembok latar seterang tokohnya. Sebabnya: bayangan cuma dihitung di sekitar tokoh, jadi tembok jauh kena matahari rata, plus matahari sempat diredupin waktu ngilangin pendar kuning. Aturan: cek angka gelap dan terang lawan Ricks tiap episode, latar harus lebih redup dari tokoh, dan arah matahari harus kelihatan di tembok atau lantai.
- **Bagian badan tembus (28 Desember 2026).** User: bahu kanan abang nembus baju, cek semua tokoh dan adegan. Pengecek pertama nemu 122. Aturan: sebelum kirim video, jalanin `node alat/cek_tembus.cjs 8`, terus lihat langsung gambar tiap adegan. Angka doang gak cukup: tiang yang nembus ayam baru ketahuan dari gambar.
