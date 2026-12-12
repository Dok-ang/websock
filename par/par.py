import requests
from bs4 import BeautifulSoup

url = "https://minfin.com.ua/ua/currency/nbu/"

r = requests.get(url, timeout=15)
soup = BeautifulSoup(r.text, "html.parser")

rows = soup.find_all("tr")

for row in rows:
    columns = row.find_all("td")

    if len(columns) == 4:
        currency = columns[1].text.strip()
        name = columns[2].text.strip()
        rate = columns[3].get_text(" ", strip=True)

        print(currency, name, rate)