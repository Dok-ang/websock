import requests
import json
url="https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
r=requests.get(url)
data=json.loads(r.text)
for d in data:
    if d["cc"]=="USD":
        print(f'{d["cc"]}: {d["rate"]}')
    if d["cc"]=="EUR":
        print(f'{d["cc"]}: {d["rate"]}')