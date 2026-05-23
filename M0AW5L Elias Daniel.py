from abc import ABC, abstractmethod
from datetime import datetime, date

class Auto(ABC):
    def __init__(self, rendszam, tipus, berleti_dij):
        self._rendszam = rendszam
        self._tipus = tipus
        self._berleti_dij = berleti_dij

    def get_rendszam(self):
        return self._rendszam

    def get_tipus(self):
        return self._tipus

    def get_berleti_dij(self):
        return self._berleti_dij

    @abstractmethod
    def __str__(self):
        pass


class Szemelyauto(Auto):
    def __init__(self, rendszam, tipus, berleti_dij, utasok_szama):
        super().__init__(rendszam, tipus, berleti_dij)
        self._utasok_szama = utasok_szama

    def get_utasok_szama(self):
        return self._utasok_szama

    def __str__(self):
        return (f"[Személyautó] Rendszám: {self._rendszam}, Típus: {self._tipus}, Férőhely: {self._utasok_szama} fő,"
                f" Ár: {self._berleti_dij} Ft/nap")


class Teherauto(Auto):
    def __init__(self, rendszam, tipus, berleti_dij, teherbiras):
        super().__init__(rendszam, tipus, berleti_dij)
        self._teherbiras = teherbiras

    def get_teherbiras(self):
        return self._teherbiras

    def __str__(self):
        return (f"[Teherautó] Rendszám: {self._rendszam}, Típus: {self._tipus}, Teherbírás: {self._teherbiras} kg,"
                f" Ár: {self._berleti_dij} Ft/nap")


class Berles:
    def __init__(self, auto, datum):
        self._auto = auto
        self._datum = datum

    def get_auto(self):
        return self._auto

    def get_datum(self):
        return self._datum

    def __str__(self):
        return f"Dátum: {self._datum} -> Autó: {self._auto.get_rendszam()} ({self._auto.get_tipus()})"


class Autokolcsonzo:
    def __init__(self, nev):
        self._nev = nev
        self._autok_lista = []
        self._berlesek_lista = []

    def get_nev(self):
        return self._nev

    def get_autok(self):
        return self._autok_lista

    def get_berlesek(self):
        return self._berlesek_lista

    def uj_auto(self, auto):
        self._autok_lista.append(auto)


    def _keres_auto_rendszam_alapjan(self, rendszam):
        for a in self._autok_lista:
            if a.get_rendszam().lower() == rendszam.lower():
                return a
        return None

    def auto_berlese(self, rendszam, datum_szoveg):
        auto = self._keres_auto_rendszam_alapjan(rendszam)
        if auto is None:
            print(" Nincs ilyen rendszámú autó!")
            return None

        try:
            beirt_datum = datetime.strptime(datum_szoveg, "%Y-%m-%d").date()
        except ValueError:
            print("Rossz dátum formátum! Használdó formátum: ÉÉÉÉ-MM-DD")
            return None

        if beirt_datum < date.today():
            print("Nem lehet múltbeli dátumra foglalni!")
            return None

        for b in self._berlesek_lista:
            if b.get_auto().get_rendszam().lower() == rendszam.lower() and b.get_datum() == beirt_datum:
                print(f"A(z) {rendszam} autó már foglalt erre a napra: {beirt_datum}")
                return None

        uj_foglalas = Berles(auto, beirt_datum)
        self._berlesek_lista.append(uj_foglalas)
        return auto.get_berleti_dij()

    def berles_lemondasa(self, rendszam, datum_szoveg):
        try:
            beirt_datum = datetime.strptime(datum_szoveg, "%Y-%m-%d").date()
        except ValueError:
            print("Rossz dátum formátum a lemondásnál!")
            return False

        talalt_berles = None
        for b in self._berlesek_lista:
            if b.get_auto().get_rendszam().lower() == rendszam.lower() and b.get_datum() == beirt_datum:
                talalt_berles = b
                break

        if talalt_berles is not None:
            self._berlesek_lista.remove(talalt_berles)
            print("A bérlés lemondva!!")
            return True
        else:
            print("Nincs ilyen bérlés.")
            return False

    def berlesek_listazasa(self):
        if len(self._berlesek_lista) == 0:
            print("Nincsenek ilyen bérlések.")
            return

        print(f"\nAktuális bérlések")
        for b in self._berlesek_lista:
            print(b)

def rendszer_feltoltese():
    kolcsonzo = Autokolcsonzo("Ha nem akarsz gyalog menni")
    a1 = Szemelyauto("ABC-123", "Zaporozsec 968", 10000, 5)
    a2 = Szemelyauto("DEF-456", "Wartburg 1.3", 14000, 5)
    a3 = Teherauto("GHI-789", "UAZ 452", 28000, 1500)

    kolcsonzo.uj_auto(a1)
    kolcsonzo.uj_auto(a2)
    kolcsonzo.uj_auto(a3)

    kolcsonzo._berlesek_lista.append(Berles(a1, datetime.strptime("2026-06-01", "%Y-%m-%d").date()))
    kolcsonzo._berlesek_lista.append(Berles(a1, datetime.strptime("2026-06-02", "%Y-%m-%d").date()))
    kolcsonzo._berlesek_lista.append(Berles(a2, datetime.strptime("2026-06-03", "%Y-%m-%d").date()))
    kolcsonzo._berlesek_lista.append(Berles(a3, datetime.strptime("2026-06-04", "%Y-%m-%d").date()))

    return kolcsonzo

def main():
    kolcs = rendszer_feltoltese()

    while True:
        print("\n")
        print(f"Üdvözöljük a {kolcs.get_nev()} kölcsönzőnél!")
        print("\n")
        print("1. Bérelhető járművek")
        print("2. Jármű Bérlés")
        print("3. Bérlés lemondása")
        print("4. Aktuális bérlések ")
        print("5. Kilépés a programból")

        valasztas = input(" Válassz egy lehetőséget (1-5): ").strip()

        if valasztas == "1":
            print("\nBérelhető járművek")
            for auto in kolcs.get_autok():
                print(auto)

        elif valasztas == "2":
            print("\nÚj bérlés")
            rendszam = input("Add meg az autó rendszámát: ")
            datum_str = input("Add meg a dátumot (ÉÉÉÉ-MM-DD): ")

            ar = kolcs.auto_berlese(rendszam, datum_str)
            if ar is not None:
                print(f"Az autó lefoglalva,a bérlés ára: {ar} Ft.")

        elif valasztas == "3":
            print("\nLemondás")
            rendszam = input("Autó rendszáma: ")
            datum_str = input("Bérlés dátuma (ÉÉÉÉ-MM-DD): ")
            kolcs.berles_lemondasa(rendszam, datum_str)

        elif valasztas == "4":
            kolcs.berlesek_listazasa()

        elif valasztas == "5":
            print("\nViszlát!")
            break

        else:
            print("\n 1 és 5 között válassz.")


if __name__ == "__main__":
    main()