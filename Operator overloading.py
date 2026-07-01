#Operator overloading
#Crea una classe Frazione che rappresenti una frazione con numeratore e denominatore.
#Implementa i seguenti operatori:
#+ (somma tra frazioni)
#== (uguaglianza tra frazioni, semplificando i valori)
#_str_ per stampare la frazione come "3/4"

class Frazione:
    def __init__(self, numeratore, denominatore):
        self.numeratore = numeratore
        self.denominatore = denominatore

    def __add__(self, altro):
            nuovo_numeratore = (self.numeratore * altro.denominatore) + (altro.numeratore * self.denominatore)
            nuovo_denominatore = self.denominatore * altro.denominatore
            return Frazione(nuovo_numeratore, nuovo_denominatore)
        

    def __eq__(self, altro):
        return (self.numeratore * altro.denominatore) == (altro.numeratore * self.denominatore)

    def __str__(self):
        return f"{self.numeratore}/{self.denominatore}"
    

# Esempio di utilizzo
frazione1 = Frazione(1, 2)
frazione2 = Frazione(1, 4)
somma = frazione1 + frazione2
print(f"Somma: {somma}")  # Output: Somma: 6/8
print(f"Uguaglianza: {frazione1 == frazione2}")  # Output: Uguaglianza: False