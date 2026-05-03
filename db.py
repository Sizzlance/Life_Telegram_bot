import sqlite3
from datetime import datetime

async def init_db():
    """Асинхронная инициализация базы данных"""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            birth_date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def save_user(user_id: int, birth_date: datetime):
    """Синхронное сохранение пользователя"""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO users VALUES (?, ?)",
        (user_id, birth_date.strftime("%Y-%m-%d"))
    )
    conn.commit()
    conn.close()

def get_user(user_id: int) -> dict | None:
    """Синхронное получение пользователя"""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT birth_date FROM users WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    return {"birth_date": datetime.strptime(row[0], "%Y-%m-%d")} if row else None

def get_all_users() -> list[dict]:
    """Синхронное получение всех пользователей"""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT user_id, birth_date FROM users")
    users = [
        {"user_id": row[0], "birth_date": datetime.strptime(row[1], "%Y-%m-%d")}
        for row in cursor.fetchall()
    ]
    conn.close()
    return users