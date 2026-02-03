#To do Liste
#import os
Dateivorhanden = open("C:\\Users\\schme\\Desktop\\VS code\\Projekt_todo_liste\\To dos.txt", "r")
Aufgaben = [zeile.strip() for zeile in Dateivorhanden if zeile.strip() != '']  
Dateivorhanden.close()

def menue():
    print("\n---To do Liste---")
    print("1.Aufgabe Hinzufügen")
    print("2.Aufgaben Anzeigen")
    print("3.Aufgabe löschen")
    print("4.Aufgaben Speichern")
    print("5.Liste leeren")
    print("0.Programm Beeenden")

def Aufgabe_Hinzufügen(Aufgabe):
    if Aufgabe not in Aufgaben:
        Aufgaben.append(Aufgabe)
        print(f"{Aufgabe} wurde hinzugefügt")
    else:
        print("\nDie Aufgabe ist bereits vorhanden")

def Aufgabe_löschen(Aufgabe):
    if Aufgabe in Aufgaben:
        Aufgaben.remove(Aufgabe)
        print(f"Aufgabe {Aufgabe} wurde entfernt")
    else:
        print("\nDie Aufgabe ist nicht in der Liste")

def liste_anzeigen(liste):
    if len(liste)<1:
        print("Ihre Liste ist leer")

    else:
        print("---Ihre Todo---")
        for eintrag in liste:
            print(f"- {eintrag}")

def liste_löschen(Liste):
    Liste.clear()
    print("Ihre Liste wurde geleert")

while True:
    menue()
    Auswahl=input("Wählen sie aus 0-5: ")

    if Auswahl=="1":
        Aufgabe_Hinzufügen(input("Aufgabe?:  ").strip())

    elif Auswahl=="2":
        liste_anzeigen(Aufgaben)
    
    elif Auswahl=="3":
        Aufgabe_löschen(input("Was soll gelöscht werden?  ").strip())

    elif Auswahl=="4":
        file=open("C:\\Users\\schme\\Desktop\\VS code\\Projekt_todo_liste\\To dos.txt", "w")
        for eintrag in Aufgaben:
            file.write(eintrag+"\n")
        file.close()
        print("Aufgaben wurden gespeichert")

    elif Auswahl=="5":
        liste_löschen(Aufgaben)

    elif Auswahl=="0":
        print("Programm wird beendet und gespeichert")
        file=open("C:\\Users\\schme\\Desktop\\VS code\\Projekt_todo_liste\\To dos.txt", "w")
        for eintrag in Aufgaben:
            file.write(f"{eintrag}\n")
        file.close()
        break
    else:
        print("\nGeben sie nur Zahlen von 0-5 ein")

