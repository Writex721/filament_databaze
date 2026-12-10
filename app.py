"""Informační systém „Databáze filamentů“ – Flask + SQLite.

Spuštění:
    python init_db.py     (jen poprvé nebo po změně schema.sql / data.sql)
    python app.py         → otevřít http://127.0.0.1:5000
"""
import sqlite3
from pathlib import Path

from flask import Flask, render_template

app = Flask(__name__)
DATABAZE = Path(__file__).parent / "databaze.db"


def get_db():
    """Otevře spojení s databází."""
    db = sqlite3.connect(DATABAZE)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


# ---------- Seznam: READ všech záznamů ----------
@app.route("/")
def index():
    db = get_db()
    sklad = db.execute(
        "SELECT id, typ, znacka, barva, pocet, tiskne_se FROM sklad ORDER BY typ"
    ).fetchall()
    db.close()
    return render_template("index.html", sklad=sklad)



# ---------- Seznam typů filamentů ----------
@app.route("/typy")
def typy():
    db = get_db()
    radky = db.execute(
        "SELECT id, nazev, teplota_tryska, teplota_podlozka FROM typy ORDER BY id"
    ).fetchall()
    db.close()
    return render_template("typy.html", typy=radky)


if __name__ == "__main__":
    app.run(debug=True)



