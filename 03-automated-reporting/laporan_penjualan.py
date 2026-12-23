"""Membaca CSV penjualan dan membuat laporan sederhana (Excel, Markdown, grafik).

Pakai:  python laporan_penjualan.py [file.csv] [--output folder]
"""
import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

KOLOM_WAJIB = {"Tanggal", "Nama Produk", "Kota", "Qty", "Total"}


def baca_data(path: Path) -> pd.DataFrame:
    if not path.exists():
        sys.exit(f"File tidak ditemukan: {path}")
    df = pd.read_csv(path)
    kurang = KOLOM_WAJIB - set(df.columns)
    if kurang:
        sys.exit(f"Kolom wajib tidak ada: {', '.join(sorted(kurang))}")
    df["Tanggal"] = pd.to_datetime(df["Tanggal"], format="%Y-%m-%d", errors="coerce")
    for kolom in ("Qty", "Total"):
        df[kolom] = pd.to_numeric(df[kolom], errors="coerce")
    awal = len(df)
    df = df.dropna(subset=["Tanggal", "Qty", "Total"])
    if len(df) < awal:
        print(f"Peringatan: {awal - len(df)} baris tidak valid dilewati")
    if df.empty:
        sys.exit("Tidak ada data valid untuk dilaporkan")
    return df


def rekap(df: pd.DataFrame, kunci) -> pd.DataFrame:
    return (df.groupby(kunci)
              .agg(Transaksi=("Total", "size"), Unit=("Qty", "sum"), Penjualan=("Total", "sum"))
              .reset_index())


def rupiah(nilai) -> str:
    return "Rp " + f"{nilai:,.0f}".replace(",", ".")


def main() -> None:
    folder = Path(__file__).parent
    parser = argparse.ArgumentParser(description="Laporan penjualan otomatis")
    parser.add_argument("csv", nargs="?", type=Path, default=folder / "penjualan.csv")
    parser.add_argument("--output", type=Path, default=folder / "output")
    args = parser.parse_args()

    df = baca_data(args.csv)
    args.output.mkdir(parents=True, exist_ok=True)

    bulanan = rekap(df, df["Tanggal"].dt.strftime("%Y-%m").rename("Bulan"))
    produk = rekap(df, "Nama Produk").sort_values("Penjualan", ascending=False)
    kota = rekap(df, "Kota").sort_values("Penjualan", ascending=False)
    ringkasan = pd.DataFrame({
        "Metrik": ["Total Penjualan", "Jumlah Transaksi", "Unit Terjual", "Rata-rata per Transaksi"],
        "Nilai": [df["Total"].sum(), len(df), df["Qty"].sum(), round(df["Total"].mean())],
    })

    with pd.ExcelWriter(args.output / "laporan_penjualan.xlsx", engine="openpyxl") as writer:
        for nama, tabel in [("Ringkasan", ringkasan), ("Per Bulan", bulanan),
                            ("Per Produk", produk), ("Per Kota", kota)]:
            tabel.to_excel(writer, sheet_name=nama, index=False)
            sheet = writer.sheets[nama]
            for kolom in sheet.columns:
                sheet.column_dimensions[kolom[0].column_letter].width = 26
                for sel in kolom[1:]:
                    if isinstance(sel.value, (int, float)):
                        sel.number_format = "#,##0"

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(bulanan["Bulan"], bulanan["Penjualan"] / 1_000_000, color="#1F4E78")
    ax.set_title("Penjualan per Bulan")
    ax.set_ylabel("Juta Rupiah")
    fig.tight_layout()
    fig.savefig(args.output / "grafik_bulanan.png", dpi=150)
    plt.close(fig)

    baris = [
        "# Laporan Penjualan", "",
        f"Periode: {df['Tanggal'].min():%d-%m-%Y} s.d. {df['Tanggal'].max():%d-%m-%Y}", "",
        f"- Total penjualan: **{rupiah(df['Total'].sum())}**",
        f"- Jumlah transaksi: **{len(df)}**",
        f"- Unit terjual: **{df['Qty'].sum():.0f}**", "",
        "## 5 Produk Teratas", "", "| Produk | Unit | Penjualan |", "|---|---:|---:|",
    ]
    baris += [f"| {r['Nama Produk']} | {r['Unit']:.0f} | {rupiah(r['Penjualan'])} |"
              for _, r in produk.head(5).iterrows()]
    baris += ["", "![Grafik penjualan bulanan](grafik_bulanan.png)", ""]
    (args.output / "laporan.md").write_text("\n".join(baris), encoding="utf-8")

    print(f"Total penjualan: {rupiah(df['Total'].sum())} dari {len(df)} transaksi")
    print(f"Laporan tersimpan di: {args.output}")


if __name__ == "__main__":
    main()
