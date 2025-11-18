import sys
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

    def menge_vorhanden(self, name):
        return self.inhalt.get(name, 0)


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


class Eigenschaften:
    def __init__(self, kcal, preis):
        self.kcal = kcal
        self.preis = preis


class Nahrungsmittelsammlung:
    def __init__(self, dateiname):
        self.eigenschaften = {}
        with open(dateiname, "r") as f:
            for line in f:
                zeile = line.strip()
                if zeile:
                    name, kcal, preis = zeile.split("\t")
                    self.eigenschaften[name] = Eigenschaften(float(kcal), int(preis))

    def get_kcal(self, name):
        return self.eigenschaften.get(name, Eigenschaften(0.0, 0)).kcal

    def get_preis(self, name):
        return self.eigenschaften.get(name, Eigenschaften(0.0, 0)).preis


class Koch:
    def __init__(self, rezeptsammlung, nahrungsmittelsammlung, vorrat):
        self.rezepte = rezeptsammlung.rezepte
        self.eigenschaften = nahrungsmittelsammlung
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
                    kcal_pro_100g = self.eigenschaften.get_kcal(zname)
                    kcal += (menge / 100.0) * kcal_pro_100g
                moegliche.append((name, kcal))

        moegliche.sort(key=lambda x: x[1])
        print(f"Mit Ihrem aktuellen Vorrat können Sie folgende {len(moegliche)} Mahlzeiten kochen:")
        for name, kcal in moegliche:
            print(f"{name} ({kcal:.2f} kkal.)")
