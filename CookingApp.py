import sys
from CookingClasses1 import *

koch = Koch(Rezeptsammlung("Rezepte.txt"),Nahrungsmittelsammlung("Nahrungsmittel.txt"),Vorrat(sys.stdin))
koch.kochbareMahlzeitenAusgeben()
