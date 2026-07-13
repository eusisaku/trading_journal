import tkinter as tk
from tkinter import ttk
import ttkbootstrap as tb

from gui.table_view import TableView
from gui.dashboard import Dashboard

class MainWindow(tb.Window):
    def __init__(self):
        super().__init__(themename="darkly") # modern dark theme
        self.title("Trading Journal Pro")
        self.geometry("1200x800")
        
        self.setup_ui()
        
    def setup_ui(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Initialize tabs
        self.table_view = TableView(self.notebook, controller=self)
        self.dashboard = Dashboard(self.notebook)
        
        # Add tabs to notebook
        self.notebook.add(self.table_view, text="Trading Data")
        self.notebook.add(self.dashboard, text="Analytics Dashboard")
        
        # Refresh dashboard when tab changes
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)
        
    def on_tab_changed(self, event):
        selected_tab = event.widget.select()
        tab_text = event.widget.tab(selected_tab, "text")
        
        if tab_text == "Analytics Dashboard":
            self.dashboard.load_data()
            
    def update_dashboard(self):
        self.dashboard.load_data()
