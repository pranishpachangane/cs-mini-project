from flask import Flask, request, redirect, url_for, session, render_template
import sqlite3

app = Flask(__name__)
app.secret_key = "demo_secret_key"
DB = "shop.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


# ─────────────────────────────────────────────
#  VULNERABLE LOGIN (string concatenation)
# ─────────────────────────────────────────────
@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    injected_query = None

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        #   VULNERABLE: user input directly concatenated into SQL
        query = "SELECT * FROM users WHERE username='" + username + "' AND password='" + password + "'"
        injected_query = query          # send to template so student can see it

        conn = get_db()
        cursor = conn.execute(query)
        user = cursor.fetchone()
        conn.close()

        if user:
            session["logged_in"] = True
            session["username"] = username
            return redirect(url_for("products"))
        else:
            error = "Invalid credentials."

    return render_template("login.html", error=error, injected_query=injected_query)


# ─────────────────────────────────────────────
#  SECURE LOGIN (parameterized query)
# ─────────────────────────────────────────────
@app.route("/secure", methods=["GET", "POST"])
def secure_login():
    error = None

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        #   SECURE: placeholders — user input never touches SQL string
        query = "SELECT * FROM users WHERE username = ? AND password = ?"

        conn = get_db()
        cursor = conn.execute(query, (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            session["logged_in"] = True
            session["username"] = username
            return redirect(url_for("products"))
        else:
            error = "Invalid credentials."

    return render_template("login.html",
                           error=error,
                           injected_query=None,
                           secure_mode=True)


# ─────────────────────────────────────────────
#  PRODUCTS PAGE
# ─────────────────────────────────────────────
@app.route("/products")
def products():
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    conn = get_db()
    all_products = conn.execute("SELECT * FROM products").fetchall()
    conn.close()
    return render_template("products.html",
                           products=all_products,
                           username=session.get("username"))


# ─────────────────────────────────────────────
#  LOGOUT
# ─────────────────────────────────────────────
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
