#passwortgenerator
import random #importiert dinge wie random.choice() oder random.random()
import datetime#import datum und uhrzeit aktuelle uhrzeit datetime.datetime.now()
import os

buchstaben="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"       
sonderzeichen="!§$%&?"
zahlen="123456789"


def menue():                      #gibt das menü aus
    print("\n---Zufallspasswort---")
    print("1.Passwort nur mit buchstaben")
    print("2.Passwort mit buchstaben und sonderzeichen")
    print("3.Nur Zahlen")
    print("4.Alles Zusammen")
    print("5.Passwörter löschen")
    print("6.Datei öffnen")
    print("0.Beenden")


def datei_öffnen():     #öffnet die datei mithilfe von os.startfile(dateipfad)
    os.startfile("C:\\Users\\schme\\Desktop\\VS code\\Projekt_Passwortgenerator\\Zufallspasswort.txt")


def passwort_nur_buchstaben(länge):     #länge=userinput für die länger des gewünschten passwotes
    if länge>0:                                                     #prüft ob die länger größer als 0 ist
        zufallsauswahl=random.choices(buchstaben,k=länge)           #wenn ja wird der der variable zufallszahl mithilfe von random.choices(woraus er wählen soll,k=wie viel er wählen soll) und packt diese werte in eine liste
        zufallsauswahlstring= "".join(zufallsauswahl)               #diese liste wird hier zusammengefügt sodass die variabkle zufallsstring einen einzelen string hat mit dem passwort
        return zufallsauswahlstring
    else:
        print("Geben sie eine gültige Zahl ein!")


def passwort_nur_zahlen(länge):         #länge=userinput für die länger des gewünschten passwotes
    if länge>0:
        zufallsauswahl=random.choices(zahlen,k=länge)               #funktioniert genau gleich wie oben nur das der zahlen string verwendet wird 
        zufallsauswahlstring= "".join(zufallsauswahl)
        return zufallsauswahlstring
    else:
        print("Geben sie eine gültige Zahl ein!")


def passwort_buchstaben_sonderzeichen(länge):#länge=userinput für die länger des gewünschten passwotes
    if länge>0:
        zufallauswahl=random.choices(sonderzeichen+buchstaben,k=länge) #wie oben nur das der sonderzeichen und buchstaben string zusammengefügt wird sodass es mehr auswahl möglichkeizen gibt
        zufallauswahlstring="".join(zufallauswahl) 
        return zufallauswahlstring
    else:
        print("Geben sie eine gültige Zahl ein!")


def passwort_zahlen_buchstaben_sonderzeichen(länge):
    if länge>0:
        zufallauswahl=random.choices(sonderzeichen+buchstaben+zahlen,k=länge)#wie oben nur das alles zusammngefügt wird
        zufallauswahlstring="".join(zufallauswahl) 
        return zufallauswahlstring
    else:
        print("Geben sie eine gültige Zahl ein!")


def alles_passwort_speichern():
    zeit=datetime.datetime.now()                                #gibt der variable zeit die aktuelle uhrzeit und datum
    with open(r"C:\\Users\\schme\\Desktop\\VS code\\Projekt_Passwortgenerator\\Zufallspasswort.txt","a") as passwortdatei:          #öffnet die datei und mithilfe von a(add)werden die dinge hinzugefügt
        passwortdatei.write(f"\nAlles Passwort: {passwort_zahlen_buchstaben_sonderzeichen(int(input("Geben sie die länge ein: ")))}   Zeitpunkt: {zeit}")#duch das \n wird es immer in einer neuen zeile sein.
    print("Ihr Passwort wurde gespeichert")


def buchstaben_passwort_speichern():#funktioniert genauso wie oben nur mit der jweiligen funktion
    zeit=datetime.datetime.now()
    with open(r"C:\\Users\\schme\\Desktop\\VS code\\Projekt_Passwortgenerator\\Zufallspasswort.txt","a") as passwortdatei:
        passwortdatei.write(f"\nBuchstaben Passwort: {passwort_nur_buchstaben(int(input("Geben sie die länge ein: ")))}   Zeitpunkt: {zeit}")
    print("Ihr Passwort wurde gespeichert")


def buchstaben_sonderzeichen_passwort_speichern():
    zeit=datetime.datetime.now()
    with open(r"C:\\Users\\schme\\Desktop\\VS code\\Projekt_Passwortgenerator\\Zufallspasswort.txt","a") as passwortdatei:
        passwortdatei.write(f"\nDoppel Passwort: {passwort_buchstaben_sonderzeichen(int(input('Geben sie die Länge ein: ')))}   Zeitpunkt: {zeit}")
    print("Ihr Passwort wurde gespeichert")


def passwort_zahlen_speichern():
    zeit=datetime.datetime.now()
    with open(r"C:\\Users\\schme\\Desktop\\VS code\\Projekt_Passwortgenerator\\Zufallspasswort.txt","a") as passwortdatei:
        passwortdatei.write(f"\nZahlen Passwort: {passwort_nur_zahlen(int(input("Geben sie die länge ein: ")))}    Zeitpunkt: {zeit}")
    print("Ihr Passwort wurde gespeichert")


def passwörtet_löschen():
    with open(r"C:\\Users\\schme\\Desktop\\VS code\\Projekt_Passwortgenerator\\Zufallspasswort.txt","w") as passwortdatei:# geht in den write(w) modus um dinge zu überschreiben
        passwortdatei.write(" ")#in der datei wird alles mit leezeichen über schreiben worduch alles gelöscht iwd
    print("Passwörter gelöscht")


while True:
    try:
        menue()
        auswahl=input("Wählen sie aus(0-6): ")
        if auswahl=="1":
            buchstaben_passwort_speichern()
        elif auswahl=="2":
            buchstaben_sonderzeichen_passwort_speichern()
        elif auswahl=="3":
            passwort_zahlen_speichern()
        elif auswahl=="4":
            alles_passwort_speichern()
        elif auswahl=="5":
            passwörtet_löschen()
        elif auswahl=="6":
            datei_öffnen()
        elif auswahl=="0":
            break
        else:
            print("Ungültige Angabe!")
    except:
        ValueError
        print("Üngültige einagbe")