"""Informační systém „Databáze filamentů“ – Flask + SQLite.

Spuštění:
    python init_db.py     (jen poprvé nebo po změně schema.sql / data.sql)
    python app.py         → otevřít http://127.0.0.1:5000
"""
import sqlite3
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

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

@app.route("/add", methods=["GET", "POST"])
def add():
    db = get_db()
    typy = db.execute("SELECT nazev FROM typy ORDER BY nazev").fetchall()
    chyba = None

    if request.method == "POST":
        typ = request.form.get("typ", "").strip()
        znacka = request.form.get("znacka", "").strip()
        barva = request.form.get("barva", "").strip()
        pocet_text = request.form.get("pocet", "").strip()
        tiskne_se = 1 if request.form.get("tiskne_se") == "1" else 0

        if not typ:
            chyba = "Vyber typ filamentu."
        elif not znacka:
            chyba = "Zadej značku."
        elif not barva:
            chyba = "Zadej barvu."
        else:
            try:
                pocet = int(pocet_text)
                if pocet < 0:
                    chyba = "Počet musí být nezáporné celé číslo."
            except ValueError:
                chyba = "Počet musí být celé číslo."

        if chyba is None:
            db.execute(
                "INSERT INTO sklad (typ, znacka, barva, pocet, tiskne_se) "
                "VALUES (?, ?, ?, ?, ?)",
                (typ, znacka, barva, pocet, tiskne_se),
            )
            db.commit()
            db.close()
            return redirect(url_for("index"))

    db.close()
    return render_template("add.html", typy=typy, chyba=chyba)
if __name__ == "__main__":
    app.run(debug=True)



