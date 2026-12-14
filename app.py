from flask import Flask, request
import sqlite3, subprocess

app = Flask(__name__)

@app.route("/user")
def user():
    name = request.args.get("name")
    db = sqlite3.connect("app.db")
    # Medvetet sårbart: SQL-injektion
    return str(db.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall())

@app.route("/ping")
def ping():
    host = request.args.get("host")
    # Medvetet sårbart: kommandoinjektion
    return subprocess.check_output("ping -c 1 " + host, shell=True)
