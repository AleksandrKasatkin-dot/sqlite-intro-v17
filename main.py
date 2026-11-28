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

# 1. Все записи
print("Все записи:")
for row in con.execute("SELECT * FROM device_checks ORDER BY id"):
    print(row)

# 2. Выбор по категории
chosen_category = "Плановая"
print("\nВыбранная категория:")
for row in con.execute(
    "SELECT * FROM device_checks WHERE category = ?", (chosen_category,)
):
    print(row)

# 3. Числовой фильтр (value > 30)
limit = 30
print("\nФильтр (value > 30):")
for row in con.execute(
    "SELECT * FROM device_checks WHERE value > ?", (limit,)
):
    print(row)

# 4. Сортировка по value по возрастанию
print("\nСортировка по value ASC:")
for row in con.execute("SELECT * FROM device_checks ORDER BY value ASC, id ASC"):
    print(row)

# 5. Изменение записи
record_id = 1
new_value = 50
con.execute(
    "UPDATE device_checks SET value = ? WHERE id = ?",
    (new_value, record_id)
)
con.commit()
print(f"\nПосле изменения id = {record_id}:")
print(con.execute(
    "SELECT * FROM device_checks WHERE id = ?", (record_id,)
).fetchone())

# 6. Удаление другой записи
record_id = 5
con.execute("DELETE FROM device_checks WHERE id = ?", (record_id,))
con.commit()
print("\nПосле удаления:")
for row in con.execute("SELECT * FROM device_checks ORDER BY id"):
    print(row)

con.close()