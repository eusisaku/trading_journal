def validate_trade_data(data):
    """
    Validates trade data before inserting or updating.
    Returns (True, "") if valid, (False, "Error message") if invalid.
    """
    if not data.get("tanggal"):
        return False, "Tanggal tidak boleh kosong."
        
    try:
        entry = float(data.get("entry_price", 0))
        sl = float(data.get("stop_loss", 0))
        tp = float(data.get("take_profit", 0))
    except ValueError:
        return False, "Entry, SL, dan TP harus berupa angka."
        
    if entry <= 0 or sl <= 0 or tp <= 0:
        return False, "Entry, SL, dan TP harus angka positif."
        
    if sl == entry:
        return False, "SL tidak boleh sama dengan Entry."
        
    posisi = data.get("posisi", "").upper()
    if posisi == "BUY":
        if tp <= entry:
            return False, "Untuk BUY, TP harus lebih besar dari Entry."
        if sl >= entry:
            return False, "Untuk BUY, SL harus lebih kecil dari Entry."
    elif posisi == "SELL":
        if tp >= entry:
            return False, "Untuk SELL, TP harus lebih kecil dari Entry."
        if sl <= entry:
            return False, "Untuk SELL, SL harus lebih besar dari Entry."
            
    return True, ""

def calculate_risk_ratio(entry, sl, tp):
    """
    Auto-calculate RISK RATIO = ABS((Entry - SL) / (TP - Entry))
    """
    try:
        entry = float(entry)
        sl = float(sl)
        tp = float(tp)
        
        if tp == entry:
            return 0.0
            
        return round(abs((entry - sl) / (tp - entry)), 2)
    except (ValueError, TypeError, ZeroDivisionError):
        return 0.0

def calculate_status(pnl):
    """
    Auto-calculate STATUS = PROFIT/LOSS/BREAK EVEN berdasarkan PNL
    """
    try:
        pnl = float(pnl)
        if pnl > 0:
            return "PROFIT"
        elif pnl < 0:
            return "LOSS"
        else:
            return "BREAK EVEN"
    except (ValueError, TypeError):
        return "BREAK EVEN"
