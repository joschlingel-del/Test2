import requests


url="http://api.weatherapi.com/v1/current.json?key=b88558b20b2a4638a2f150806260202&q=London"        #gibt der variable url die richtige url mit dem api key und der stadt am ende

response=requests.get(url)          #gibt der respones varibalke das die daten auf der url in die variable
wetterdict=response.json()          #macht das dict der url in eine json datei(dict) mit der man mithilfe der variable wetterdict zugreifen kann

print(wetterdict["current"]["temp_c"])#greift auf die werte zu
