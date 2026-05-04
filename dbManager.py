import sqlite3

DB_PATH = "messages.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)  # creates the file if it doesn't exist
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

