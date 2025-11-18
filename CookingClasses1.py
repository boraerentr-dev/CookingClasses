import sys
from operator import truediv


class Vorrat:
    def __init__(self, eingabe_stream):
        self.inhalt = {}
        for line in eingabe_stream:
            zeile = line.strip()
            if zeile:
                name, menge = zeile.split("\t")
                self.inhalt[name] = int(menge)

    def hat_zutat(self, name, menge):
        return self.inhalt.get(name, 0) >= menge


class Rezeptsammlung:
    def __init__(self, dateiname):
        self.rezepte = []
        with open(dateiname, "r") as f:
            block = []
            for line in f:
                zeile = line.strip()
                if zeile:
                    block.append(zeile)
                else:
                    if block:
                        name = block[0]
                        zutaten = []
                        for z in block[1:]:
                            zname, menge = z.split("\t")
                            zutaten.append((zname, int(menge)))
                        self.rezepte.append((name, zutaten))
                        block = []
            if block:
                name = block[0]
                zutaten = []
                for z in block[1:]:
                    zname, menge = z.split("\t")
                    zutaten.append((zname, int(menge)))
                self.rezepte.append((name, zutaten))


class Nahrungsmittelsammlung:
    def __init__(self, dateiname):
        self.werte = {}
        with open(dateiname, "r") as f:
            for line in f:
                zeile = line.strip()
                if zeile:
                    name, kcal = zeile.split("\t")
                    self.werte[name] = float(kcal)


class Koch:
    def __init__(self, rezeptsammlung, nahrungsmittelsammlung, vorrat):
        self.rezepte = rezeptsammlung.rezepte
        self.kcal_werte = nahrungsmittelsammlung.werte
        self.inhalt = vorrat.inhalt
        self.vorrat = vorrat

    def kochbareMahlzeitenAusgeben(self):
        moegliche = []

        for name, zutaten in self.rezepte:
            kochbar = True
            for zname, menge in zutaten:
                if not self.vorrat.hat_zutat(zname, menge):
                    kochbar = False
                    break

            if kochbar:
                kcal = 0.0
                for zname, menge in zutaten:
                    kcal_pro_100g = self.kcal_werte.get(zname, 0.0)
                    kcal += (menge / 100.0) * kcal_pro_100g
                moegliche.append((name, kcal))

        moegliche.sort(key=lambda x: x[1])
        print(f"Mit Ihrem aktuellen Vorrat können Sie folgende {len(moegliche)} Mahlzeiten kochen:")
        for name, kcal in moegliche:
            print(f"{name} ({kcal:.2f} kkal.)")
