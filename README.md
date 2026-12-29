# AVA · Soft Chibi

Ubah fotomu jadi avatar untuk foto profil. Kamu bisa memilih satu dari lima gaya, mulai dari chibi bermata bintang sampai karakter Roblox berukuran mini.

## Cara pakai

**Baru pertama kali mencoba?** Mulai dengan Chibi Pop. Unduh ZIP di tabel, [pasang di Claude](#pasang-di-claude), lalu kirim foto bersama perintah `/ava-chibi`. Kalau kamu ingin mencoba tanpa memasang skill, [gunakan panduan untuk chat biasa](#pakai-tanpa-memasang-skill).

### Pilih gaya

| Gaya | Cocok kalau kamu suka… | Perintah | Unduh |
| --- | --- | --- | --- |
| 1. [Chibi Pop](skills/ava-chibi/SKILL.md) | Mata berbintang dan bingkai tipis | `/ava-chibi` | [ava-chibi.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-chibi.zip) |
| 2. [Pastel Ribbon](skills/ava-pastel/SKILL.md) | Warna pastel, pita, dan renda | `/ava-pastel` | [ava-pastel.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-pastel.zip) |
| 3. [Storybook](skills/ava-story/SKILL.md) | Suasana seperti ilustrasi buku cerita | `/ava-story` | [ava-story.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-story.zip) |
| 4. [Crayon Garden](skills/ava-crayon/SKILL.md) | Tekstur pensil warna dan bunga cerah | `/ava-crayon` | [ava-crayon.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-crayon.zip) |
| 5. [Roblox Mini](skills/ava-roblox/SKILL.md) | Karakter seluruh badan, ikon aksesori, dan stiker ekspresi | `/ava-roblox` | [ava-roblox.zip](https://github.com/proudigy/soft-chibi/raw/refs/heads/main/dist/ava-roblox.zip) |

Empat gaya pertama memakai bingkai lingkaran. Untuk Roblox Mini, kamu bisa memilih latar putih, latar transparan, atau bingkai lingkaran.

### Pasang di Claude

1. Unduh ZIP untuk gaya pilihanmu. Biarkan file tetap dalam format ZIP.
2. Buka [Plugins di Claude](https://claude.ai/plugins), pilih **Add**, lalu **Upload plugin**.
3. Unggah ZIP tadi. Cek apakah skill sudah muncul di **Your plugins** dan aktif.
4. Kalau kamu ingin memakai beberapa gaya, unggah ZIP masing-masing satu per satu.

**Kalau yang muncul di menu samping adalah Customize**, buka **Customize → Skills → + → Create skill → Upload a skill**, lalu pilih ZIP yang sama.

[Lihat panduan resmi Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Buat avatar pertamamu

Buka percakapan baru dan lampirkan foto yang wajahnya terlihat jelas. Ketik `/` lalu pilih skill yang sudah kamu pasang. Kamu juga bisa langsung menyebut nama gayanya dalam pesan.

Misalnya, kalau kamu sudah memasang Chibi Pop, coba kirim pesan ini bersama fotomu.

> /ava-chibi Pertahankan kacamata dan senyumku. Pakai latar biru muda, tanpa tulisan.

Kalau mau mengubah satu bagian saja, lanjutkan di percakapan yang sama.

> Wajah dan rambutnya sudah pas. Tolong kecilkan hiasan di kiri supaya tidak menutupi pipi.

### Contoh untuk gaya lain

- `/ava-pastel` Pakai pita ungu muda dan tulis “Naya” di bawah dagu.
- `/ava-story` Buat aku sedang membaca di taman. Tambahkan buku kecil dan bunga di tepi bingkai.
- `/ava-crayon` Pakai bunga biru dan jingga. Biarkan mataku terpejam seperti di foto.
- `/ava-roblox` Ikuti warna bajuku. Tambahkan stiker wajah tertawa di kanan dan buat latarnya transparan.

### Pakai tanpa memasang skill

1. Buka [PROMPT.md](PROMPT.md) dan salin seluruh isinya.
2. Lampirkan foto di aplikasi AI yang bisa membaca gambar, lalu tempel teks tadi.
3. Tambahkan pilihanmu di akhir pesan. Misalnya, “Pakai gaya nomor 3, Storybook. Aku ingin suasana kafe saat hujan.”

### Kalau hasilnya belum sesuai

| Kendala | Yang bisa kamu coba |
| --- | --- |
| Perintah tidak muncul | Periksa apakah skill sudah aktif. Buka percakapan baru dan sebutkan nama gayanya. |
| Bingung memilih nomor atau perintah | Kalau kamu memasang satu ZIP, gunakan perintah di tabel. Kalau kamu memasang skill induk dari repo, gunakan `/soft-chibi 3` untuk Storybook. |
| Hanya mendapat kode SVG | Minta AI membuat file SVG yang bisa diunduh. Kalau aplikasi hanya mendukung teks, simpan isi blok kode sebagai `avatar.svg` lalu buka di peramban. |
| Ingin file PNG | Aktifkan fitur pembuatan file dan eksekusi kode jika tersedia, lalu minta AI mengekspor avatar ke PNG. |

Hasil gambar bisa berbeda antar aplikasi. Jika alat pembuat gambar tidak tersedia, skill akan meminta AI menggambar ulang dalam format SVG. Teksturnya bisa lebih sederhana.

## Untuk pengguna Claude Code dan agen lain

Salin folder gaya pilihanmu dari [skills](skills) ke folder skill proyek. Misalnya, untuk Chibi Pop, pastikan file utamanya berada di `.claude/skills/ava-chibi/SKILL.md` atau `.agents/skills/ava-chibi/SKILL.md`, sesuai aplikasi yang kamu gunakan. Sertakan juga folder aset dan skripnya.

Kalau kamu ingin memakai [skill induk](SKILL.md), simpan seluruh isi repo dalam folder `soft-chibi` agar kelima gaya bisa ditemukan. Lihat [contoh perintah](EXAMPLES.md).

## Periksa dan buat paket ZIP

Dari folder utama repo, jalankan perintah berikut.

```sh
python3 scripts/check.py
python3 scripts/package.py
```

Perintah pertama memeriksa struktur kelima skill dan ukuran lingkaran pada templat. Perintah kedua membuat lima ZIP di folder [dist](dist). Untuk mengekspor SVG ke PNG, gunakan CairoSVG, rsvg-convert, Inkscape, atau ImageMagick. Pemeriksaan bentuk lingkaran pada PNG membutuhkan Pillow.

## Panduan ukuran

Untuk gaya lingkaran, ukur lebar kepala dari sisi terluar rambut terhadap diameter bingkai. Chibi Pop memakai 68–74%, Pastel Ribbon 57–64%, Storybook 54–61%, dan Crayon Garden 60–67%. Untuk Roblox Mini, lebar kepala sekitar 42–48% dari lebar kanvas.
