# Daftar Modus dan Format Label (Minggu 1, draf)

## Kategori
| category | Ciri utama |
|---|---|
| apk_berbahaya | Diminta membuka/instal file APK (undangan, resi, tilang) |
| phishing_akun | Diarahkan ke link palsu atau diminta OTP/PIN/password |
| hadiah_palsu | Menang hadiah, diminta bayar atau isi data |
| lowongan_palsu | Tugas/kerja mudah, lalu diminta deposit |
| penyamaran | Mengaku keluarga/petugas/CS untuk minta uang |
| investasi_bodong | Janji untung pasti atau tidak wajar |
| toko_palsu | Harga terlalu murah, bayar di luar platform |
| lainnya | Penipuan di luar kategori di atas |
| normal | Bukan penipuan |

Jika cocok lebih dari satu, pilih berdasarkan **tindakan yang diminta** dari korban.
Contoh: mengaku CS lalu minta OTP = phishing_akun.

## Risk
- tinggi: diminta transfer, OTP/PIN, atau instal file
- sedang: ada tanda mencurigakan, belum ada permintaan berbahaya
- rendah: tidak ditemukan tanda (BUKAN berarti pasti aman)

## Field (satu JSON per baris)
id, text, is_scam (true/false), risk, category, red_flags (list), source (sintetis/asli)

## Privasi
Ganti sebelum disimpan: [NOMOR_HP], [REKENING], [NAMA], [LINK], [OTP]
