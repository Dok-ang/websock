import requests
import json
from flask import *
from flask_socketio import *
app=Flask(__name__)
app.secret_key="12345"
socketio=SocketIO(app)
import sqlite3
con=sqlite3.connect("chat.db")
cursor=con.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT,
password TEXT
)
""")
cursor.close()
con.commit()
con.close()
messages=[]
connected_users={}
"""@app.route("/",methods=["GET","POST"])
def index():
    if request.method=="POST":
        message=request.form["message"]
        messages.append(message)
        print(message)
    return render_template("index.html",mg=messages)"""
@app.route("/")
def index():
    username=session.get("username")
    #r=requests.get("http://192.168.0.109:5000/api/online")
    s=sorted(set(connected_users.values()))
    print(s)
    if not username:
        return redirect("/login")
    return render_template("index.html",username=username,users=s)

@app.route("/rate",methods=["GET","POST"])
def rate():
    result=""
    if request.method=="POST":
        grosh=float(request.form["grosh"])
        gfrom=request.form["gfrom"]
        gto=request.form["gto"]

        url="https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
        r=requests.get(url)
        data=json.loads(r.text)
        for d in data:
            if d["cc"]=="USD":
                #print(f'{d["cc"]}: {d["rate"]}')
                usd=d["rate"]
            if d["cc"]=="EUR":
                #print(f'{d["cc"]}: {d["rate"]}')
                eur=d["rate"]
        result=grosh
        if gfrom=="UAH":
            if gto=="USD":
                result=grosh/usd
            elif gto=="EUR":
                result=grosh/eur
        elif gfrom=="USD":
            if gto=="UAH":
                result=grosh*usd
            elif gto=="EUR":
                result=usd/eur*grosh
        elif gfrom=="EUR":
            if gto=="UAH":
                result=grosh*eur
            elif gto=="USD":
                result=eur/usd*grosh
    return render_template("rate.html",result=result)
@app.route("/aaa")
def aaa():
    return render_template("aaa.html")


@app.route("/api/users")
def api_users():
    con=sqlite3.connect("chat.db")
    rows=con.execute("SELECT username FROM users ORDER BY username").fetchall()
    con.close()
    print(rows)
    return jsonify([row[0] for row in rows])

@app.route("/registration",methods=["GET","POST"])
def registration():
    if request.method=="POST":
        username=request.form["username"]
        password=request.form["password"]
        con=sqlite3.connect("chat.db")
        cursor=con.cursor()
        cursor.execute("INSERT INTO users (username,password) VALUES (?, ?)",(username,password))
        con.commit()
        cursor.close()
        con.close()
        return redirect("/login")
    return render_template("registration.html")

@app.route("/game")
def game():
    return render_template("game.html")
@app.route("/drr")
def drr():
    return render_template("drr.html")

@app.route("/login",methods=["GET","POST"])
def login():
    try:
        if request.method=="POST":
            username=request.form["username"]
            password=request.form["password"]
            con=sqlite3.connect("chat.db")
            cursor=con.cursor()
            cursor.execute("SELECT * FROM users WHERE username=? AND password=?",(username,password))
            user=cursor.fetchall()
            con.commit()
            cursor.close()
            con.close()
            if user:
                session["username"]=user[0][1]
                return redirect("/")
        return render_template("login.html")
    except:
        pass
@socketio.on("message")
def handle_message(message):
    print("Отримано:",message["username"],message["text"])
    socketio.emit("message",message)
@socketio.on("connect")
def handle_connect():
    username=session.get("username")
    #print(username)
    if username:
        connected_users[request.sid]=username
@socketio.on("disconnect")
def handle_disconnect(reason=None):
    if request.sid in connected_users:
        del connected_users[request.sid]
@app.route("/api/online")
def api_online():
    if not session.get("username"):
        return jsonify({"error":"login"})
    return jsonify(sorted(set(connected_users.values())))

socketio.run(app,debug=True,host="0.0.0.0",port=5000)
