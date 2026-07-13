# Trading Journal Desktop Application

Membuat aplikasi Trading Journal berbasis desktop menggunakan Python, SQLite, dan Tkinter, sesuai dengan spesifikasi dari file `VERSI 1 APLIKASI DESKTOP (PYTHON + SQLITE + TKINTER).txt`.

## User Review Required

> [!IMPORTANT]
> Aplikasi ini akan menggunakan **Tkinter** untuk antarmuka pengguna grafis (GUI) karena sudah menjadi bawaan dari Python dan tidak memerlukan instalasi library eksternal berukuran besar seperti PyQt. Untuk membuat tampilannya modern, kita akan menggunakan sub-modul `ttk` (Themed Tkinter).

## Open Questions

> [!WARNING]
> Terdapat beberapa detail mengenai "dropdown lists" yang perlu dikonfirmasi. Berikut adalah usulan opsi untuk dropdown list (Combobox):
> 
> *   **Pasangan (Pair)**: `["XAUUSD", "EURUSD", "GBPUSD", "USDJPY", "BTCUSDT", "ETHUSDT"]` (Bisa ditambah manual oleh pengguna)
> *   **Timeframe**: `["M1", "M5", "M15", "M30", "H1", "H4", "D1", "W1", "MN"]`
> *   **Posisi**: `["BUY", "SELL"]`
> *   **Style**: `["Scalp", "Day", "Swing", "Position"]`
> *   **Status**: (Dihitung secara otomatis berdasarkan PNL) `["PROFIT", "LOSS", "BREAK EVEN"]`
> *   **MACD**: `["", "Cross Up", "Cross Down", "Divergence", "Convergence"]`
> *   **MA/SMA**: `["", "Above MA", "Below MA", "Golden Cross", "Death Cross"]`
> 
> **Pertanyaan:** Apakah opsi dropdown di atas sudah sesuai dengan yang Anda butuhkan? Apakah ada tambahan opsi lain untuk dropdown tersebut?

## Proposed Changes

Struktur proyek akan dibuat di dalam direktori `d:/erakuwin/trading_journal/`.

### Struktur Folder & File Utama

#### [NEW] `d:/erakuwin/trading_journal/main.py`
File entry point utama untuk menjalankan aplikasi.

#### [NEW] `d:/erakuwin/trading_journal/database.py`
Fungsi-fungsi untuk inisialisasi database SQLite dan koneksi.

#### [NEW] `d:/erakuwin/trading_journal/models.py`
Fungsi-fungsi CRUD (Create, Read, Update, Delete) berinteraksi dengan database.

### Modul GUI

#### [NEW] `d:/erakuwin/trading_journal/gui/__init__.py`
#### [NEW] `d:/erakuwin/trading_journal/gui/main_window.py`
Jendela utama aplikasi, mengelola tab/halaman yang berbeda.
#### [NEW] `d:/erakuwin/trading_journal/gui/add_edit_form.py`
Formulir input trade baru (dengan dropdown lists, validasi, dan shortcut).
#### [NEW] `d:/erakuwin/trading_journal/gui/dashboard.py`
Halaman analitik menampilkan statistik dan grafik (menggunakan Matplotlib).
#### [NEW] `d:/erakuwin/trading_journal/gui/table_view.py`
Tabel daftar trade dengan fitur filter, search, conditional formatting, dan shortcut.

### Modul Utils

#### [NEW] `d:/erakuwin/trading_journal/utils/__init__.py`
#### [NEW] `d:/erakuwin/trading_journal/utils/screenshot.py`
Logika pengambilan screenshot otomatis (menggunakan Pillow dan ImageGrab) dan penyimpanan path.
#### [NEW] `d:/erakuwin/trading_journal/utils/validators.py`
Fungsi validasi input (angka positif, SL != Entry, dsb).
#### [NEW] `d:/erakuwin/trading_journal/utils/exporters.py`
Logika Export & Import ke CSV/Excel menggunakan pandas.

### Resources & Instalasi

#### [NEW] `d:/erakuwin/trading_journal/requirements.txt`
Daftar dependensi (`pandas`, `matplotlib`, `pillow`, `openpyxl`).

## Verification Plan

### Manual Verification
1. Menjalankan `python main.py`.
2. Memastikan GUI terbuka dan tabel trade (kosong) ditampilkan.
3. Mencoba fitur "New Entry" dengan menginput trade baru (memastikan dropdown terisi dengan benar).
4. Menyimpan trade dan melihat apakah muncul di tabel view dengan warna baris (conditional formatting) yang sesuai.
5. Membuka Dashboard dan memastikan grafik/statistik ter-update.
6. Mencoba fitur Screenshot dan mengecek folder `d:/erakuwin/trading_journal/screenshots/`.
7. Melakukan export dan import CSV/Excel.
