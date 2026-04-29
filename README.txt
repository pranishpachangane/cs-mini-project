# SQL Injection Demo — Setup & Run Guide

## Folder Structure
```
sql_injection_demo/
├── app.py
├── database_setup.py
├── requirements.txt
├── README.txt
└── templates/
    ├── login.html
    └── products.html
```

---

## HOW TO RUN IN VS CODE

### Step 1 — Open the folder in VS Code
File → Open Folder → select the `sql_injection_demo` folder

### Step 2 — Open the Terminal in VS Code
Press:  Ctrl + ` (backtick)   OR   Terminal → New Terminal

### Step 3 — Install Flask
```
pip install Flask
```

### Step 4 — Create the database
```
python database_setup.py
```
You should see:
  Database created: shop.db
  Tables: users (3 rows), products (10 rows)

### Step 5 — Run the app
```
python app.py
```
You should see:
  Running on http://127.0.0.1:5000

### Step 6 — Open in browser
Go to:  http://127.0.0.1:5000

---

## DEMO STEPS

### Normal Login
- URL: http://127.0.0.1:5000
- Username: admin
- Password: admin123
- Result: Login succeeds, products displayed

### SQL Injection Attack
- URL: http://127.0.0.1:5000  (Vulnerable Version)
- Username: ' OR '1'='1
- Password: anything
- Result: Login bypassed! All products displayed.

### Secure Version
- URL: http://127.0.0.1:5000/secure
- Username: ' OR '1'='1
- Password: anything
- Result: Login FAILS — injection blocked.

---

## VALID TEST ACCOUNTS
| Username | Password  |
|----------|-----------|
| admin    | admin123  |
| alice    | alice@99  |
| bob      | bob#pass  |

---

## STOP THE SERVER
Press Ctrl + C in the terminal.
