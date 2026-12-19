# API чату на Flask

Після входу в чат відкрий одну з двох адрес у браузері. У відповідь отримаєш список імен у форматі JSON.

| Запит | Що повертає | Приклад |
| --- | --- | --- |
| `GET /api/users` | Усі зареєстровані імена з `chat.db` | `["anna", "oleh"]` |
| `GET /api/online` | Імена тих, хто зараз у чаті | `["anna"]` |

Усі кроки нижче виконуються в **кореневому `app.py`** поруч із `chat.db`.
Імпорти вже є. Рядок `socketio.run(...)` має залишитися останнім у файлі.

## Простий рівень. Усі зареєстровані користувачі

**1. Додай цей код перед `socketio.run(...)`.**

```python
@app.route("/api/users")
def api_users():
    if not session.get("username"):
        return jsonify({"error": "login required"}), 401

    con = sqlite3.connect("chat.db")
    try:
        rows = con.execute("SELECT username FROM users ORDER BY username").fetchall()
    finally:
        con.close()

    return jsonify([row[0] for row in rows])
```

- `@app.route` задає адресу. Коли ти відкриваєш її, браузер надсилає запит `GET`, а Flask викликає `api_users()`.
- `session.get("username")` перевіряє, чи ти увійшов у чат. Код `401` означає, що потрібно увійти.
- `SELECT username` бере з таблиці `users` лише імена. Паролі не потрапляють у відповідь. Блок `finally` закриває з’єднання з базою навіть у разі помилки.
- SQLite повертає рядки на кшталт `("anna",)`. Вираз `row[0]` дістає ім’я, а `jsonify` перетворює список на JSON.

**2. Запусти чат і перевір список.**

1. Відкрий термінал у папці з `app.py`. Якщо бракує бібліотек, виконай `python -m pip install Flask Flask-SocketIO requests`.
2. Запусти сервер командою `python app.py`.
3. Якщо ще немає облікового запису, [зареєструйся](http://127.0.0.1:5000/registration). Потім [увійди в чат](http://127.0.0.1:5000/login).
4. У новій вкладці того самого браузера відкрий [`/api/users`](http://127.0.0.1:5000/api/users). У списку має бути й твоє ім’я.

## Складний рівень. Хто зараз онлайн

У цьому чаті «онлайн» означає, що користувач увійшов і має відкрите з’єднання з чатом.
У `static/script.js` виклик `io()` уже відкриває його. В `app.py` уже є словник `connected_users = {}` для обліку з’єднань.

**1. Заміни обидва старі обробники підключення й відключення.**

Знайди блок від `@socketio.on("connect")` до `del connected_users[request.sid]` включно.
Замість нього встав цей код.

```python
@socketio.on("connect")
def handle_connect():
    username = session.get("username")
    if username:
        connected_users[request.sid] = username


@socketio.on("disconnect")
def handle_disconnect(reason=None):
    connected_users.pop(request.sid, None)
```

- У `login()` ім’я записується в `session["username"]`. Тому під час підключення читаємо ключ `"username"` замість `"session"`.
- `request.sid` — ідентифікатор окремого з’єднання. За ним зберігаємо ім’я в словнику.
- Виправ назву події з `disconect` на `disconnect`, як у прикладі. Коли вкладка закривається, `pop()` видаляє зі словника лише її з’єднання.

**2. Додай ще одну адресу перед `socketio.run(...)`.**

```python
@app.route("/api/online")
def api_online():
    if not session.get("username"):
        return jsonify({"error": "login required"}), 401

    return jsonify(sorted(set(connected_users.values())))
```

`values()` бере імена з усіх з’єднань. `set()` прибирає повтори, якщо чат відкритий у кількох вкладках. `sorted()` сортує імена.

**3. Перевір, як змінюється список.**

1. Збережи `app.py`. Якщо сервер не перезапустився автоматично, зупини його через `Ctrl+C` і знову виконай `python app.py`.
2. Відкрий [чат](http://127.0.0.1:5000/) у двох вкладках під своїм іменем. У третій відкрий [`/api/online`](http://127.0.0.1:5000/api/online). Якщо твоє ім’я `anna` і в чаті більше нікого немає, побачиш `["anna"]`.
3. Закрий одну вкладку чату й онови сторінку API. Має залишитися `["anna"]`.
4. Закрий останню вкладку чату й онови сторінку API. Після відключення побачиш `[]`. Ім’я `anna` залишиться в [`/api/users`](http://127.0.0.1:5000/api/users).
