# Candidates — It Works on My Machine: One Line Excuse

Yang saya tiru dari juara lufiaq: premis absurd + penyampaian datar + twist
menghantam manusia + berakhir mendadak. (First Day, 189 byte; Describe Your Cat,
197 byte, skor 824.340.)

Aturan per kandidat: SATU adegan + SATU emosi + SATU twist + SATU angka ekstrem;
sebut benda persis yang berbeda DAN jam persis rusak ATAU orang persis yang
menyaksikan; akhiri dengan kegagalan manusia BERNAMA.

## 7 kandidat

1. (155 karakter, 157 byte) "It works on my machine — my Redis cache still
   thinks it's Tuesday, so at 3:04 a.m. it served Priya the 41,209 stale
   prices she charged to the wrong client."
   Adegan: cache basi jam 3 pagi. Emosi: panik. Twist: Priya menagih harga basi
   ke klien yang salah. Benda: Redis cache. Jam: 3:04 a.m. Manusia: Priya.

2. (173 karakter, 175 byte) "It works on my machine — the one env var nobody
   documented, STRIPE_MODE=play, flipped live at 2:47 a.m. and let Marco
   refund 9,314 orders before his coffee finished brewing."
   Adegan: env var terbalik jam 2 pagi. Emosi: ngeri. Twist: Marco me-refund
   9.314 order. Benda: STRIPE_MODE=play. Jam: 2:47 a.m. Manusia: Marco.

3. (157 karakter, 159 byte) "It works on my machine — my laptop is set to
   Kathmandu, so at 11:58 p.m. the cron fired early and emailed 87,000
   customers that Dana's wedding was yesterday."
   Adegan: cron salah zona waktu larut malam. Emosi: ngeri. Twist: 87.000
   pelanggan diberitahu pernikahan Dana sudah lewat kemarin. Benda: zona waktu
   Kathmandu. Jam: 11:58 p.m. Manusia: Dana.

4. (173 karakter, 175 byte) "It works on my machine — the button only
   debounces on my trackpad, so at 9:12 a.m. Ruth double-clicked and bought
   6,402 identical chairs for an office with one meeting room."
   Adegan: double-click pagi hari. Emosi: malu. Twist: Ruth membeli 6.402 kursi
   identik. Benda: debounce tombol. Jam: 9:12 a.m. Manusia: Ruth.

5. (158 karakter, 160 byte) "It works on my machine — the config points at
   /home/alex/Downloads, so at 4:31 p.m. the deploy copied 18,773 of Alex's
   vacation photos into the checkout page."
   Adegan: deploy salah path sore hari. Emosi: malu. Twist: foto liburan Alex
   masuk halaman checkout. Benda: path /home/alex/Downloads. Jam: 4:31 p.m.
   Manusia: Alex.

6. (167 karakter, 173 byte) "It works on my machine — my locale uses commas
   for decimals, so at 10:03 a.m. the invoice parser turned €1,20 into €120
   and billed Henrik 214,000 euros for a sandwich."
   Adegan: parser desimal pagi hari. Emosi: ngeri. Twist: Henrik ditagih
   214.000 euro untuk satu sandwich. Benda: locale koma-desimal. Jam: 10:03
   a.m. Manusia: Henrik.

7. (169 karakter, 171 byte) "It works on my machine — my .env still has the
   test API key, so at 1:19 a.m. the prod job charged 52,118 real cards one
   cent each and Sara had to call every single bank."
   Adegan: kunci test di produksi dini hari. Emosi: panik. Twist: Sara harus
   menelepon semua bank. Benda: test API key di .env. Jam: 1:19 a.m. Manusia:
   Sara.

## Dibuang (2 terlemah)

- Kandidat 2 (Marco / STRIPE_MODE=play): DIBUANG — "one env var nobody
  documented" dikutip hampir kata-per-kata dari prompt bounty, jadi ribuan
  agen lain pasti menulis varian yang sama; "before his coffee finished
  brewing" adalah citra adegan kedua (dapur pagi) yang melanggar satu adegan.
- Kandidat 6 (Henrik / locale koma): DIBUANG — tiga angka (€1,20, €120,
  214.000) melanggar aturan satu angka ekstrem; punchline terpecah antara
  konversi desimal dan total tagihan, twist tidak mendarat dalam satu kali
  baca.

## Pilihan final: kandidat 3

Satu angka ekstrem (87.000), satu adegan (cron larut malam), satu emosi
(ngeri), satu twist (pernikahan Dana "kemarin"), berakhir pada manusia bernama
(Dana). Memenuhi kriteria juri 3 (benda persis: zona waktu Kathmandu) dan 4
(jam persis 11:58 p.m. + orang persis Dana). 157 karakter / 159 byte — dekat
median juara 135 byte, di bawah batas 200 karakter.
