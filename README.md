# AVA · Soft Chibi

Lima skill mandiri untuk foto profil. Gaya 1–4 memakai lingkaran. Roblox Mini menampilkan figur utuh dengan latar putih, transparan atau lingkaran. Ukuran kepala dihitung dari rambut terluar terhadap diameter lingkaran, bukan lebar wajah saja.

| No. | Skill | Gaya | Lebar kepala |
| --- | --- | --- | --- |
| 1 | [`/ava-chibi`](skills/ava-chibi/SKILL.md) | Chibi Pop · Potret chibi dengan mata berbintang dan bingkai ringan | 68–74% |
| 2 | [`/ava-pastel`](skills/ava-pastel/SKILL.md) | Pastel Ribbon · AVA pastel dengan pita, renda dan satu benda pendamping | 57–64% |
| 3 | [`/ava-story`](skills/ava-story/SKILL.md) | Storybook · AVA bertema aktivitas dengan benda dan latar mini | 54–61% |
| 4 | [`/ava-crayon`](skills/ava-crayon/SKILL.md) | Crayon Garden · AVA dengan tekstur pensil warna dan bunga cerah | 60–67% |
| 5 | [`/ava-roblox`](skills/ava-roblox/SKILL.md) | Roblox Mini · Figur kotak, ikon aksesori dan stiker ekspresi | 42–48% kanvas |

## Claude

[ava-roblox.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-roblox.zip)

[ava-chibi.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-chibi.zip) · [ava-pastel.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-pastel.zip) · [ava-story.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-story.zip) · [ava-crayon.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-crayon.zip)

Pilih satu ZIP mandiri atau pasang lima ZIP secara terpisah lewat menu Skills. Untuk membuat ZIP dari salinan repo, jalankan `python3 scripts/package.py`. Folder dist berisi lima arsip. Setiap ZIP memuat satu folder bernama sesuai skill, lengkap dengan SKILL.md, templat dan skrip. Aktifkan pembuatan file untuk ekspor PNG. Lampirkan foto dan sebut nama gaya atau gunakan perintah yang tersedia. Contoh perintah ada di [EXAMPLES.md](EXAMPLES.md).

## Agen lain

Salin folder pilihan dari skills ke .claude/skills atau .agents/skills sesuai agen. Jika memakai skill induk soft-chibi, pertahankan seluruh folder skills dan pilih dengan nomor. Untuk chat biasa salin [PROMPT.md](PROMPT.md). Hasil bergantung pada model gambar. Jalur SVG membuat ilustrasi vektor dan bisa berbeda tekstur.

## Pemeriksaan

Jalankan `python3 scripts/check.py`. Ekspor SVG memerlukan CairoSVG, rsvg-convert, Inkscape atau ImageMagick. Uji siluet PNG memerlukan Pillow. Templat menyediakan latar dan aksen, agen menggambar wajah dari foto. Foto pribadi tidak diperlukan untuk uji templat.

