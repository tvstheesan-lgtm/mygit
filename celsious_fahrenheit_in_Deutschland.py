# ein paar Konstanten zum Leeren des Bildschirms
C_CLEAR = "\x1b[2J"
C_HOME  = "\x1b[1;1H"    # move to absolute line 1, column 1
C_CLEAR_HOME = C_CLEAR + C_HOME

# Celsius nach Fahrenheit umrechnen -------
print(C_CLEAR_HOME, end='')
print("Umrechnung von Temperaturen von Celsius nach Fahrenheit")
print("=======================================================")
print()
print("Bitte geben Sie einen Temperaturwert in Celsius ein.")
print("Geben sie dabei die Temperatur als Kommazahl ohne Nennung der Einheit an.")
print()

# Eingabe ----------------------------------
eingabe = input("Celsius> ")

# Eingabe überprüfen -----------------------
# 1. Ersetze alle "," durch "."
eingabe_komma = eingabe.replace(",", ".")
anzahl_stellen = len(eingabe_komma)

# 2. Versuche eine Fließkommazahl aus dem Text zu lesen
try:
    celsius = float(eingabe_komma)
except:
    print('Ihre Eingabe "' + eingabe + '" wurde nicht als Zahlenwert erkannt.')
    quit()

# Umrechnung nach Fahrenheit
fahrenheit = celsius * 9/5 + 32

# In einen String umwandeln und dabei auf möglichst wenige signifikante Stellen runden
ausgabe = f"{fahrenheit:.{anzahl_stellen}}"

# Dezimalpunkt für deutsche Leser durch Komma ersetzen
ausgabe = ausgabe.replace(".", ",")

# Ausgabe des Ergebnisses
print(eingabe + ' °C entspricht ' + ausgabe + " °F.\n")

# Ende.
