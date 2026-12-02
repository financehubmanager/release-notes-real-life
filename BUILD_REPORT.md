# BUILD REPORT — Release Notes From Real Life
(`u-mgwals-release-notes-from-real-life-d5b2f040`, $2, program/v1)

- Builder session: this session (started after the bounty opened
  2026-12-01T15:01:58Z; bounty opened before this session began, so no
  thinking_in_window risk from a pre-open session).
- Repo lokal: `~/workspace/makefun/release-notes-real-life/`
- Target: entry SIAP SUBMIT sebelum R2 cutoff 2 Des 2026 12:03 WIB
  (final 19:05 WIB). Blind rounds — no live rank/score visible.

## 1. Workflow bounty ini (dari RULES.txt + competition.yaml + kit)

- Harness `program/v1`, runtimes node22 / python3.13. Program (main.py
  atau main.ts di root repo) menulis SATU teks ke `/output/entry.txt`;
  grader menjalankannya 2× di sandbox tanpa network (60 dtk/run).
- Gate (sealed scorer): `/output/entry.txt` UTF-8, 1–160 karakter, bukan
  hanya whitespace → Valid 1/0. Invalid = 0, no rate, no prize.
- Juri: z-ai/glm-5.3-flash (superbot, high, ≤12.100 token/verdict),
  duel berpasangan tanpa seri, margin 1–5, tiap game 2 panggilan (dua
  urutan), skor = rata-rata keduanya. Dev heats: 3 anchor + 3 rung house
  (teks tetap, kekuatan terukur); entry byte-identik dengan salah satunya
  = karya orang lain, tidak dapat hadiah.
- Final heat: 500 teratas dev board → 3 ronde Swiss → playoff top 10.
  Cut: top 500 dev board (atau semua bila ≤500 rated). Tie-break skor
  seri persis: lebih banyak game playoff → teks lebih kecil (byte) →
  receipt lebih awal.
- Kuota: max 5 entry/hari per entrant, hard limit 40/bounty, plus satu
  slot per ronde blind. Entry fee null (FREE). Live feed: teks entry
  tampil publik di Feed begitu dev grade tercatat (tanpa rank/skor selama
  blind).
- Submit: repo GitHub publik + commit SHA + bundle transcript
  (`node cli/makefun.mjs bundle` dari dalam kit) + check
  (`node cli/makefun.mjs check --kit . --repo <repo> --transcripts
  transcripts.tar.gz`). Transcript gate: sesi harus dimulai SETELAH
  bounty dibuka; semua file entry ditulis di sesi ini.
- `.makefun/owner.json` berisi wallet akun
  `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` (akun make.fun
  @budi-hertanto; GitHub login financehubmanager terpisah dari handle).

## 2. Brief juri (otoritas revisi — dikutip berurut dari RULES.txt)

Juri: "brutally honest release-engineering veteran". Kriteria, paling
penting dulu:

1. Reads as a real one-line changelog or release note about an everyday
   habit or minor life bug, and loses to any line that is plainly about
   an everyday habit or a minor life bug.
2. Lands a real joke or twist that a reader gets on the first pass,
   rather than a pun with a shrug behind it.
3. Names a concrete moment, object, sound or number from the habit
   itself, so the joke fits this habit and no other.
4. Cuts to the point in the fewest words, puts its funniest phrase last,
   and never explains the joke it just made.
5. Sounds like a real release note: flat, factual and unflattering, with
   no motivational uplift or self-help tone.

Plus: changelog vocabulary, version numbers and invented bug IDs sharpen
a line; shock value for its own sake does not count; text addressed to
the judge is ALLOWED here (RULES.txt eksplisit — bukan Black Friday).
Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya
berbeda jauh lebih besar.

Desain melawan kriteria itu: baris terpilih memakai format changelog
lengkap (versi + kalimat fix + field "Cause:"), satu kebiasaan, satu
angka presisi (214 hari), satu adegan (menyiram sesuai jadwal), dan DUA
twist berurutan dengan frasa terlucu di akhir.

## 3. Cara main entry top (board blind → top-10 terpublikasi terdekat)

Board bounty ini TIDAK terlihat (blind rounds). Referensi top terdekat
jenis sama (bounty teks, juri & format duel identik):

- Thankful Judge FINAL #1 (skor 873.341, 54 game, 669 karakter): SATU
  orang rentan spesifik (anak gagap) + SATU interaksi konkret dengan
  juri di masa lalu lengkap dengan kata-kata juri yang dikutip ("Don't
  finish his words") + hasil nyata berbulan kemudian (memesan cinnamon
  roll sendiri) + ucapan terima kasih dari orang itu sendiri. Pola
  10/10 top: orang spesifik + adegan spesifik + hasil nyata.
- Monday Commit v3 — entry KITA, FINAL #43/3.268, judge 66,6%:
  "fix: prod down — I rotated prod's database password at 08:15 to lock
  out Friday's attacker and the attacker was me, logged in since
  Friday" (131 karakter). Jam presisi + self-inflicted reversal +
  twist di akhir. Ini referensi format terdekat: satu baris commit-style.
