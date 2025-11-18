from itertools import combinations

class Eigenschaften:
    def __init__(self, kcal, preis):
        self.kcal = float(kcal)
        self.preis = int(preis)

class Nahrungsmittelsammlung:
    def __init__(self, dateiname):
        self.infos = {}
        with open(dateiname, "r") as f:
            for line in f:
                name, kcal, preis = line.strip().split()
                self.infos[name] = Eigenschaften(kcal, preis)

    def gibEigenschaften(self, name):
        return self.infos.get(name, None)

class Vorrat:
    def __init__(self, quelle):
        self.bestand = {}
        for line in quelle:
            name, menge = line.strip().split('\t')
            self.bestand[name] = int(menge)

    def get(self, name):
        return self.bestand.get(name, 0)

class Rezept:
    def __init__(self, name):
        self.name = name
        self.zutaten = {}

    def fuegeHinzu(self, zutat, menge):
        self.zutaten[zutat] = self.zutaten.get(zutat, 0) + int(menge)

    def getName(self):
        return self.name

class Rezeptsammlung:
    def __init__(self, dateiname):
        self.rezepte = []
        with open(dateiname, "r") as f:
            rezept = None
            for line in f:
                line = line.strip()
                if not line:
                    rezept = None
                elif rezept is None:
                    rezept = Rezept(line)
                    self.rezepte.append(rezept)
                else:
                    zutat, menge = line.split('\t')
                    rezept.fuegeHinzu(zutat, menge)

    def getRezepte(self):
        return self.rezepte

class Koch:
    def __init__(self, rezepte, nahrung, vorrat):
        self.rezepte = rezepte.getRezepte()
        self.nahrung = nahrung
        self.vorrat = vorrat

    def kcalBerechnen(self, rezept):
        return sum(self.nahrung.gibEigenschaften(z).kcal * m / 100 for z, m in rezept.zutaten.items())

    def maximalerNutzen(self, anzahlRezepte, budgetEuro):
        budgetCent = int(budgetEuro * 100)

        beste_kombination = None
        max_kcal = -1

        for kombi in combinations(self.rezepte, anzahlRezepte):
            gesamt_bedarf = {}
            for rezept in kombi:
                for zutat, menge in rezept.zutaten.items():
                    gesamt_bedarf[zutat] = gesamt_bedarf.get(zutat, 0) + menge

            kosten = 0
            for zutat, menge in gesamt_bedarf.items():
                fehlmenge = max(0, menge - self.vorrat.get(zutat))
                eigenschaft = self.nahrung.gibEigenschaften(zutat)
                if eigenschaft:
                    kosten += fehlmenge * eigenschaft.preis
                else:
                    kosten += fehlmenge * 0

            if kosten <= budgetCent:
                kcal = sum(self.kcalBerechnen(r) for r in kombi)
                if kcal > max_kcal:
                    max_kcal = kcal
                    beste_kombination = [r.getName() for r in kombi]

        if beste_kombination:
            return (round(max_kcal, 2), beste_kombination)

        return None
