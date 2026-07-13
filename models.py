from database import get_connection

def insert_trade(data):
    """
    Insert a new trade.
    data should be a dictionary matching the columns.
    """
    conn = get_connection()
    cursor = conn.cursor()
    columns = ', '.join(data.keys())
    placeholders = ', '.join(['?'] * len(data))
    sql = f'INSERT INTO trades ({columns}) VALUES ({placeholders})'
    cursor.execute(sql, tuple(data.values()))
    conn.commit()
    conn.close()

def get_all_trades():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM trades ORDER BY tanggal DESC, id DESC')
    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]
    conn.close()
    
    result = []
    for row in rows:
        result.append(dict(zip(columns, row)))
    return result

def update_trade(trade_id, data):
    conn = get_connection()
    cursor = conn.cursor()
    set_clause = ', '.join([f"{k} = ?" for k in data.keys()])
    sql = f'UPDATE trades SET {set_clause} WHERE id = ?'
    values = tuple(data.values()) + (trade_id,)
    cursor.execute(sql, values)
    conn.commit()
    conn.close()

def delete_trade(trade_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM trades WHERE id = ?', (trade_id,))
    conn.commit()
    conn.close()

def get_filtered_trades(filters):
    """
    filters: dict of field -> value to match exactly, 
    or special handling for dates/search.
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    query = "SELECT * FROM trades WHERE 1=1"
    params = []
    
    # Example logic for filters:
    # {
    #   "pasangan": "EURUSD",
    #   "style": "Day",
    #   "status": "PROFIT",
    #   "search": "some text",
    #   "date_from": "YYYY-MM-DD",
    #   "date_to": "YYYY-MM-DD"
    # }
    
    if filters.get("pasangan"):
        query += " AND pasangan = ?"
        params.append(filters["pasangan"])
    
    if filters.get("style"):
        query += " AND style = ?"
        params.append(filters["style"])
        
    if filters.get("status"):
        query += " AND status = ?"
        params.append(filters["status"])
        
    if filters.get("search"):
        query += " AND (keterangan LIKE ? OR pasangan LIKE ?)"
        search_term = f"%{filters['search']}%"
        params.extend([search_term, search_term])
        
    if filters.get("date_from"):
        query += " AND tanggal >= ?"
        params.append(filters["date_from"])
        
    if filters.get("date_to"):
        query += " AND tanggal <= ?"
        params.append(filters["date_to"])
        
    query += " ORDER BY tanggal DESC, id DESC"
    
    cursor.execute(query, tuple(params))
    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]
    conn.close()
    
    result = []
    for row in rows:
        result.append(dict(zip(columns, row)))
    return result
