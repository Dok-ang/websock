from flask import *
import sqlite3
app=Flask(__name__)
con=sqlite3.connect("test.db")
con.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
con.execute("INSERT INTO users VALUES ('admin', '12345')")
con.execute("INSERT INTO users VALUES ('user', 'qwerty')")
con.commit()
con.close()
@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        con = sqlite3.connect("test.db")
        sql = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        # ' UNION SELECT password, username FROM users WHERE username ='admin' --
        # ' OR True -- 
        # admin'; DROP TABLE users; --
        print(sql)
        user = con.execute(sql).fetchone()
        con.close()
        if user:
            message = f"Вхід успішний! Вітаю, {user[0]}"
        else:
            message = "Неправильний логін або пароль"

    return f"""
        <h2>Авторизація</h2>
        <form method="POST">
            <input name="username" placeholder="Логін"><br><br>
            <input name="password" placeholder="Пароль" type="password"><br><br>
            <button>Увійти</button>
        </form>
        <h3>{message}</h3>
    """
app.run(host="0.0.0.0")