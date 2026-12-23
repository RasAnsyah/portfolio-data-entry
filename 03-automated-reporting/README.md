# Automated Reporting

Membaca `penjualan.csv` (hasil Proyek 2) dan membuat laporan di folder `output/`:
`laporan_penjualan.xlsx`, `laporan.md`, dan `grafik_bulanan.png`.

```bash
pip install -r requirements.txt
python laporan_penjualan.py
python laporan_penjualan.py data_lain.csv --output hasil
```

Kolom wajib: `Tanggal` (yyyy-mm-dd), `Nama Produk`, `Kota`, `Qty`, `Total`.
