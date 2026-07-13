import tkinter as tk
from tkinter import ttk
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from models import get_all_trades

class Dashboard(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.setup_ui()
        self.load_data()
        
    def setup_ui(self):
        # Stats Frame
        self.stats_frame = ttk.LabelFrame(self, text="Statistics")
        self.stats_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Labels for stats
        self.lbl_total_trades = ttk.Label(self.stats_frame, text="Total Trades: 0", font=("Arial", 10, "bold"))
        self.lbl_total_trades.grid(row=0, column=0, padx=10, pady=5, sticky=tk.W)
        
        self.lbl_win_rate = ttk.Label(self.stats_frame, text="Win Rate: 0%", font=("Arial", 10, "bold"))
        self.lbl_win_rate.grid(row=0, column=1, padx=10, pady=5, sticky=tk.W)
        
        self.lbl_total_pnl = ttk.Label(self.stats_frame, text="Total PnL: 0", font=("Arial", 10, "bold"))
        self.lbl_total_pnl.grid(row=0, column=2, padx=10, pady=5, sticky=tk.W)
        
        self.lbl_profit_factor = ttk.Label(self.stats_frame, text="Profit Factor: 0", font=("Arial", 10, "bold"))
        self.lbl_profit_factor.grid(row=1, column=0, padx=10, pady=5, sticky=tk.W)
        
        self.lbl_avg_rr = ttk.Label(self.stats_frame, text="Avg RR Ratio: 0", font=("Arial", 10, "bold"))
        self.lbl_avg_rr.grid(row=1, column=1, padx=10, pady=5, sticky=tk.W)
        
        self.lbl_best_worst = ttk.Label(self.stats_frame, text="Best/Worst Trade: 0 / 0", font=("Arial", 10, "bold"))
        self.lbl_best_worst.grid(row=1, column=2, padx=10, pady=5, sticky=tk.W)
        
        # Charts Frame
        self.charts_frame = ttk.Frame(self)
        self.charts_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.figure = Figure(figsize=(10, 6), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.figure, self.charts_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
    def load_data(self):
        data = get_all_trades()
        if not data:
            self.clear_charts()
            return
            
        df = pd.DataFrame(data)
        
        # Calculate Stats
        total_trades = len(df)
        
        df['pnl'] = pd.to_numeric(df['pnl'], errors='coerce').fillna(0)
        df['risk_ratio'] = pd.to_numeric(df['risk_ratio'], errors='coerce').fillna(0)
        
        wins = df[df['pnl'] > 0]
        losses = df[df['pnl'] < 0]
        
        win_count = len(wins)
        win_rate = (win_count / total_trades) * 100 if total_trades > 0 else 0
        
        total_pnl = df['pnl'].sum()
        
        gross_profit = wins['pnl'].sum()
        gross_loss = abs(losses['pnl'].sum())
        profit_factor = gross_profit / gross_loss if gross_loss > 0 else (gross_profit if gross_profit > 0 else 0)
        
        avg_rr = df['risk_ratio'].mean()
        
        best_trade = df['pnl'].max()
        worst_trade = df['pnl'].min()
        
        # Update Labels
        self.lbl_total_trades.config(text=f"Total Trades: {total_trades}")
        self.lbl_win_rate.config(text=f"Win Rate: {win_rate:.2f}%")
        self.lbl_total_pnl.config(text=f"Total PnL: {total_pnl:.2f}")
        self.lbl_profit_factor.config(text=f"Profit Factor: {profit_factor:.2f}")
        self.lbl_avg_rr.config(text=f"Avg RR Ratio: {avg_rr:.2f}")
        self.lbl_best_worst.config(text=f"Best/Worst Trade: {best_trade:.2f} / {worst_trade:.2f}")
        
        # Update Charts
        self.update_charts(df)
        
    def clear_charts(self):
        self.figure.clear()
        self.canvas.draw()
        
    def update_charts(self, df):
        self.figure.clear()
        
        # Sort by date for equity curve
        df_sorted = df.sort_values(by='tanggal')
        
        # 1. Equity Curve
        ax1 = self.figure.add_subplot(221)
        ax1.plot(df_sorted['tanggal'], df_sorted['pnl'].cumsum(), marker='o', linestyle='-')
        ax1.set_title("Equity Curve (Cumulative PnL)")
        ax1.tick_params(axis='x', rotation=45)
        
        # 2. Performance per Style
        ax2 = self.figure.add_subplot(222)
        style_pnl = df.groupby('style')['pnl'].sum()
        style_pnl.plot(kind='bar', ax=ax2, color=['green' if v > 0 else 'red' for v in style_pnl.values])
        ax2.set_title("PnL per Style")
        ax2.tick_params(axis='x', rotation=45)
        
        # 3. Win Rate per Pair
        ax3 = self.figure.add_subplot(223)
        def calc_win_rate(group):
            wins = len(group[group['pnl'] > 0])
            total = len(group)
            return (wins / total * 100) if total > 0 else 0
            
        pair_wr = df.groupby('pasangan').apply(calc_win_rate)
        pair_wr.plot(kind='bar', ax=ax3, color='blue')
        ax3.set_title("Win Rate per Pair (%)")
        ax3.tick_params(axis='x', rotation=45)
        ax3.set_ylim(0, 100)
        
        # Adjust layout
        self.figure.tight_layout()
        self.canvas.draw()
