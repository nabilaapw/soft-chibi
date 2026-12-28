# Soft Chibi

Skill untuk mengubah foto menjadi avatar pastel dengan garis halus dan latar luar transparan.

<img src="assets/style-v3.png" width="300" alt="Acuan versi ketiga dengan pipi merah muda dan sapuan rambut halus">

## Pasang di proyek

Salin seluruh folder soft-chibi ke lokasi berikut. Jika mengunduh ZIP GitHub, ubah nama soft-chibi-main menjadi soft-chibi terlebih dahulu. Pastikan SKILL.md langsung berada di dalam folder soft-chibi, bersama subfolder assets.

| Agen | Lokasi folder di proyek |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/soft-chibi/` |
| [OpenAI Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/soft-chibi/` |
| [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) | `.agents/skills/soft-chibi/` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/soft-chibi/` |
| [Meta Muse Code](https://dev.meta.ai/docs/muse-code/extending) | `.agents/skills/soft-chibi/` |

Buka sesi baru, lampirkan foto, lalu minta “Gunakan soft-chibi untuk membuat avatar dari foto ini.” Di Claude Code gunakan `/soft-chibi`. Di Codex gunakan `$soft-chibi`.

## ChatGPT, Claude, Gemini dan agen lain lewat chat

Lampirkan foto sebagai gambar pertama, lalu [acuan versi ketiga](assets/style-v3.png) sebagai gambar kedua. Tempel isi [PROMPT.md](PROMPT.md) ke chat. Cara ini tidak memerlukan pemasangan skill. Gunakan layanan yang bisa membaca dua gambar dan membuat ilustrasi. Jika agen hanya menghasilkan teks, gunakan prompt hasilnya bersama kedua gambar di editor gambar.

Untuk menjaga gaya saat mengganti foto, selalu mulai dari acuan yang sama. Model yang berbeda bisa menghasilkan detail berbeda. Jalur di atas mengikuti format pemasangan agen dan belum diuji langsung di semua aplikasi.

## Uji dengan foto baru

| Foto | Yang perlu dicek |
| --- | --- |
| Rambut keriting tanpa kacamata, latar polos | Ikal dipertahankan, tanpa kacamata atau bunga tambahan |
| Hijab ungu dan mata terpejam | Bentuk hijab utuh, mata tetap terpejam |
| Foto profil dengan bingkai bintang | Bintang disederhanakan, ikon aplikasi hilang |

Untuk ketiganya, cek ketipisan garis, proporsi wajah, rona pipi dan tepi transparan pada latar terang serta gelap.
