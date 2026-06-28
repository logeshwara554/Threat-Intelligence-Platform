from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime
import sqlite3

app = Flask(__name__)
app.secret_key = "ThreatIntelSecret"

DATABASE = "database.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def login():
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    conn = get_db()
    cur = conn.cursor()

    total = cur.execute("SELECT COUNT(*) FROM iocs").fetchone()[0]

    high = cur.execute(
        "SELECT COUNT(*) FROM iocs WHERE threat_level='High'"
    ).fetchone()[0]

    critical = cur.execute(
        "SELECT COUNT(*) FROM iocs WHERE threat_level='Critical'"
    ).fetchone()[0]

    medium = cur.execute(
        "SELECT COUNT(*) FROM iocs WHERE threat_level='Medium'"
    ).fetchone()[0]

    low = cur.execute(
        "SELECT COUNT(*) FROM iocs WHERE threat_level='Low'"
    ).fetchone()[0]

    iocs = cur.execute("SELECT * FROM iocs ORDER BY id DESC").fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        total=total,
        high=high,
        critical=critical,
        medium=medium,
        low=low,
        iocs=iocs,
    )


@app.route("/login", methods=["POST"])
def do_login():
    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "admin123":
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))

# ---------------- ADD IOC ---------------- #

@app.route("/add")
def add():
    return render_template("add_ioc.html")


@app.route("/save", methods=["POST"])
def save():

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO iocs
        (ioc_type,ioc_value,threat_level,description,date_added)
        VALUES(?,?,?,?,?)
    """,(

        request.form["ioc_type"],
        request.form["ioc_value"],
        request.form["threat_level"],
        request.form["description"],
        datetime.now().strftime("%d-%m-%Y %H:%M")

    ))

    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))

# ---------------- DELETE ---------------- #

@app.route("/delete/<int:id>")
def delete(id):

    conn=get_db()

    conn.execute("DELETE FROM iocs WHERE id=?",(id,))

    conn.commit()

    conn.close()

    return redirect(url_for("dashboard"))

# ---------------- VIEW IOC ---------------- #

@app.route("/ioc/<int:id>")
def view_ioc(id):

    conn=get_db()

    ioc=conn.execute(
        "SELECT * FROM iocs WHERE id=?",(id,)
    ).fetchone()

    conn.close()

    return render_template("view_ioc.html",ioc=ioc)

# ---------------- SEARCH ---------------- #

@app.route("/search")
def search():

    keyword=request.args.get("q","")

    conn=get_db()

    results=conn.execute("""

SELECT *

FROM iocs

WHERE

ioc_type LIKE ?

OR

ioc_value LIKE ?

OR

threat_level LIKE ?

OR

description LIKE ?

""",

(

f"%{keyword}%",

f"%{keyword}%",

f"%{keyword}%",

f"%{keyword}%"

)

).fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        total=len(results),
        high=0,
        critical=0,
        medium=0,
        low=0,
        iocs=results
    )

if __name__ == "__main__":
    app.run(debug=True)
