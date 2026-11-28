import sqlite3
from pathlib import Path

# Папка, где лежит скрипт — база создастся рядом
folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")

# Создание таблицы
con.execute("""
CREATE TABLE IF NOT EXISTS device_checks (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")

# Исходные данные (10 записей, 3 категории)
data = [
    ("Мультиметр", "Плановая", 45),
    ("Осциллограф", "Плановая", 30),
    ("Термометр", "Плановая", 15),
    ("Манометр", "Плановая", 60),
    ("Гигрометр", "Внеплановая", 10),
    ("Люксметр", "Внеплановая", 40),
    ("Тахиметр", "Плановая", 25),
    ("Анемометр", "Калибровка", 90),
    ("Дозиметр", "Калибровка", 20),
    ("Шумомер", "Плановая", 35),
]

count = con.execute("SELECT COUNT(*) FROM device_checks").fetchone()[0]
if count == 0:
    con.executemany(
        "INSERT INTO device_checks (name, category, value) VALUES (?, ?, ?)",
        data
    )
    con.commit()
