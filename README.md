# Soft Chibi

Skill untuk mengubah foto menjadi avatar pastel dengan garis halus dan latar luar transparan.

[Skill utama](SKILL.md) · [Prompt siap salin](PROMPT.md) · [Contoh](EXAMPLES.md) · [Unduh ZIP](https://github.com/proudigy/soft-chibi/archive/refs/heads/main.zip)

## Gaya rajutan lembut

Acuan opsional di folder assets adalah hoodie.png untuk pose dan genggaman serta knit.png untuk rambut, rajutan dan perhiasan. Bila tersedia, skill membacanya sebelum menggambar. Jika tidak, panduan gaya dan acuan wajah lama tetap tersedia. Untuk chat manual, lampirkan foto lebih dahulu, kemudian acuan yang paling relevan.

### Lingkaran presisi

[Templat SVG](assets/frame.svg) menyediakan tiga lapisan di dalam lingkaran berjari-jari 470. Isi lapisan sebelum ekspor. Untuk PNG tunggal dengan bagian luar transparan, gunakan ImageMagick 7 untuk merapikan tepi. Perintah kedua memeriksa siluet dengan Pillow, termasuk transparansi di luar lingkaran dan margin 42 piksel.

```sh
sh scripts/circle.sh input.png avatar.png
python3 scripts/check_circle.py avatar.png
```

Skrip menambahkan dasar krem di dalam lingkaran. Atur warna melalui variabel RIM_COLOR. Simpan sumber asli. Untuk SVG dari templat, langsung jalankan ekspor SVG dan pemeriksaan PNG tanpa menambahkan dasar lagi.

## Bingkai otomatis

Kirim foto dengan `/soft-chibi`. Agen memilih motif dari latar, aktivitas, benda atau pakaian dan menyesuaikan warnanya dengan foto. Latar polos tetap mendapat dekorasi. Tambahkan “tanpa ornamen” untuk hasil polos atau “ubah bingkainya saja” untuk revisi lokal. Lihat [contoh tema](EXAMPLES.md).

## Claude langsung dari chat

Unggah ZIP berisi folder soft-chibi lewat menu Skills di Claude. Jika pernah memasang versi lama, perbarui atau ganti salinannya dan pastikan hanya versi terbaru yang aktif. Aktifkan eksekusi kode dan pembuatan file jika tersedia. Buka chat baru, lampirkan foto lalu kirim `/soft-chibi`.

Skill memprioritaskan editor atau generator gambar yang tersedia. Tanpa generator, agen menggambar ulang sebagai SVG. Skrip ekspor mengubah gambar vektor itu ke PNG 1024 × 1024 dengan CairoSVG, rsvg-convert, Inkscape atau ImageMagick jika tersedia. Skrip tidak mengubah foto sendiri. Tekstur vektor dapat berbeda dari contoh. Agen teks saja dapat mengirim kode SVG bila bisa melihat foto.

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

Lampirkan foto sebagai gambar pertama, lalu acuan hoodie atau knit sebagai gambar kedua jika tersedia, atau [acuan wajah](assets/style-v3.png). Tempel isi [PROMPT.md](PROMPT.md) ke chat. Cara ini tidak memerlukan pemasangan skill. Gunakan layanan yang bisa membaca dua gambar dan membuat ilustrasi. Jika agen mengirim kode SVG, simpan isi blok sebagai avatar.svg dan buka di browser.

Untuk menjaga gaya saat mengganti foto, selalu mulai dari acuan yang sama. Model yang berbeda bisa menghasilkan detail berbeda. Jalur di atas mengikuti format pemasangan agen dan belum diuji langsung di semua aplikasi.

## Uji dengan foto baru

| Foto | Yang perlu dicek |
| --- | --- |
| Rambut keriting tanpa kacamata, latar polos | Ikal dipertahankan, tanpa kacamata atau bunga tambahan |
| Hijab ungu dan mata terpejam | Bentuk hijab utuh, mata tetap terpejam |
| Foto profil dengan bingkai bintang | Bintang disederhanakan, ikon aplikasi hilang |

Untuk ketiganya, cek ketipisan garis, proporsi wajah, rona pipi dan tepi transparan pada latar terang serta gelap.

## Instalasi dengan Git

Dari direktori proyek, jalankan satu perintah sesuai agen. Perintah ini membutuhkan Git dan folder tujuan yang belum terisi.

Untuk Codex, Gemini CLI, Antigravity atau Muse Code

```sh
git clone https://github.com/proudigy/soft-chibi.git .agents/skills/soft-chibi
```

Untuk Claude Code

```sh
git clone https://github.com/proudigy/soft-chibi.git .claude/skills/soft-chibi
```

## Verifikasi dan pemecahan masalah

Dari folder soft-chibi, jalankan `python3 scripts/check.py` dengan Python 3. Pemeriksaan lokal memvalidasi metadata dasar, tautan internal, prompt dan berkas PNG acuan. Tidak ada foto yang dikirim saat pemeriksaan. Untuk menilai hasil visual, gunakan [contoh pengujian](EXAMPLES.md).

- **Skill tidak muncul** — periksa apakah ada folder ganda setelah ekstraksi dan buka ulang sesi.
- **Hanya mendapat teks** — pastikan versi baru aktif dan periksa akses pembuatan file atau Artifact.
- **Aksesori contoh ikut muncul** — tekankan bahwa foto pertama menentukan isi dan gambar kedua hanya mengatur gaya.
- **Tepi putih** — minta ekspor PNG dengan kanal alfa dan cek di atas latar gelap.

## Privasi dan kontribusi

Foto yang dilampirkan ke agen diproses sesuai pengaturan layanan tersebut. Hindari menaruh foto pribadi di repo, issue atau pull request. Saat melaporkan masalah, sertakan nama agen, model, instruksi dan gejalanya. Jika mengubah gaya, jelaskan alasannya dan periksa kembali contoh uji sebelum mengajukan perubahan.

## Pose, ekspresi, dan pemeriksaan visual

Ekspresi mengikuti foto asli, termasuk arah pandang dan posisi bibir. Skill mengarahkan agen untuk mempertahankan sambungan lengan dan genggaman serta mengoreksi bagian yang bermasalah sebelum mengirim gambar. Pemeriksaan visual membutuhkan agen yang bisa melihat kembali hasil render. Skrip pemeriksaan paket hanya menguji berkas dan keberadaan instruksi. Lihat [contoh uji pose](EXAMPLES.md).
