"""Miara prowadzenia: czy zadania przechodza sprawdzenie za pierwszym razem.

Czyta prowadzenie/werdykty.jsonl (pisane przez bramka.py) i dla kazdego zadania
bierze jego werdykty w kolejnosci czasu. Liczy:
  - ile zadan przeszlo w pierwszej rundzie,
  - ile rund trwalo srednio dojscie do pierwszego "przeszlo",
  - ktore zadania nie przeszly ani razu.
Zadanie nalezy do dnia swojego pierwszego werdyktu.

Uzycie:
  python miara.py [sciezka/do/werdykty.jsonl] [--od RRRR-MM-DD] [--dzis RRRR-MM-DD]

--od   granica "przed" i "po" (dzien "porzadki wprowadzone", scalenia PR z porzadkami
       albo wlaczenia przelacznika).
--dzis dzien, od ktorego liczy sie "ostatnie 7 dni" (domyslnie dzisiaj).

Kazda wypisywana linia przechodzi przez ascii(): polskie litery traca ogonki,
inne znaki spoza ASCII staja sie "?". Dzieki temu konsola Windows sie nie wywraca.
"""
import argparse
import collections
import datetime
import json
import sys
import unicodedata

_BEZ_OGONKOW = str.maketrans({"ł": "l", "Ł": "L", "–": "-", "—": "-", "„": '"', "”": '"'})


def ascii(tekst):
    tekst = unicodedata.normalize("NFKD", str(tekst).translate(_BEZ_OGONKOW))
    tekst = "".join(z for z in tekst if not unicodedata.combining(z))
    return tekst.encode("ascii", "replace").decode("ascii")


def pisz(*czesci):
    print(ascii(" ".join(str(c) for c in czesci)))



class Parser(argparse.ArgumentParser):
    """Parser, ktorego komunikaty bledow sa w ASCII."""

    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(2, ascii(f"{self.prog}: error: {message}") + "\n")


def data(tekst):
    """Data z argumentu; komunikat o bledzie tylko w ASCII."""
    try:
        return datetime.date.fromisoformat(tekst)
    except ValueError:
        raise argparse.ArgumentTypeError(ascii(f"zla data '{tekst}', potrzebna RRRR-MM-DD")) from None


def chwila(kiedy):
    """Czas werdyktu do sortowania; czas bez strefy traktujemy jak UTC."""
    t = datetime.datetime.fromisoformat(kiedy)
    return t if t.tzinfo else t.replace(tzinfo=datetime.timezone.utc)


def wczytaj(sciezka):
    """Zwraca (zadania, liczba pominietych wierszy)."""
    wiersze, pominiete = [], 0
    with open(sciezka, encoding="utf-8-sig") as plik:
        for linia in plik:
            if not linia.strip():
                continue
            try:
                w = json.loads(linia)
            except ValueError:
                pominiete += 1
                continue
            if not isinstance(w, dict):
                pominiete += 1
                continue
            if w.get("wynik") not in ("przeszlo", "nie-przeszlo") or not w.get("zadanie"):
                continue  # punkt odniesienia bramki ("start") albo werdykt bez zadania
            if not isinstance(w["zadanie"], str) or not isinstance(w.get("kiedy"), str):
                pominiete += 1
                continue
            try:
                w["_chwila"] = chwila(w["kiedy"])
                w["_dzien"] = datetime.date.fromisoformat(w["kiedy"][:10])
            except ValueError:
                pominiete += 1
                continue
            wiersze.append(w)
    wiersze.sort(key=lambda w: w["_chwila"])
    zadania = collections.OrderedDict()
    for w in wiersze:
        zadania.setdefault(w["zadanie"], []).append(w)
    lista = [
        {"zadanie": nazwa, "dzien": ws[0]["_dzien"], "rundy": [w["wynik"] for w in ws]}
        for nazwa, ws in zadania.items()
    ]
    return lista, pominiete


def opis(lista):
    n = len(lista)
    if n == 0:
        return "brak zadan"
    pierwsza = sum(1 for z in lista if z["rundy"][0] == "przeszlo")
    doszly = [z for z in lista if "przeszlo" in z["rundy"]]
    rundy = [z["rundy"].index("przeszlo") + 1 for z in doszly]
    srednio = f"{sum(rundy) / len(rundy):.2f}" if rundy else "-"
    return (
        f"zadan {n}; za pierwszym razem {pierwsza} ({100 * pierwsza / n:.0f}%); "
        f"srednio rund do przejscia {srednio}; bez przejscia {n - len(doszly)}"
    )


def main(argv=None):
    parser = Parser(prog="miara.py", description="Miara prowadzenia z werdyktow bramki.")
    parser.add_argument("sciezka", nargs="?", default="prowadzenie/werdykty.jsonl")
    parser.add_argument("--od", type=data, default=None)
    parser.add_argument("--dzis", type=data, default=datetime.date.today())
    args = parser.parse_args(argv)

    try:
        lista, pominiete = wczytaj(args.sciezka)
    except OSError:
        pisz("Nie da sie otworzyc pliku", args.sciezka,
             "- uruchom z katalogu glownego repozytorium albo podaj sciezke do werdykty.jsonl.")
        return 1
    except UnicodeDecodeError:
        pisz("Plik", args.sciezka, "nie jest tekstem w UTF-8.")
        return 1
    if pominiete:
        pisz(f"Uwaga: pominieto {pominiete} wierszy, ktorych nie da sie odczytac.")
    if not lista:
        pisz("Brak werdyktow z zadaniem w", args.sciezka)
        return 0

    pisz("Od poczatku:      ", opis(lista))
    tydzien = args.dzis - datetime.timedelta(days=6)
    pisz(f"Ostatnie 7 dni:    {opis([z for z in lista if tydzien <= z['dzien'] <= args.dzis])}"
         f"  ({tydzien} - {args.dzis})")
    if args.od:
        pisz(f"Przed {args.od}:  ", opis([z for z in lista if z["dzien"] < args.od]))
        pisz(f"Od {args.od}:     ", opis([z for z in lista if z["dzien"] >= args.od]))
    pisz()
    pisz("Po dniach (dzien pierwszego werdyktu zadania):")
    for dzien in sorted({z["dzien"] for z in lista}):
        pisz(f"  {dzien}  {opis([z for z in lista if z['dzien'] == dzien])}")
    pisz()
    pisz("Zadania (+ przeszlo, - nie przeszlo):")
    for z in lista:
        znaki = " ".join("+" if r == "przeszlo" else "-" for r in z["rundy"])
        pisz(f"  {z['dzien']}  {ascii(z['zadanie'])[:40]:<40} {znaki}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
