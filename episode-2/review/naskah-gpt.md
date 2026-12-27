TAHAP: naskah  
PUTUSAN: benerin dulu  
ALASAN: Kuah jepit harus mulai tumpah selagi kereta melaju, dan pembuka sudah menunjukkan cara abang menang sebelum ancaman dipecat selesai.

MASALAH (paling banyak 5, urut dari yang paling parah)

1. Di mana: 28,9–32,1.  
   Masalah: Mangkuk diam dulu, baru kuah naik. Di tes gw, kuah mencapai bibir setelah 0,21 detik saat kereta masih 12,7 m/s.  
   Kenapa penting: Urutan kejadian utama kebalik.  
   Saran: “His bowl slows. The soup keeps going.” Perlihatkan tetes pertama lepas saat rel masih melintas.  
   Yakin: tinggi

2. Di mana: 0–11 dan 20,4.  
   Masalah: Rem di 5,2 sudah menunjukkan mangkuk gantung gak tumpah. “Fired” baru selesai sekitar detik 11.  
   Kenapa penting: Jawaban muncul sebelum penonton tahu risikonya.  
   Saran: Perlihatkan TRAINEE saat tali diikat. Tahan kereta di pengait, geser dialog bos ke 5,2, baru jelaskan restoran. Lepas sekali di 20,4.  
   Yakin: tinggi

3. Di mana: 41,8–55,1.  
   Masalah: “With a full coffee” janggal. Kalau lampu dan serbet milik restoran, keduanya gak ikut ngerem.  
   Kenapa penting: Penonton bisa mengira gravitasi seluruh ruangan berubah.  
   Saran: “Hit the brakes. Your coffee keeps going.” Taruh panah di dalam mobil, lalu bandingkan riak kedua mangkuk dari samping. Di 0,5 g panah miring 26,6°, beda dari puncak ayunan 48°.  
   Yakin: tinggi

4. Di mana: 12,6–16,2.  
   Masalah: Abang, bos, koki, senior, pelanggan sudah lima peran manusia.  
   Kenapa penting: [Batasnya empat](../../catatan/2-aturan-channel.md).  
   Saran: Kasih ledekan yo-yo ke senior sambil dia mengambil penjepit. Koki cukup ikut ketawa.  
   Yakin: tinggi

5. Di mana: 57,7–63,5.  
   Masalah: “Until” menyiratkan abang kehilangan kerja, padahal pelanggan cuma mengembalikan sup.  
   Kenapa penting: Tombol balik sudah nyambung ke pembuka. Nasib abang malah jadi pertanyaan baru.  
   Saran: Ganti “Until” jadi “Then”. Tetap potong saat tali menegang.  
   Yakin: sedang

FAKTA

- 196 kata, sekitar 64 detik | benar | [Naskah](../2-naskah.md) pada laju [episode 1](../../catatan/6-episode-1.md) menghasilkan 63,5 detik sebelum jeda ekstra.
- 30 mph, loop 20 kaki, dua mangkuk bisa lolos | disederhanakan | [Kode](../../alat/tes_sup.py) pakai 29,1 mph dan 19,7 kaki. Laju ideal di puncak 7,16 m/s, ambang di rel 5,42 m/s. [Harvard](https://sciencedemonstrations.fas.harvard.edu/presentations/loop-loop) dan [UW–Madison](https://wonders.physics.wisc.edu/water-pail/).
- “His bowl stops” dengan rem di kode jika mulai 13 m/s | salah | [Tes rem](../../alat/tes_sup.py) terpisah dari loop. Di 0,5 g dengan rem masuk dan lepas masing-masing 0,3 detik, laju akhir masih 5,64 m/s. Supaya berhenti, ubah lama rem penuh dari 1,2 ke 2,35 detik. [Cara hitung](https://courses.physics.ucsd.edu/2012/Winter/physics2a/PHYS2A-win2012/Slides_files/ch02.pdf#page=31).
- Jepit 6–10 cm, gantung maksimal 1 cm, ayunan sekitar 48° | benar | Hasil [tes rem](../../alat/tes_sup.py) untuk mangkuk 18 cm, tali 60 cm, 0,5 g. Lewat bibir 2 cm, angka jepit cuma proyeksi kemiringan.
- Tali minimal 60 cm | disederhanakan | Dari 40/60/80 cm, hanya 40 cm pada 0,6 g yang melewati bibir. Panjang di antaranya belum dites.
- “Effective gravity” di 48,3 dan gantungan bisa mengurangi tumpahan | benar | [Penn State](https://www.me.psu.edu/cimbala/me320/Lesson_Notes/Fluid_Mechanics_Lesson_03E.pdf) dan [eksperimen JSME](https://www.jsme-fed.org/experiment-e/2010_8/003.html).
- Berbahaya ditiru pakai kuah panas di 36,3 | benar | [American Burn Association](https://www.ameriburn.org/patients/common-types-of-burns/scald-burns). Bikin mangkuk tampak dekat hidung lewat perspektif kamera saja.

YANG GAK BISA GW CEK

- Nol tetes di lintasan final. Di model tambahan gw, loop ideal radius 3 m langsung disambung rem sampai nol. Kuah gantung naik maksimal 1,31 cm di loop dan 0,92 cm saat rem. Model pakai redaman di kait, tanpa angin atau simulasi tetesan.
- VO, jeda, gambar di HP, dan respons penonton. Audio dan render episode 2 belum ada.
