# agentenfunk.py – Level 2: Agentenfunk entschlüsseln

funk = "Rpsptxp Xpwofyr opc Kpyeclwp: Opc Lrpye hlcepe spfep Lmpyo ty Clfx 404. Old Alddhzce wlfepe AJESZY3. Gtpw Rwünv!"


# (a) Verschiebt jeden Buchstaben um schluessel Stellen
def verschiebe(text, schluessel):
    ergebnis = ""
    for zeichen in text:
        if "A" <= zeichen <= "Z":  # kein isalpha(), sonst wird auch "ü" verschoben
            ergebnis += chr((ord(zeichen) - ord("A") + schluessel) % 26 + ord("A"))
        elif "a" <= zeichen <= "z":
            ergebnis += chr((ord(zeichen) - ord("a") + schluessel) % 26 + ord("a"))
        else:
            ergebnis += zeichen  # Ziffern, Umlaute, Satzzeichen bleiben gleich
    return ergebnis


# (b) Tests
print("(b) Tests")
print(verschiebe("Hallo", 3))    # erwartet: Kdoor
print(verschiebe("Kdoor", -3))   # erwartet: Hallo


# (c) Alle 26 Schlüssel durchprobieren
print("\n(c) Brute Force")
for schluessel in range(26):
    print(schluessel, verschiebe(funk, -schluessel))  # Entschlüsseln = rückwärts verschieben

# Antwort (c): Schlüssel 11, Passwort PYTHON3


# (d) True, wenn agent, raum oder passwort im Text vorkommt
def ist_deutsch(text):
    text = text.lower()
    return "agent" in text or "raum" in text or "passwort" in text


print("\n(d) Nur der passende Klartext")
for schluessel in range(26):
    klartext = verschiebe(funk, -schluessel)
    if ist_deutsch(klartext):
        print(schluessel, klartext)


# (e) Buchstaben zählen und Schlüssel über das häufigste "e" berechnen
print("\n(e) Häufigkeitsanalyse")
haeufigkeit = {}
for zeichen in funk.lower():
    if "a" <= zeichen <= "z":
        haeufigkeit[zeichen] = haeufigkeit.get(zeichen, 0) + 1

haeufigster = max(haeufigkeit, key=haeufigkeit.get)
schluessel = (ord(haeufigster) - ord("e")) % 26  # Abstand zu "e" = Schlüssel

print("Häufigster Buchstabe:", haeufigster, "-> Schlüssel:", schluessel)
print(verschiebe(funk, -schluessel))


# Bonus: eigene Botschaft verschlüsseln
print("\nBonus: Eigene Botschaft verschlüsseln")
botschaft = input("Text: ")
eigener_schluessel = int(input("Schlüssel: "))
print("Verschlüsselt:", verschiebe(botschaft, eigener_schluessel))
