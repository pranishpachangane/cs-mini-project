import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

# ── Users table ──────────────────────────────
cursor.execute("DROP TABLE IF EXISTS users")
cursor.execute("""
    CREATE TABLE users (
        id       INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        password TEXT NOT NULL
    )
""")

cursor.executemany("INSERT INTO users (username, password) VALUES (?, ?)", [
    ("admin",   "admin123"),
    ("alice",   "alice@99"),
    ("bob",     "bob#pass"),
])

# ── Products table ────────────────────────────
cursor.execute("DROP TABLE IF EXISTS products")
cursor.execute("""
    CREATE TABLE products (
        id       INTEGER PRIMARY KEY AUTOINCREMENT,
        name     TEXT NOT NULL,
        category TEXT NOT NULL,
        price    REAL NOT NULL,
        in_stock INTEGER NOT NULL DEFAULT 1
    )
""")

cursor.executemany(
    "INSERT INTO products (name, category, price, in_stock) VALUES (?, ?, ?, ?)",
    [
        ("Wireless Mouse",        "Electronics",   799,  1),
        ("Mechanical Keyboard",   "Electronics",  2499,  1),
        ("USB-C Hub (7-in-1)",    "Electronics",  1599,  1),
        ("Noise Cancelling Buds", "Electronics",  3299,  0),
        ("Laptop Stand",          "Accessories",   999,  1),
        ("Webcam 1080p",          "Electronics",  2199,  1),
        ("Desk Organiser",        "Stationery",    349,  1),
        ("HDMI Cable 2m",         "Accessories",   299,  1),
        ("LED Desk Lamp",         "Furniture",     899,  0),
        ("Ergonomic Chair",       "Furniture",   12999,  1),
    ]
)

conn.commit()
conn.close()
print("Database created: shop.db")
print("Tables: users (3 rows), products (10 rows)")
