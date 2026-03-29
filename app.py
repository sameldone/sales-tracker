import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Create database and table
def init_db():
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT,
            amount REAL
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()

    if request.method == "POST":
        item = request.form["item"]
        amount = float(request.form["amount"])

        cursor.execute("INSERT INTO sales (item, amount) VALUES (?, ?)", (item, amount))
        conn.commit()
        return redirect("/")

    cursor.execute("SELECT * FROM sales")
    sales = cursor.fetchall()

    total = sum(s[2] for s in sales)

    conn.close()
    return render_template("index.html", sales=sales, total=total)

app.run(debug=True)
