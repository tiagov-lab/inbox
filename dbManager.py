import sqlite3

DB_PATH = "messages.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)  
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "messages" (
            "id" INTEGER UNIQUE,
            "text" TEXT,
            "timestamp" TEXT DEFAULT (DATETIME('now')),
            "is_processed" INTEGER NOT NULL DEFAULT 0,
            PRIMARY KEY("id" AUTOINCREMENT)
        )
    """)
    conn.commit()
    conn.close()
    
def insert_message(text: str):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            'INSERT INTO "messages" ("text") VALUES (?)',
            (text,)
        )