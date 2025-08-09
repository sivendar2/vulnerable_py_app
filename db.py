import sqlite3

def query_users(sql):
    conn = sqlite3.connect("test.db")
    cur = conn.cursor()
    cur.execute(sql)  # ❌ unsafe: executes raw SQL
    results = cur.fetchall()
    conn.close()
    return results
