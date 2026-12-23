# Sales & Inventory Management

File: `sales_inventory.xlsx` (data dummy Januari-Juni 2026)

| Sheet | Isi |
|---|---|
| Ringkasan | Total penjualan, profit, margin, nilai stok, jumlah produk per status |
| Pivot | Pivot Table per Kategori dan per Bulan |
| Produk | SKU, harga modal, harga jual, stok, jumlah terjual, profit, status |
| Transaksi | 247 transaksi; nama dan harga diambil otomatis dari SKU |

## Formula utama
- Jumlah terjual: `SUMIFS`
- Ambil data produk: `INDEX` + `MATCH`
- Profit: `(Harga Jual - Harga Modal) * Jumlah Terjual`
- Status: `IF` (Habis, Stok Menipis jika stok <= stok minimum, Aman)
- Ringkasan: `COUNTIF`, `SUMPRODUCT`

Setelah mengubah data, klik kanan pada Pivot Table lalu pilih **Refresh**.
Jika menambah baris transaksi, perluas juga range formula dan sumber data Pivot.
