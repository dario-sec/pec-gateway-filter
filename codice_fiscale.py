VALORI_DISPARI = {
    "0": 1, "1": 0, "2": 5, "3": 7, "4": 9, "5": 13, "6": 15, "7": 17, "8": 19, "9": 21,
    "A": 1, "B": 0, "C": 5, "D": 7, "E": 9, "F": 13, "G": 15, "H": 17, "I": 19, "J": 21,
    "K": 2, "L": 4, "M": 18, "N": 20, "O": 11, "P": 3, "Q": 6, "R": 8, "S": 12, "T": 14,
    "U": 16, "V": 10, "W": 22, "X": 25, "Y": 24, "Z": 23,
}

VALORI_PARI = {
    "0": 0, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9":9,
    "A": 0, "B": 1, "C": 2, "D": 3, "E": 4, "F": 5, "G": 6, "H": 7, "I": 8, "J": 9,
    "K": 10, "L": 11, "M": 12, "N": 13, "O": 14, "P": 15, "Q": 16, "R": 17, "S": 18,
    "T": 19, "U": 20, "V": 21, "W": 22, "X": 23, "Y": 24, "Z": 25,
}

ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def calcola_totale(cf: str) -> int:
    totale = 0

    for posizione, carattere in enumerate(cf[:15], start=1):
        if posizione % 2 != 0:
            valore = VALORI_DISPARI[carattere]
        else :
            valore = VALORI_PARI[carattere]

        totale = totale + valore

    return totale

def carattere_controllo(cf: str) -> str:
    totale = calcola_totale(cf)
    resto = totale % 26
    return ALFABETO[resto]

def cf_valido(cf: str) -> bool:
    cf = cf.strip().upper()
    return (
        (len(cf) == 16)
        and cf.isascii()
        and cf.isalnum()
        and (cf[15] == carattere_controllo(cf))
    )


if __name__ == "__main__":
    print(cf_valido("RSSMRA80A01H501U"))     # True
    print(cf_valido("rssmra80a01h501u"))     # True
    print(cf_valido("RSSMRA80A01H501U"))     # True
    print(cf_valido("rssmra80a01h501u"))     # True  (minuscolo normalizzato)
    print(cf_valido("  RSSMRA80A01H501U "))  # True  (spazi tolti)
    print(cf_valido("RSSMRA80A01H501$"))     # False (carattere non ammesso)
    print(cf_valido("RSSMRÀ80A01H501U"))     # False (accento)
    print(cf_valido("BNCLRA92M41F205X"))     # False (controllo sbagliato)
    print(cf_valido("RSSMRA80"))             # False (troppo corto)