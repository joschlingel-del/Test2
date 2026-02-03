#Wetter App
import requests
apikey="b88558b20b2a4638a2f150806260202"            #der api key von WeatherAPi.com

def nutzereingabe():                                    #nutzereingabe
    stadt=input("Geben sie ihre Stadt ein: ").strip()   #stadt wird eingegeben un die leerzechen mit.strip entfernt
    return stadt

def menue():                                        #zeigt menü an
    print("\n---Wetter Daten---")
    print("1.Wetter anzeigen")
    print("0.Beenden")

def wetter_anzeigen(stadt):                                                 #gibt der variable  url die richtige website(zu sehen auf WeatherApi.com) /current.json gibt an das es die aktuelle wetterlage sein soll
    url=f"http://api.weatherapi.com/v1/current.json?key={apikey}&q={stadt}" #der api key und die stadt wird hinten angefügt d
    urlantwort=requests.get(url)                               #mit request.get wird der variable url antowort die daten aus der webiste(api) hinzugefügt
    wetterdict=urlantwort.json()                                #die daten werden in eine json datei umgewandelt wodurch man es mit einem dictonary nutzen kann
    print(f"Die Aktuelle Temparatur in {stadt} liegt bei {wetterdict["current"]["temp_c"]} grad celsius")   #printed die temparatur
    print(f"Die Daten wurden zuletzt aktualisiert am: {wetterdict["current"]["last_updated"]}")                #pinted die uhrzeit wann es aktualiesiert wurde
    return wetterdict["current"]["temp_c"]


while True:
    menue()
    auswahl=input("Geben sie ein(0-1): ")
    try:
        if auswahl=="1":
            wetter_anzeigen(nutzereingabe())
        elif auswahl=="0":
            print("Beendet")
            break
        else:
            print("Ungültige Eingabe")
    except ConnectionError:
        print("Keine Internetverbindung")
        
    except KeyError:
        print("Stadt konnte nicht gefunden werden!")


    