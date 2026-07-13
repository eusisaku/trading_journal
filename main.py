import os
from database import init_db
from gui.main_window import MainWindow

def main():
    # Pastikan database telah terinisialisasi
    init_db()
    
    # Buat direktori screenshots jika belum ada
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
        
    app = MainWindow()
    app.mainloop()

if __name__ == "__main__":
    main()
