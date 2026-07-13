import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from PIL import Image, ImageTk
import os

from models import insert_trade, update_trade
from utils.validators import validate_trade_data, calculate_risk_ratio, calculate_status
from utils.screenshot import take_screenshot

class AddEditForm(tk.Toplevel):
    def __init__(self, parent, title="New Entry", trade_data=None):
        super().__init__(parent)
        self.title(title)
        self.geometry("600x700")
        self.trade_data = trade_data
        self.screenshot_path_val = trade_data["screenshot_path"] if trade_data and trade_data.get("screenshot_path") else ""
        
        self.setup_ui()
        self.populate_data()
        
        # Shortcuts
        self.bind("<Control-s>", self.save_trade)
        self.bind("<Control-S>", self.save_trade)
        self.bind("<Control-Shift-S>", self.take_screenshot_cmd)
        
        self.transient(parent)
        self.grab_set()
        
    def setup_ui(self):
        main_frame = ttk.Frame(self, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Define fields
        fields_left = [
            ("Tanggal (YYYY-MM-DD)", "tanggal"),
            ("Pasangan", "pasangan"),
            ("Timeframe", "timeframe"),
            ("Posisi", "posisi"),
            ("Style", "style"),
            ("Entry Price", "entry_price"),
            ("Stop Loss", "stop_loss"),
            ("Take Profit", "take_profit"),
            ("Lot Size", "lot_size"),
            ("PnL", "pnl")
        ]
        
        fields_right = [
            ("RSI", "rsi"),
            ("ADX", "adx"),
            ("MACD", "macd"),
            ("MA/SMA", "ma_sma"),
            ("Support/Resistance", "support_resistance"),
        ]
        
        self.entries = {}
        
        # Left Column
        left_frame = ttk.Frame(main_frame)
        left_frame.grid(row=0, column=0, sticky=tk.N, padx=10)
        
        for i, (label_text, key) in enumerate(fields_left):
            ttk.Label(left_frame, text=label_text).grid(row=i, column=0, sticky=tk.W, pady=5)
            
            if key == "pasangan":
                ent = ttk.Combobox(left_frame, values=["XAUUSD", "EURUSD", "GBPUSD", "USDJPY", "BTCUSDT", "ETHUSDT"])
            elif key == "timeframe":
                ent = ttk.Combobox(left_frame, values=["M1", "M5", "M15", "M30", "H1", "H4", "D1", "W1", "MN"])
            elif key == "posisi":
                ent = ttk.Combobox(left_frame, values=["BUY", "SELL"])
            elif key == "style":
                ent = ttk.Combobox(left_frame, values=["Scalp", "Day", "Swing", "Position"])
            else:
                ent = ttk.Entry(left_frame)
                
            ent.grid(row=i, column=1, sticky=tk.EW, pady=5)
            self.entries[key] = ent
            
        # Right Column
        right_frame = ttk.Frame(main_frame)
        right_frame.grid(row=0, column=1, sticky=tk.N, padx=10)
        
        for i, (label_text, key) in enumerate(fields_right):
            ttk.Label(right_frame, text=label_text).grid(row=i, column=0, sticky=tk.W, pady=5)
            
            if key == "macd":
                ent = ttk.Combobox(right_frame, values=["", "Cross Up", "Cross Down", "Divergence", "Convergence"])
            elif key == "ma_sma":
                ent = ttk.Combobox(right_frame, values=["", "Above MA", "Below MA", "Golden Cross", "Death Cross"])
            else:
                ent = ttk.Entry(right_frame)
                
            ent.grid(row=i, column=1, sticky=tk.EW, pady=5)
            self.entries[key] = ent
            
        # Keterangan (Spans both columns)
        ttk.Label(main_frame, text="Keterangan").grid(row=1, column=0, sticky=tk.W, pady=5, padx=10)
        self.txt_keterangan = tk.Text(main_frame, height=4, width=50)
        self.txt_keterangan.grid(row=2, column=0, columnspan=2, sticky=tk.EW, pady=5, padx=10)
        
        # Screenshot Preview
        self.lbl_screenshot = ttk.Label(main_frame, text="No Screenshot")
        self.lbl_screenshot.grid(row=3, column=0, columnspan=2, pady=10)
        
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=10)
        
        ttk.Button(btn_frame, text="Ambil Screenshot (Ctrl+Shift+S)", command=self.take_screenshot_cmd).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Save (Ctrl+S)", command=self.save_trade).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=self.destroy).pack(side=tk.LEFT, padx=5)
        
    def populate_data(self):
        if self.trade_data:
            for key, ent in self.entries.items():
                val = self.trade_data.get(key)
                if val is not None:
                    if isinstance(ent, ttk.Combobox):
                        ent.set(val)
                    else:
                        ent.insert(0, val)
                        
            ket = self.trade_data.get("keterangan")
            if ket:
                self.txt_keterangan.insert(tk.END, ket)
                
            self.update_screenshot_preview()
        else:
            # Default values for new trade
            self.entries["tanggal"].insert(0, datetime.now().strftime("%Y-%m-%d"))
            self.entries["timeframe"].set("H1")
            
    def take_screenshot_cmd(self, event=None):
        self.iconify() # Hide window to take screenshot
        self.after(500, self._capture)
        
    def _capture(self):
        path = take_screenshot()
        self.deiconify() # Show window again
        if path:
            self.screenshot_path_val = path
            self.update_screenshot_preview()
            messagebox.showinfo("Screenshot", f"Screenshot tersimpan di:\n{path}")
        else:
            messagebox.showerror("Error", "Gagal mengambil screenshot.")
            
    def update_screenshot_preview(self):
        if self.screenshot_path_val and os.path.exists(self.screenshot_path_val):
            try:
                img = Image.open(self.screenshot_path_val)
                img.thumbnail((200, 200))
                self.photo = ImageTk.PhotoImage(img)
                self.lbl_screenshot.config(image=self.photo, text="")
            except Exception as e:
                self.lbl_screenshot.config(text=f"Error loading image: {e}", image="")
        
    def save_trade(self, event=None):
        data = {}
        for key, ent in self.entries.items():
            val = ent.get().strip()
            data[key] = val if val else None
            
        data["keterangan"] = self.txt_keterangan.get("1.0", tk.END).strip()
        data["screenshot_path"] = self.screenshot_path_val
        
        # Validation
        is_valid, msg = validate_trade_data(data)
        if not is_valid:
            messagebox.showerror("Validation Error", msg)
            return
            
        # Calculate derived fields
        entry = data.get("entry_price") or 0
        sl = data.get("stop_loss") or 0
        tp = data.get("take_profit") or 0
        data["risk_ratio"] = calculate_risk_ratio(entry, sl, tp)
        
        pnl = data.get("pnl") or 0
        data["status"] = calculate_status(pnl)
        
        if self.trade_data:
            update_trade(self.trade_data["id"], data)
            messagebox.showinfo("Success", "Trade updated successfully.")
        else:
            insert_trade(data)
            messagebox.showinfo("Success", "Trade saved successfully.")
            
        self.destroy()
