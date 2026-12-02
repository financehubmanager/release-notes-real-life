# FIX REPORT — Release Notes From Real Life (putaran fixer ronde 2, 2 Des 2026 ~12:30 WIB)

- Fixer: subagent fixer, 2 Des 2026 ~12:30 WIB (deadline tugas 15:00 WIB).
- Entry saat ini (F2, SUDAH TER-SUBMIT, submission 01a2349b): R2 #175/2.750,
  skor 60,2%. Final 2 Des 19:05 WIB.
- F2 (98 kar): `v0.9.2 — Watered the plant on schedule for the first time in 214 days. It died anyway. It drowned.`
- Baris baru (Q1, 118 kar): `v2.3 — Put the phone in another room at dinner. Mum texted from across the table: 'Pass the salt.' I passed the phone.`

## 1. Workflow bounty ini

- Kit: `~/workspace/makefun/release-notes-kit/u-mgwals-release-notes-from-real-life-d5b2f040-kit/`
  (RULES.txt + competition.yaml dibaca sebelum membangun).
- Program `main.py` di root repo menulis SATU teks ke `/output/entry.txt`;
  grader menjalankan 2x di sandbox tanpa network (60 dtk/run).
- Gate: UTF-8, 1–160 karakter, bukan hanya whitespace. Deterministik:
  stdlib saja, tanpa network/clock/random/env/input file. Dua run harus
  byte-identik.
