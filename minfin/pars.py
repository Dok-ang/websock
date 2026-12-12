import requests
from bs4 import *
url="https://minfin.com.ua/ua/currency/nbu/"
r=requests.get(url)
#print(r.text)
"""r.encoding="utf-8"
with open("minfin.html","w",encoding="utf-8") as f:
    f.write(r.text)"""
soup=BeautifulSoup(r.text,"html.parser")
block=soup.find(class_="sc-1x32wa2-2 iRaQiD") # блок з курсами валют
#print(block.prettify())
for element in block.children:
    print(element.name)
#block=block.find("tbody") # блок з курсами валют
#for element in block.children:
#    print(element.name)
rows=block.find_all(class_="sc-1x32wa2-5")
#print(len(rows))
rows=soup.find_all("tr")
for row in rows:
    col=row.find_all("td")
    if len(col)==4:
        print(col[1].text,col[2].text,col[3].text)
    #print(col)

#for row in rows:
#    print(row)