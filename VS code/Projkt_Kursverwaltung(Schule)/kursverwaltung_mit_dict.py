schueler={}
import json
import os

with open("C:\\Users\\schme\\Desktop\\VS code\\Projkt_Kursverwaltung(Schule)\\Schüler.json","r") as Schüler_daten:
    daten=json.load(Schüler_daten)  #mit json.load wird das dict in der datei einer variable zugewiesen und kann so zum nutzer dict hunzugefügt werden
    schueler.update(daten)           #das schuelerdict wird geupdatet mit dem dict aus der json datei was in der daten variable gespeichert wurde


def kurs_speichern():
    with open("C:\\Users\\schme\\Desktop\\VS code\\Projkt_Kursverwaltung(Schule)\\Schüler.json","w") as kursdaten:
        json.dump(schueler,kursdaten)

def person_hinzufuegen(name,startpunkte,startfehlstunden):
    if name not in schueler:
        schueler[name]=[startpunkte,startfehlstunden]       #index 0 ist punkte und index 1 ist fehlstunden in der liste des schlüssels
        print(f"Person {name} wurde hinzugefügt")
    else:
        print(f"Schüler {name} ist bereits vorhanden")


def entferne_person(name):
    if name not in schueler:
        print(f"Der Schüler konnte nicht gefunden werden")
    else:
        schueler.pop(name)#entfernt schüler mithilfe des schlüssels,alle werte werden auch entfernt
        print(f"Die person {name} wurde entfernt")

def update_punkte(name,delta,pluspunkte):   #delta=plus oder minus punkte
    if name in schueler:
        if delta=="+":
            schueler[name][0]+=pluspunkte                           #es wird auf die punkte zugegriffen mit dem index 0,[name]greift auf den schlüssel zu und[0]greift auf die liste zu wo die punkte index 0 sind
            print(f"Es wurden {pluspunkte} Punkte zu {name} hinzugefügt")
        elif delta=="-":
            schueler[name][0]-=pluspunkte
            print(f"Es wurden {pluspunkte} Punkte von {name} entfernt")
        else:
            print("Ungültige Eingabe")

def update_fehlstunden(name,delta,plusstunden):
      if name in schueler:
        if delta=="+":                                                  #überpürft was gemach werden soll
            schueler[name][1]+=plusstunden                           #es wird auf die fehlstunden zugegriffen mit dem index 1,[name]greift auf den schlüssel zu und[0]greift auf die liste zu wo die punkte index 1 sind
            print(f"Es wurden {plusstunden} Fehlstunden zu {name} hinzugefügt")
        elif delta=="-":
            schueler[name][1]-=plusstunden
            print(f"Es wurden {plusstunden} Fehlstunden von {name} entfernt")
        else:
            print("Ungültige Eingabe")

def print_ueberblick():
    länge_dict=len(schueler)        #Weist die länge des schueler dicts einer variable zu
    if länge_dict==0:               #überprft ob das schueler dict leer ist wenn ja dann wird der kurs ist leer ausgegeben
        print("Ihr Kurs ist leer")
    elif länge_dict>=1:              #wenn das größer oder gleich  1 ist dann werden die schüler ausgegeben
        for person in schueler:     #variable person bekommt bei jedem durchlauf den wert des schülers(schlüssels)
            print(f"\nName: {person} \tPunkte:{schueler[person][0]} \tFehlstunden: {schueler[person][1]}")#gibt die werte und name des schülers schön aus
    else:
        print("Fehler!")
    

def bester_teilnehmer():
    if len(schueler) == 0:  #überpüft ob überhaupt schüler in dem dictonary sind
        print("Kein Schüler vorhanden")
        return

    max_punkte = -1         #max punktzahl wird auf -1 gesetzt weil jede max punktzahl größer sein muss als di vorherige
    bester_name = ""        #name des besten schülers ist auch erstmal leer

    for name in schueler:   #für jeden namen in schüler wird :
        punkte = schueler[name][0]  #die variable punkte die punkte des derzeitigen schülers(aus dem durchlauf) zugeweisen ändert sich  also immer

        if punkte > max_punkte:     #wenn die punkte des aktuellen schülers größer als die des vorherigen sind 
            max_punkte = punkte     #wird der variabke max punkte die aktuellen punkte zugewiesen
            bester_name = name       #Bester name bekommmt der name aus dem derweiligen max durchlauf

    print(f"Der beste Teilnehmer ist {bester_name} mit {max_punkte} Punkten")   #erfolgsnachricht


def kritische_liste(grenze):
    if len(schueler)==0:                #prüft ob schüler in der liste sind wenn nicht dann wird die funktion mit return beendet
        print("Keine schüler vorhanden")
        return
    
    kritsche_schueler=[]        #leere liste anfangs für schüler de über der grenze liegen
    for name in schueler:                         #jeder durchlauf wird name verändert mit einem name aus dem sschueler dictonary
        fehlstunden_schüler=schueler[name][1]   #1 ist der index der punkte, fehlstunden_schüler werden die fehlstunden des aktuellen schülers(name)zugewiesen
        
        if fehlstunden_schüler>=grenze:         #prüft ob die fehlstunden des schülers über der grenze sind wenn ja wird er der liste hinzugefügt
            kritsche_schueler.append(name)
            

    print("Folgende Schüler sind über der Grenze:")
    for wert in kritsche_schueler:              #die gefüllt liste mit den kritischen schüler wird durchlazufen und jeder schüler der sich dadrin befindet wid ausgegebn
        print(f"{wert}\n")

def datei_öffnen():
    os.startfile("C:\\Users\\schme\\Desktop\\VS code\\Projkt_Kursverwaltung(Schule)\\Schüler.json")

def menue():
    print("\n---Kursverwaltung---")
    print("1.Person Hinzufügen")
    print("2.Person entfernen")
    print("3.Punkte verändern")
    print("4.Fehlstunden verändern")
    print("5. Überblick anzeigen")
    print("6.Bester Teilnehmer")
    print("7.Kritische Liste(Fehlstunden)")
    print("8.KursDatei öffnen")
    print("0. Beenden")

while True:
    try:
        menue()
        auswahl=int(input("Was wählen sie(0-7): "))

        if auswahl==1:
            person_hinzufuegen(input("Name: "),int(input("Punkte: ")),int(input("Fehlstunden: ")))
            kurs_speichern()
        elif auswahl==2:
            entferne_person(input("Geben sie den Namen ein: ").strip())
            kurs_speichern()
        elif auswahl==3:
            update_punkte(input("Name des Schülers: ").strip(),input("Was wollen sie tun (+/-): "),int(input("Anzahl der Punkte: ")))
        elif auswahl==4:
            update_fehlstunden(input("Name des Schülers: ").strip(),input("Was wollen sie tun (+/-): "),int(input("Anzahl der Stunden: ")))
        elif auswahl==5:
            print_ueberblick()
        elif auswahl==6:
            bester_teilnehmer()
        elif auswahl==7:
            kritische_liste(int(input("Grenze(Fehlstunden): ")))
        elif auswahl==8:
            datei_öffnen()
        elif auswahl==0:
            kurs_speichern()
            print("Programm beendet und gespeichert")
            break
        else:
            print("Ungültige Eingabe")
    except ValueError:
        print("Fehler!")