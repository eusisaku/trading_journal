import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
from models import get_all_trades, delete_trade, get_filtered_trades
from utils.exporters import export_to_csv, export_to_excel
from gui.add_edit_form import AddEditForm

class TableView(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        # Setup Layout
        self.setup_filters()
        self.setup_toolbar()
        self.setup_table()
        
        self.load_data()
        
    def setup_filters(self):
        filter_frame = ttk.LabelFrame(self, text="Filter & Search")
        filter_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Pasangan
        ttk.Label(filter_frame, text="Pasangan:").grid(row=0, column=0, padx=5, pady=5)
        self.cb_pasangan = ttk.Combobox(filter_frame, values=["", "XAUUSD", "EURUSD", "GBPUSD", "USDJPY", "BTCUSDT"])
        self.cb_pasangan.grid(row=0, column=1, padx=5, pady=5)
        
        # Style
        ttk.Label(filter_frame, text="Style:").grid(row=0, column=2, padx=5, pady=5)
        self.cb_style = ttk.Combobox(filter_frame, values=["", "Scalp", "Day", "Swing", "Position"])
        self.cb_style.grid(row=0, column=3, padx=5, pady=5)
        
        # Status
        ttk.Label(filter_frame, text="Status:").grid(row=0, column=4, padx=5, pady=5)
        self.cb_status = ttk.Combobox(filter_frame, values=["", "PROFIT", "LOSS", "BREAK EVEN"])
        self.cb_status.grid(row=0, column=5, padx=5, pady=5)
        
        # Search
        ttk.Label(filter_frame, text="Search:").grid(row=0, column=6, padx=5, pady=5)
        self.ent_search = ttk.Entry(filter_frame)
        self.ent_search.grid(row=0, column=7, padx=5, pady=5)
        
        # Buttons
        ttk.Button(filter_frame, text="Apply Filter", command=self.apply_filter).grid(row=0, column=8, padx=5, pady=5)
        ttk.Button(filter_frame, text="Reset", command=self.reset_filter).grid(row=0, column=9, padx=5, pady=5)

    def setup_toolbar(self):
        toolbar = ttk.Frame(self)
        toolbar.pack(fill=tk.X, padx=5, pady=2)
        
        ttk.Button(toolbar, text="New Entry (Ctrl+N)", command=self.on_new_entry).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Edit", command=self.on_edit_entry).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Delete (Ctrl+D)", command=self.on_delete_entry).pack(side=tk.LEFT, padx=2)
        
        ttk.Button(toolbar, text="Export CSV", command=self.on_export_csv).pack(side=tk.RIGHT, padx=2)
        ttk.Button(toolbar, text="Export Excel", command=self.on_export_excel).pack(side=tk.RIGHT, padx=2)
        
    def setup_table(self):
        columns = ("id", "tanggal", "pasangan", "posisi", "style", "entry_price", "stop_loss", "take_profit", "pnl", "status", "risk_ratio", "rsi")
        
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        
        # Define headings
        for col in columns:
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, width=80, anchor=tk.CENTER)
            
        self.tree.column("id", width=30)
        self.tree.column("tanggal", width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Double click to edit
        self.tree.bind("<Double-1>", lambda e: self.on_edit_entry())
        
        # Tags for conditional formatting
        self.tree.tag_configure("profit", background="#d4edda") # Green
        self.tree.tag_configure("loss", background="#f8d7da")   # Red
        self.tree.tag_configure("warning", background="#fff3cd") # Yellow (Risk Ratio < 1.5)
        self.tree.tag_configure("highlight", font=("Arial", 9, "bold")) # RSI > 70 or < 30

    def load_data(self, data=None):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        if data is None:
            data = get_all_trades()
            
        self.current_data = data # Store for export
            
        for row in data:
            tags = []
            
            pnl = row.get("pnl", 0)
            if pnl is not None:
                if pnl > 0:
                    tags.append("profit")
                elif pnl < 0:
                    tags.append("loss")
                    
            risk_ratio = row.get("risk_ratio", 0)
            if risk_ratio is not None and float(risk_ratio) < 1.5:
                if "profit" not in tags and "loss" not in tags:
                    tags.append("warning")
                    
            rsi = row.get("rsi")
            if rsi:
                try:
                    rsi_val = float(rsi)
                    if rsi_val > 70 or rsi_val < 30:
                        tags.append("highlight")
                except:
                    pass
            
            values = (
                row["id"], row["tanggal"], row["pasangan"], row["posisi"], row["style"],
                row["entry_price"], row["stop_loss"], row["take_profit"], row["pnl"], 
                row["status"], row["risk_ratio"], row["rsi"]
            )
            self.tree.insert("", tk.END, values=values, tags=tags)
            
    def apply_filter(self):
        filters = {
            "pasangan": self.cb_pasangan.get(),
            "style": self.cb_style.get(),
            "status": self.cb_status.get(),
            "search": self.ent_search.get()
        }
        filtered_data = get_filtered_trades(filters)
        self.load_data(filtered_data)
        
    def reset_filter(self):
        self.cb_pasangan.set("")
        self.cb_style.set("")
        self.cb_status.set("")
        self.ent_search.delete(0, tk.END)
        self.load_data()
        
    def on_new_entry(self, event=None):
        form = AddEditForm(self, title="New Entry")
        self.wait_window(form)
        self.load_data()
        if hasattr(self.controller, 'update_dashboard'):
            self.controller.update_dashboard()
        
    def on_edit_entry(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a trade to edit.")
            return
            
        item = self.tree.item(selected[0])
        trade_id = item["values"][0]
        
        # We need full data for the form, so let's find it from DB or current_data
        trade_data = next((t for t in self.current_data if t["id"] == trade_id), None)
        
        if trade_data:
            form = AddEditForm(self, title="Edit Entry", trade_data=trade_data)
            self.wait_window(form)
            self.load_data()
            if hasattr(self.controller, 'update_dashboard'):
                self.controller.update_dashboard()
            
    def on_delete_entry(self, event=None):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a trade to delete.")
            return
            
        if messagebox.askyesno("Confirm", "Are you sure you want to delete selected trade(s)?"):
            for s in selected:
                trade_id = self.tree.item(s)["values"][0]
                delete_trade(trade_id)
            self.load_data()
            if hasattr(self.controller, 'update_dashboard'):
                self.controller.update_dashboard()
            
    def on_export_csv(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if filepath:
            success, msg = export_to_csv(self.current_data, filepath)
            if success:
                messagebox.showinfo("Success", msg)
            else:
                messagebox.showerror("Error", msg)
                
    def on_export_excel(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".xlsx", filetypes=[("Excel files", "*.xlsx")])
        if filepath:
            success, msg = export_to_excel(self.current_data, filepath)
            if success:
                messagebox.showinfo("Success", msg)
            else:
                messagebox.showerror("Error", msg)
