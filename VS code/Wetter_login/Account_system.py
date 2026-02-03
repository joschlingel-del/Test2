#account system
import json
Nutzerdictonary={}
mindespasswortlänge=8


with open("C:\\Users\\schme\\Desktop\\VS code\\Wetter_Login\\Benutzer_und_passwörter.json","r") as Nutzerdaten:#datei wrd geöffnet und es wird im nächsten schritt ausgelesen
    daten=json.load(Nutzerdaten)        #mit json.load wird das dict in der datei einer variable zugewiesen und kann so zum nutzer dict hunzugefügt werden
    Nutzerdictonary.update(daten)       #das nutzerdict wird geupdatet mit dem dict aus der json datei was in der daten variable gespeichert wurde



def passwort_speichern():
    with open("C:\\Users\\schme\\Desktop\\VS code\\Wetter_Login\\Benutzer_und_passwörter.json","w") as Benutzer_datei:# öffnet die datei und gibt der datei den namen nutzerdatei
        json.dump(Nutzerdictonary,Benutzer_datei)       #json dump fügt das objekt(nutzerdict) in die zieldatei ein(Benutzer datei)

def menue():        #zeigt das menü an
    print("\n---System---")
    print("1.Registrieren")   
    print("2.Anmelden")
    print("0.Beenden")


def registrieren(benutzername,passwort):#benutzername=Nutzername des user  # pw=pw des users
    passwortlänge=len(passwort)                         #weißt der variable passwrtlänge die länge der zeichen in der variable passwort zu, mithilfe von len(length)
    if benutzername not in Nutzerdictonary:             #wird geprüft ob benutzername vorhaden ist oder nicht
        if passwortlänge>mindespasswortlänge:           #es wird üerprüft ob die länge der mindestlänge zustimmt
            Nutzerdictonary[benutzername]=passwort      #dict[key]=value fügt dem dict der variable in klammern als key zu und den dazugehörigen wert mithilfe von = zeichen dahiner
            passwort_speichern()        #fügt die oben genannte funktion pw speichern aus wodurch das pw in der json datei gespeichert wird
            print(f"Erfolgreich registriert mit dem Nutzer {benutzername}")#zeigt erfolgsnachricht
        else:
            print("Ihr Passwort muss mindestens 8 zeichen enthalten!")
    else:
        print("Ein anderer Account hat bereits diesen Benutzernamen")


def anmelden(benutzername,passwort):#benutzername=Nutzername des user  # pw=pw des users
    if benutzername in Nutzerdictonary:#wird geprüft ob benutzername vorhaden ist 
        passwort_check=Nutzerdictonary.get(benutzername)    #passwortcheck variable  wird mithilfe von dict.get(key) dem value des keys in den klammern zugewiesen
        if passwort_check==passwort:                        #wenn der value von dem key mit dem eingegebenen übereinstimmt wird der nutzer eingeloggt
            print(f"Login erfolgreich!")
        else:
            print("Nutzer oder Passwort falsch")
    else:
            print("Benutzer existiert noch nicht")

def zeigen():
    print(Nutzerdictonary)
    return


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
