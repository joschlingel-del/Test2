#account system
import json
mindespasswortlänge=8
with open("C:\\Users\\schme\\Desktop\\VS code\\Projekt_Konsolen_Account_System\\Benutzer_und_passwörter.json","r") as Nutzerdaten:
    Nutzerdictonary={Nutzerdaten}


def passwort_speichern():
    with open("C:\\Users\\schme\\Desktop\\VS code\\Projekt_Konsolen_Account_System\\Benutzer_und_passwörter.json","w") as Benutzer_datei:
        json.dump(Nutzerdictonary,Benutzer_datei)

def menue():
    print("\n---System---")
    print("1.Registrieren")   
    print("2.Anmelden")
    print("0.Beenden")


def registrieren(benutzername,passwort):
    passwortlänge=len(passwort)
    if benutzername not in Nutzerdictonary:
        if passwortlänge>mindespasswortlänge:
            Nutzerdictonary[str(benutzername)] = str(passwort)
            passwort_speichern()
            print(f"Erfolgreich registriert mit dem Nutzer {benutzername}")
        else:
            print("Ihr Passwort muss mindestens 8 zeichen enthalten!")
    else:
        print("Ein anderer Account hat bereits diesen Benutzernamen")


def anmelden(benutzername,passwort):
    if benutzername in Nutzerdictonary:
        passwort_check=Nutzerdictonary.get(benutzername)
        if passwort_check==passwort:
            print("Login erfolgreich!")
        else:
            print("Nutzer oder Passwort falsch")
    else:
        print("Benutzer existiert noch nicht")

def zeigen():
    print(Nutzerdictonary)
 
while True:
    try:
        menue()
        auswahl=input("Auswahl: ")
        if auswahl=="1":
            registrieren(input("Benutzername: "),input("Passwort: "))
        elif auswahl=="2":
            anmelden(input("Nutzername:"),input("Passwort: "))
        elif auswahl=="3":
            zeigen()
        elif auswahl=="0":
            print("Programm Beendet.Alle Daten gespeichert")
            break
        else:
            print("Üngültige eingabe!(Nur 0-2)")
    except:
        ValueError
        print("Ungültige Eingabe")

#Code nochmal durchgehen(vorallem anfang undso)
#zu erldigen:1. Das auslesen von der datei und dann im dictonary speicher