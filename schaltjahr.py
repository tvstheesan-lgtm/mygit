
while True:
    print("Bitte geben sie ein Jahr ein.")
    print("Programmende mit 'ende'.")

    jahr_str = input("Jahr> ")

    if jahr_str.lower() == 'ende':
        break

    try:
        # diese Zeile kann zu einem Fehler führen
        jahr = int(jahr_str)
    except:
        print("Sorry, aber Ihre Eingabe >" + jahr_str + "< ist unverständlich.")
        continue

    # jetzt die drei Regeln anwendnen
    ist_schaltjahr = (jahr % 4 == 0) and (not(jahr % 100 == 0) or (jahr % 400 == 0))

    # Ergebnis ausgeben
    if ist_schaltjahr == True:
        print("Das eingegebene Jahr ist ein Schaltjahr")
    else:
        print("Das eingegebene Jahr ist KEIN Schaltjahr")
