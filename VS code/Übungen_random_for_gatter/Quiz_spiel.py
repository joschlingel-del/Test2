
punkte=0


def menue():
    print("\n-------Quiz!------")
    print("Wilkommen Zum Quiz")
    print("Es gibt 5 Fragen mit je 4 Antwortmöglichkeiten (A-D)")
    print("Jederichtige frage gibt 100 punkte(500P MAX)")
    print("------ACHTUNG------\nBei falscher antwort fragen neu beantworten und punkte werden gelöscht")
    print("------Viel Spaß------")
    print("1.Quiz starten")
    print("0.Programm beenden")

def frage_1():
    antwort=False
    print("1.Was macht eine CPU hauptsächlich?")
    print("A)Daten Speicher\nB)Befehle Verarbeiten\nCBilder anzeigen\nD)Internet Verbindung)")
    auswahl=input("Anwort(A-D): ")
    if auswahl=="A":
        print("❌Versuchen sie es nochmal❌")
    elif auswahl=="B":
        print("✅RICHTIG!✅")
        antwort=True
        punkte+=100
    elif auswahl=="C":
        print("❌Versuchen sie es nochmal❌")
    elif auswahl=="D":
        print("❌Versuchen sie es nochmal❌")
    





    
while True:
    menue()
    auswahl=input("Auswählen: ")
    try:
        if auswahl=="1":
            None
        elif auswahl=="0":
            print("Beendet!")
            #viellciht punkteanzahl
            break
        else:
            print("Falsche eingabe")
    except ValueError:
        print("Fehler!")