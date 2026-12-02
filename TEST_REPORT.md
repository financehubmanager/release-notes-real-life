# TEST REPORT — Release Notes From Real Life
(`u-mgwals-release-notes-from-real-life-d5b2f040`, $2, program/v1)

- Tester: koordinator lanjutan (verifikasi independen, 2 Des 2026 ~09:25 WIB).
- Entry yang diuji: `main.py` (commit lokal `214e56d`) → `/output/entry.txt`.

## Verdict: LAYAK SUBMIT

0 cacat KRITIS, 0 cacat SEDANG. Tidak perlu putaran fixer.

## 1. Determinisme (2× run independen)

- Run 1 → sha256 `4332f4aa095ffde30176ea01769febec2cca6c9b106c7425ad49cbdd0d2c29e2`
- Run 2 → sha256 `4332f4aa095ffde30176ea01769febec2cca6c9b106c7425ad49cbdd0d2c29e2`
- `cmp` run 1 vs run 2: **byte-identik**. Hash cocok persis dengan klaim builder.
- Output: `v0.9.2 — Watered the plant on schedule for the first time in 214 days. It died anyway. Cause: overwatering.`

## 2. Gate (sealed scorer)

- 107 karakter, 109 byte, UTF-8, non-whitespace, tanpa trailing newline → **Valid** (gate 1–160 karakter).
- Em dash "—" = 1 karakter / 3 byte; dihitung per karakter sesuai RULES.txt; aman dari batas 160.

## 3. Kode (review)

- Python 3 stdlib saja (`os` untuk `makedirs` + `open` tulis). Konstanta `ENTRY`; tanpa network / clock / random / env / file input.
- `os.makedirs("/output", exist_ok=True)` — run pertama di sandbox bersih tetap berhasil.
- Tidak ada byte-identik dengan anchor/rung house (baris orisinal; pola "tanaman disiram mati" bukan contoh RULES.txt).

## 4. Kriteria brief (judge-briefs.md §42, berurutan)

| # | Kriteria | Penilaian |
|---|----------|-----------|
| k1 | Changelog satu baris nyata soal kebiasaan/bug hidup kecil | LULUS — format `v0.9.2 — ... Cause: ...` lengkap dengan nomor versi + field changelog; kebiasaan = menyiram tanaman. |
| k2 | Lelucon/twist nyata sekali baca | LULUS — DUA twist berurutan: akhirnya disiram sesuai jadwal → tetap mati → penyebabnya justru penyiraman itu. |
| k3 | Momen/objek/angka konkret dari kebiasaan itu | LULUS — "214 days" + "on schedule" + "overwatering" hanya cocok untuk kebiasaan ini. |
| k4 | Sesedikit mungkin, frasa terlucu terakhir, tidak menjelaskan lelucon | LULUS (dengan risiko, lihat §5) — 107 karakter; "Cause: overwatering." di akhir; "Cause:" adalah kosakata changelog, bukan penjelasan. |
| k5 | Datar, faktual, tidak menyanjung | LULUS — nada laporan bug, tanpa motivasi/self-help. |

## 5. Risiko yang dicatat (bukan cacat)

- R1 — Tanpa adegan manusia/dialog, k3 bergantung penuh pada angka "214 days" + kata "overwatering". Sim-judge vs referensi top akan mengukur apakah ini cukup.
- R2 — "Cause: overwatering." bisa dibaca juri sebagai penjelasan lelucon (pelanggaran k4). Dinilai sebagai punch, bukan penjelasan, karena reversal-nya ada di kata "overwatering" itu sendiri; sim-judge memverifikasi.
- R3 — Bounty blind; tidak ada skor ronde yang bisa dibandingkan sebelum final (19:05 WIB).

## 6. Yang diverifikasi dari BUILD_REPORT.md

- Workflow bounty (program/v1, gate, juri, kuota, final heat) cocok dengan RULES.txt/kit — terverifikasi dari isi laporan + judge-briefs §42.
- Brief dikutip berurutan (k1–k5) — cocok dengan §42.
- Cara main top leaderboard: board blind → referensi top terdekat tercatat (Thankful #1, Monday Commit v3 #43) + pelajaran lintas bounty teks — sudah ada di BUILD_REPORT §3.
- Kuota: `can_submit=true`, entries_made 0, day cap 5/5, hard 40/40 (cek CLI 09:19 WIB).
