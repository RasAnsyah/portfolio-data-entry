# Data Cleaning

| File | Isi |
|---|---|
| `data_kotor.csv` | 325 baris data mentah |
| `data_cleaning.xlsx` | Proses pembersihan lengkap |
| `data_bersih.csv` | Hasil akhir, 291 baris |

## Masalah dan penanganan
| Masalah | Penanganan |
|---|---|
| 25 baris duplikat | Dideteksi dengan `COUNTIF` pada ID Transaksi |
| Format tanggal campuran (4 jenis) | `DATE`, `LEFT`, `MID`, `RIGHT`, tabel bulan |
| Nama tidak seragam | `PROPER` + `TRIM` |
| Kota tidak seragam (Jkt, SBY, Jogja) | Tabel pemetaan |
| Format angka salah (`Rp 85.000`, `85,000`) | `SUBSTITUTE` + `VALUE` |
| Harga kosong | Diambil dari daftar harga resmi |
| Kota kosong | Diisi "Tidak Diketahui" |
| 9 baris Qty kosong | Tidak ditebak, dipisah ke sheet `Perlu_Verifikasi` |

Sheet `Proses` berisi formula hidup. Sheet `Data_Bersih` dan `Perlu_Verifikasi` adalah salinan nilai dari hasil proses
(seperti Paste Values), sehingga tidak ikut berubah jika data mentah diedit.

Asumsi: tanggal `xx/xx/xxxx` dibaca sebagai hari/bulan/tahun.

## Contoh prompt AI
- "Buat formula Excel untuk mengubah teks `5 Maret 2026` menjadi tanggal."
- "Kelompokkan variasi penulisan kota ini ke nama standar: Jkt, jakarta, SBY, Jogja."
- "Periksa 20 baris contoh ini dan sebutkan jenis kesalahan datanya."

Hasil saran AI selalu dicek ulang: jumlah baris sebelum dan sesudah, serta sampel data.
Jangan unggah data asli milik klien ke layanan AI tanpa izin.
