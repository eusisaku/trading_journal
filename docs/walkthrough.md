# Trading Journal Desktop Application - Walkthrough

Aplikasi Trading Journal telah berhasil diimplementasikan sesuai spesifikasi yang diminta. Berikut adalah rangkuman dari fitur-fitur dan struktur proyek yang telah dibangun:

## 1. Struktur Proyek

Proyek ini telah dibuat di dalam folder `d:/erakuwin/trading_journal/` dengan struktur modular sebagai berikut:

*   [main.py](file:///d:/erakuwin/trading_journal/main.py): Entry point utama untuk menjalankan aplikasi.
*   [database.py](file:///d:/erakuwin/trading_journal/database.py): Menginisialisasi dan menghubungkan aplikasi dengan SQLite.
*   [models.py](file:///d:/erakuwin/trading_journal/models.py): Memuat logika CRUD untuk berinteraksi dengan tabel `trades`.
*   [gui/main_window.py](file:///d:/erakuwin/trading_journal/gui/main_window.py): Jendela utama dengan sistem *tab* (Notebook) untuk memisahkan tampilan tabel dan dasbor analitik. Menggunakan tema modern `darkly` dari `ttkbootstrap`.
*   [gui/table_view.py](file:///d:/erakuwin/trading_journal/gui/table_view.py): Tampilan tabel dengan fitur _filter_, _search_, _conditional formatting_, serta tombol untuk *Export* ke CSV/Excel.
*   [gui/add_edit_form.py](file:///d:/erakuwin/trading_journal/gui/add_edit_form.py): Form input untuk *trade* dengan dukungan *dropdown* sesuai permintaan, *auto-calculate* untuk *Risk Ratio* dan *Status*, serta fitur *screenshot*.
*   [gui/dashboard.py](file:///d:/erakuwin/trading_journal/gui/dashboard.py): Halaman yang menampilkan statistik perdagangan dan grafik visual interaktif (Matplotlib).
*   [utils/validators.py](file:///d:/erakuwin/trading_journal/utils/validators.py): Memvalidasi *input* data sebelum dimasukkan ke _database_.
*   [utils/screenshot.py](file:///d:/erakuwin/trading_journal/utils/screenshot.py): Logika pengambilan layar otomatis dan penyimpanannya ke folder `screenshots/`.
*   [utils/exporters.py](file:///d:/erakuwin/trading_journal/utils/exporters.py): Fungsi ekspor/impor dari/ke *file* `.csv` dan `.xlsx`.
*   [requirements.txt](file:///d:/erakuwin/trading_journal/requirements.txt): Daftar dependensi yang diperlukan.

## 2. Pilihan Dropdown

Telah disertakan *dropdown* menggunakan `ttk.Combobox` di form pengisian data (`add_edit_form.py`):
*   **Pasangan (Pair)**: XAUUSD, EURUSD, GBPUSD, dll.
*   **Timeframe**: M1 hingga MN.
*   **Posisi**: BUY, SELL.
*   **Style**: Scalp, Day, Swing, Position.
*   **MACD**: Cross Up, Cross Down, dsb.
*   **MA/SMA**: Above MA, Below MA, dsb.

## 3. Fitur Unggulan

> [!TIP]
> *   **Conditional Formatting**: Data tabel akan berwarna otomatis (Hijau untuk PROFIT, Merah untuk LOSS, Kuning jika Risk Ratio < 1.5).
> *   **Analytics Interaktif**: Matplotlib telah diintegrasikan langsung ke dalam *frame* Tkinter untuk menampilkan grafik performa perdagangan (termasuk *Equity Curve*, *PnL per Style*, dan *Win Rate per Pair*).
> *   **Shortcut Keyboard**:
>     *   `Ctrl+N`: Tambah Entri Baru (dari tampilan tabel).
>     *   `Ctrl+S`: Simpan (saat berada di form edit/add).
>     *   `Ctrl+D`: Hapus Entri Terpilih.
>     *   `Ctrl+Shift+S`: Ambil *Screenshot* (saat berada di form edit/add).

## 4. Cara Menjalankan

Sebelum menjalankan aplikasi, pastikan Anda telah menginstal semua pustaka pendukung dengan menjalankan perintah berikut di terminal:

```bash
cd d:\erakuwin\trading_journal
pip install -r requirements.txt
```

Setelah itu, jalankan aplikasinya dengan perintah:

```bash
python main.py
```

Silakan coba aplikasinya, mulai isi data percobaan, dan lihat bagaimana fitur filter, dasbor analitik, serta kalkulasi otomatis bekerja!