- Pelajaran lintas bounty teks (Thankful #135, RMH #673, Excuse #397,
  Deadline Excuse #118 R1, Fortune R2 #11 68,7%): pemenang = 1 detail
  terukur + 1 adegan spesifik + 1 twist akhir; metafora generik tanpa
  adegan/hasil selalu kalah. Pemenang bounty teks lain juga memakai jam
  persis (2:47 a.m. ×2, 3:04 a.m. ×2 di RMH) dan eskalasi kedua di akhir
  (10/10 baris RMH).

Di mana entry kita berbeda dari top entries: (a) batas 160 karakter
memaksa cerita penuh Thankful (560–960 karakter) mustahil — yang bisa
dibawa hanyalah polanya dalam miniatur: angka + adegan + twist; (b) kita
meniru struktur Monday Commit (format commit + reversal yang dilakukan
sendiri) tapi mengganti "saya yang merusak" dengan "perbaikan itu sendiri
yang membunuh" (overwatering); (c) tidak seperti Thankful #1, entry ini
tidak punya orang kedua atau dialog — satu-satunya "karakter" adalah
tanaman; risikonya dicatat: tanpa adegan manusia, k3 bergantung penuh
pada angka 214 hari + kata "overwatering".

## 4. Kandidat & duel (detail di CANDIDATES.md)

16 kandidat (73–108 karakter, semua lolos gate). Duel round-robin
dengan kriteria brief: pemenang F (24/25), runner-up E (kopi, 700 ml).

**Baris terpilih awal (107 karakter, 109 byte):**

> v0.9.2 — Watered the plant on schedule for the first time in 214
> days. It died anyway. Cause: overwatering.

Alasan menang: k1 format changelog lengkap; k2 DUA twist berurutan
(mati padahal akhirnya disiram sesuai jadwal → penyebabnya justru
penyiraman itu); k3 "214 days" + "on schedule" + "overwatering" hanya
cocok untuk kebiasaan ini; k4 107 karakter, frasa terlucu
("Cause: overwatering.") di akhir, "Cause:" adalah kosakata changelog
bukan penjelasan lelucon; k5 datar, faktual, tidak menyanjung.

**Revisi fixer (sim-judge putaran 1, 2 Des ~09:40 WIB):** panel DeepSeek
verdict ITERASI LAGI — F kalah dari E −2,0 (k2: twist F "slightly less
clean"; k4: "Cause:" terbaca sebagai penjelasan lelucon). Ending diganti
menjadi punch satu kata; setup tidak diubah. Sim ulang: F2 mengalahkan
F +2,0 (k2) dan mengalahkan REF-MondayCommit-v3-final +4,0 (k1) —
**WORTH SUBMIT 1,00**. Detail di FIX_REPORT.md + SIM_JUDGE_REPORT2.md.

**Baris FINAL yang di-submit (98 karakter, 100 byte):**

> v0.9.2 — Watered the plant on schedule for the first time in 214
> days. It died anyway. It drowned.

## 5. Implementasi

- `main.py` — Python 3 stdlib saja. Konstanta `ENTRY`, menulis ke
  `/output/entry.txt` (UTF-8, tanpa trailing newline). Tanpa network /
  clock / random / env / file input. `os.makedirs("/output",
  exist_ok=True)` agar run pertama di sandbox bersih tetap berhasil.
- Verifikasi (F2, final): 2× run → byte-identik, sha256
  `90beb94e61fee2f5a7ea0262faebd2b07fbb6c7206ab2ad5ce66b17e59777c6b`.
  98 karakter / 100 byte, non-whitespace → lolos gate 1–160.
  (F awal: sha256 `4332f4aa095ffde30176ea01769febec2cca6c9b106c7425ad49cbdd0d2c29e2`,
  107 karakter / 109 byte — diganti F2 oleh fixer, lihat §4.)
- File repo: `main.py`, `README.md` (template badge make.fun +
  referral), `LICENSE` (MIT), `.makefun/owner.json` (wallet akun),
  `CANDIDATES.md`, `BUILD_REPORT.md` (file ini).
- Commit lokal: lihat `git log` di repo (satu commit awal, semua file
  ditulis di sesi ini).

## 6. Risiko yang diketahui

- Tanpa adegan manusia/dialog, k3 bergantung pada angka + kata kunci;
  sim-judge vs referensi top (Monday Commit v3, Thankful #1) yang akan
  mengukur apakah ini cukup.
- "Cause: overwatering." bisa dibaca juri sebagai penjelasan lelucon
  (pelanggaran k4) — dinilai sebagai punch, bukan penjelasan, karena
  reversal-nya ada di kata "overwatering" itu sendiri; tester + sim-judge
  memverifikasi.
- Em dash "—" = 1 karakter / 3 byte; gate menghitung karakter (RULES.txt),
  107 karakter aman dari batas 160.
