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

import init_db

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
    chyba =""
    check=True

    if request.method == "POST":
        typ = request.form.get("typ", "")
        znacka = request.form.get("znacka", "")
        barva = request.form.get("barva", "")
        pocet_text = request.form.get("pocet", "")


        if not typ:
            chyba = "Vyber typ filamentu."
            check=False 
        elif not znacka:
            chyba = "Zadej značku filamentu"
            check=False
        elif not barva:
            chyba = "Zadej barvu filamentu"
            check = False
        else:
            try:
                pocet=int(pocet_text)
                if pocet <1:
                    chyba="Počet nesmí být menší než jedna"
                    check=False
            except ValueError:
                chyba = "Počet musí mít hodnotu int"
                check = False

        if check==True:
            db.execute("INSERT INTO sklad (typ, znacka, barva, pocet, tiskne_se) VALUES (?, ?, ?, ?, ?)",
            (typ, znacka, barva, pocet, 0))
            db.commit()
            db.close()
            return redirect(url_for("index"))

    db.close()
    return render_template("add.html", typy=typy, chyba=chyba)



if __name__ == "__main__":
    app.run(debug=True)



