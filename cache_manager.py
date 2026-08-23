import sqlite3
import json

def setup_cache():
    # 1. This creates a tiny database file named 'ai_cache.db' in your folder automatically
    conn = sqlite3.connect('ai_cache.db')
    cursor = conn.cursor()
    
    # 2. Create a table with two columns: the unique item ID, and the saved AI data
    cursor.execute('''CREATE TABLE IF NOT EXISTS extracted_data
                      (item_id TEXT PRIMARY KEY, ai_result TEXT)''')
    conn.commit()
    return conn

def get_cached_result(conn, item_id):
    # 3. Look up the item ID in our database to see if we already have the answer
    cursor = conn.cursor()
    cursor.execute("SELECT ai_result FROM extracted_data WHERE item_id = ?", (item_id,))
    row = cursor.fetchone()
    
    if row:
        # If we found it, convert the saved text back into a usable Python format
        return json.loads(row[0]) 
    
    # If we have never seen this item before, return nothing
    return None 

def save_to_cache(conn, item_id, result_dict):
    # 4. Save the AI's brand new answer into our database for next time
    cursor = conn.cursor()
    cursor.execute("INSERT OR REPLACE INTO extracted_data (item_id, ai_result) VALUES (?, ?)", 
                   (item_id, json.dumps(result_dict)))
    conn.commit()