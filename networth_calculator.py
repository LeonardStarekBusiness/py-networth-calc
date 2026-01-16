konto=3900+1480
bargeld=80
gold_1u=1
gold_01u=2

import requests
from bs4 import BeautifulSoup

def numberify(stringe):
    pre, post, pref=str(stringe)[:str(stringe).find(".")], str(stringe)[str(stringe).find(".")+1:], ""
    for i in range(len(pre)):
        if i>0 and i%3==0:# and i!=len(pre)-1:
            pref = "."+pref
        pref, i = pre[-(i+1)]+pref , i+1
    return (pref+","+post[:2]).replace(" ","")

url = "https://www.goldpreis.at/gold/goldmuenzen/wiener-philharmoniker/#!purchase,117,0"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
titles = soup.find_all(style="white-space:nowrap") #find all numbers

for title in titles:
    new= title.text.replace("€","").replace(" ","").replace(".","").replace(",",".")
    if float(new)>2000.0:
        goldpreis=float(new)
        print("gold sell price: ",numberify(goldpreis)," EYPO","\n")
        break #take first number

networth= konto+ bargeld+ goldpreis*gold_1u+ goldpreis*gold_01u/10 #calculate
pre, post, pref=str(networth)[:str(networth).find(".")], str(networth)[str(networth).find(".")+1:], ""
for i in range(len(pre)):
    if i>0 and i%3==0:# and i!=len(pre)-1:
        pref = "."+pref
    pref, i = pre[-(i+1)]+pref , i+1

print("NETWORTHE: ",numberify(networth)," EYPO")
