from bs4 import BeautifulSoup
import requests
import urllib3
#Para desarrollo
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
BCVurl=requests.get("https://www.bcv.org.ve/", headers=headers, verify=False, timeout=10)
TasaBCV = BeautifulSoup(BCVurl.content, "html.parser")
usd = TasaBCV.find('div', id='dolar').find('strong').text.strip()
eur = TasaBCV.find('div', id='euro').find('strong').text.strip()
usd_float = float(usd.replace(',', '.'))
eur_float = float(eur.replace(',', '.'))
print(f"💵 Dólar BCV: {usd_float:.2f} Bs.")
print(f"💶 Euro BCV: {eur_float:.2f} Bs.")
