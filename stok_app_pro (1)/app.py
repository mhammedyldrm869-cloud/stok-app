from flask import Flask, render_template, request, redirect
import sqlite3, os

app = Flask(__name__)
DB="database.db"

def get_db():
    return sqlite3.connect(DB)

def init_db():
    conn=get_db()
    c=conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS products(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        quantity INTEGER,
        price REAL
    )''')
    conn.commit()
    conn.close()

@app.route("/")
def index():
    conn=get_db()
    c=conn.cursor()
    c.execute("SELECT * FROM products")
    data=c.fetchall()
    conn.close()
    return render_template("index.html", products=data)

@app.route("/add", methods=["POST"])
def add():
    name=request.form["name"]
    quantity=request.form["quantity"]
    price=request.form["price"]
    conn=get_db()
    c=conn.cursor()
    c.execute("INSERT INTO products(name,quantity,price) VALUES(?,?,?)",(name,quantity,price))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    conn=get_db()
    c=conn.cursor()
    c.execute("DELETE FROM products WHERE id=?",(id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__=="__main__":
    init_db()
    app.run(host="0.0.0.0", port=10000)