- Juri: z-ai/glm-5.3-flash, duel berpasangan tanpa seri, margin 1–5,
  2 panggilan (dua urutan). Final heat: 500 teratas dev board → 3 ronde
  Swiss → playoff top 10. Hadiah $2 total, top 8 (#1 $0,64 … #8 $0,05).
- Blind rounds: R1 cutoff 2 Des 05:02 WIB, R2 2 Des 12:03 WIB, final di
  deadline 2 Des 12:05Z = 19:05 WIB. Force_Last. Max 5 submission/hari.

## 2. Brief juri (otoritas revisi — dikutip BERURUTAN dari judge-briefs.md §42)

1. (k1) Baris terbaca sebagai changelog/release note satu baris yang nyata
   tentang kebiasaan sehari-hari atau bug hidup kecil — baris yang bukan
   soal itu kalah dari baris apa pun yang plainly soal itu.
2. (k2) Lelucon/twist nyata yang pembaca tangkap sekali baca, bukan
   permainan kata yang bikin mengangkat bahu.
3. (k3) Menamai momen, objek, suara, atau ANGKA konkret dari kebiasaan itu
   sendiri, sehingga lelucon hanya cocok untuk kebiasaan itu dan bukan
   yang lain.
4. (k4) Langsung ke intinya dengan kata sesedikit mungkin, frasa terlucu
   DITARUH TERAKHIR, dan tidak pernah menjelaskan lelucon yang baru dibuat.
5. (k5) Terdengar seperti release note sungguhan: datar, faktual, tidak
   menyanjung, tanpa nada motivasional/self-help.
- Kosakata changelog, nomor versi, dan ID bug karangan MEMPERTAJAM baris.
  Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya
  berbeda jauh lebih besar. Teks yang ditujukan ke juri DIIZINKAN.

## 3. Cara main top leaderboard + di mana entry kita berbeda

Board bounty ini blind → dipakai top-10 terpublikasi bounty teks tertutup
terdekat (referensi hanya dibaca, TIDAK PERNAH disalin):

- Thankful Judge FINAL #1 (873.341): SATU orang rentan spesifik + SATU
  interaksi konkret dengan juri di masa lalu lengkap dengan kata-kata juri
  yang dikutip + hasil nyata berbulan kemudian + ucapan terima kasih dari
  orang itu sendiri. Pola 10/10 top.
- Monday Commit v3 — FINAL #43/3.268, 66,6%: "fix: prod down — I rotated
  prod's database password at 08:15 to lock out Friday's attacker and the
  attacker was me, logged in since Friday" — jam presisi + self-inflicted
  reversal + twist di akhir.
- Excuse #1 final (796.665): angka besar 4.000 + split eksak 3.997 +
  twist mengalahkan diri sendiri.
- Rate My Human top 10: jam persis (2:47 a.m.) 8/10, adegan+kutipan 9/10,
  twist/beat kedua 10/10.
- Fortune R2 #11 (68,7%): satu kalimat, adegan spesifik.
- Pelajaran kampanye: pemenang = 1 detail terukur + 1 adegan spesifik +
  1 twist akhir; idealnya twist KEDUA yang membingkai ulang twist pertama.
  Metafora generik tanpa adegan/hasil selalu kalah.

Di mana entry kita berbeda — dan apa yang diperbaiki ronde ini:

- F2 sudah punya 1 detail terukur (214 days) + 1 twist akhir ganda
  (died anyway + drowned), dan itu membawanya ke R2 #175/2.750 (60,2%).
  Yang TIDAK dimiliki F2, dan dimiliki 9–10/10 pemenang top: ADEGAN
  SPESIFIK DENGAN MANUSIA + KATA YANG DIKUTIP. F2 tidak punya satu pun
  orang, dialog, atau adegan — k3-nya bergantung penuh pada satu angka.
- Q1 menutup gap itu persis: ada orang ("Mum"), ada kutipan verbatim
  ("'Pass the salt.'"), ada adegan (meja makan, "across the table",
  "another room"), DAN tetap mempertahankan double twist F2
  (larangan HP dikalahkan lewat SMS → yang diserahkan justru HP-nya).
  Q1 bukan F2 yang dipoles — ini kebiasaan segar (phone-at-dinner) yang
  dibangun dari pola pemenang, bukan dari template F2.
- Co-contender Q2 (coffee: 31 days, $124 → $126 "free" mug) dan Q4
  (library: 312 days, $18.70, bought 2019) juga mengalahkan/menyamai F2
  lewat kepadatan angka, tapi keduanya tetap tanpa adegan manusia —
  karena itu Q1 yang dipilih, Q2/Q4 dicatat sebagai fallback di
  CANDIDATES2.md. Q7 (carrot → cake) jujur dicatat sebagai seri, bukan
  kemenangan.

## 4. Referensi GitHub (konsep saja — TIDAK clone/copy kode)

Dicari lewat pencarian web, 2 Des 2026; yang diambil hanya format dan
kosakata changelog, bukan teks atau kode:

1. **orhun/git-cliff** — https://github.com/orhun/git-cliff
   Generator changelog dari Conventional Commits (regex parser + template
   kustom). Konsep yang diambil: struktur baris changelog yang rapat —
   versi + tipe perubahan + deskripsi faktual satu baris; field
   "Known issue / Regression / Cause" sebagai pembingkai punchline
   tanpa menjelaskan lelucon.
2. **googleapis/release-please** — https://github.com/googleapis/release-please
   Otomasi release PR + CHANGELOG dari Conventional Commits
   (`fix:`/`feat:`/`feat!:`). Konsep yang diambil: kosakata changelog
   (`fix:`, `BREAKING CHANGE`, pengelompokan Features/Bug Fixes) dan
   nada datar-faktual sebuah release note sungguhan (k5).
3. **EugeneKay/git-jokes** — https://github.com/EugeneKay/git-jokes/
   Koleksi "questionably humorous git sayings" (mis. "Fork it until you
   make it"). Konsep yang diambil: punch satu baris yang mendarat lewat
   pembalikan peran/ekspektasi, bukan lewat penjelasan — pola yang sama
   dengan twist kedua Q1 ("I passed the phone.").
4. **hellupline/commitment** — https://raw.githubusercontent.com/hellupline/commitment/master/commit_messages.txt
   Daftar besar commit message lucu nyata (mis. pola "fix: … user was
   correct"). Konsep yang diambil: deadpan satu baris + self-inflicted
   reversal ("pelakunya saya sendiri") sebagai mesin twist — pola yang
   juga dipakai Monday Commit v3.

## 5. Perubahan yang dibuat + alasan sim-brief

- Hanya konstanta `ENTRY` di `main.py` yang diubah (docstring disesuaikan
  angkanya: 107 → 118 karakter). Logika lain TIDAK diubah.
- F2 → Q1:
  - F2: `v0.9.2 — Watered the plant on schedule for the first time in 214 days. It died anyway. It drowned.` (98 kar)
  - Q1: `v2.3 — Put the phone in another room at dinner. Mum texted from across the table: 'Pass the salt.' I passed the phone.` (118 kar)
- Alasan per kriteria brief (detail penuh + 12 kandidat di CANDIDATES2.md):
  - k1: seri — keduanya changelog satu baris tentang kebiasaan harian.
  - k2: seri — keduanya double twist sekali baca, self-contained
    (F2: died anyway + drowned; Q1: SMS lintas meja + menyerahkan HP).
  - k3: **Q1 MENANG** — F2 hanya satu angka; Q1 punya orang + kutipan
    verbatim + adegan + dua lokasi. Ini kelemahan F2 yang ditargetkan.
  - k4: F2 unggul tipis (98 vs 118 kar; keduanya punch terakhir, tanpa
    penjelasan) — tapi k3 sudah memutuskan lebih dulu, dan selisihnya
    bukan "jauh lebih besar".
  - k5: seri — keduanya datar dan faktual.
  - **Head-to-head: Q1 mengalahkan F2, margin ~+2 (k3 menang, k4 kalah tipis).**
- Kejujuran penilaian: total skor mentah 1–5 seri 25–25; kemenangan Q1
  diputuskan pada pembacaan k3 yang lebih halus (breadth: angka saja vs
  angka+adegan+kutipan), sesuai kelemahan F2 yang sudah didokumentasikan
  di panel sim-judge sebelumnya. Q2 dan Q4 juga mengalahkan/menyamai F2
  dan dicatat sebagai fallback; Q7 dicatat sebagai seri, bukan kemenangan.
  Sim-judge (tester + sim vs F2/top rank) MASIH HARUS dijalankan oleh
  parent — fixer ini hanya menilai round-robin internal vs brief; verdict
  sim-judge adalah gerbang pra-submit berikutnya.

## 6. Verifikasi determinisme + gate

- `python3 main.py` dijalankan 3x → output byte-identik:
  sha256 `936c7ff03241dcf37321fdecec87d73b9e0c2ecaaeb8ec6cb105c497c1c80f93`
  (ketiga run sama).
- Isi `/output/entry.txt` (118 karakter, 120 byte, UTF-8, tanpa trailing
  newline, bukan whitespace): 
  `v2.3 — Put the phone in another room at dinner. Mum texted from across the table: 'Pass the salt.' I passed the phone.`
- Gate: 1–160 karakter → **Valid**.
- Catatan: saat commit kedua selesai, `/output/entry.txt` sempat berisi
  baris entry bounty LAIN ("At 9:03 the scrum master called my name…",
  sha 38c00ac4…) — `/output` global di VM ini dipakai bersama agen lain.
  Menjalankan ulang `main.py` 2x mengembalikan Q1 dengan sha256 yang
  sama persis (`936c7ff0…`), jadi determinisme main.py sendiri terverifikasi;
  penimpaan itu berasal dari luar repo ini.
- Kode tetap stdlib saja, deterministik, tanpa network/clock/random/env/
  input file; hanya konstanta `ENTRY` yang berubah.

## 7. Commit lokal

- BERHASIL. Commit `6ae5967` (branch main):
  "Fixer round 2: Q1 phone-at-dinner line (118 chars) beats F2 on k3 —
  human scene + quoted 'Pass the salt.' + double twist; 12 fresh
  candidates in CANDIDATES2.md"
- File: `main.py`, `CANDIDATES2.md` (baru), `FIX_REPORT.md` (ganti isi).
  3 files changed, 270 insertions(+), 44 deletions(-).
- Identity: budi-hertanto / budi-hertanto@makefun.local. Tidak ada
  execution-risk check yang menahan; tidak di-push (tugas fixer hanya
  file lokal + laporan — submit/push urusan parent/tester/sim-judge).
