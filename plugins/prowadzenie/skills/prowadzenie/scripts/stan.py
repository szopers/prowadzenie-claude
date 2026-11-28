"""Stan prowadzenia: zadania, terminy, alarmy i przelaczniki - wyliczone z plikow.

Uzycie:
  python stan.py [katalog_repozytorium] [--dzis RRRR-MM-DD]
  python stan.py --biuro sciezka/do/projekty.txt [--dzis RRRR-MM-DD]

Czyta z <repo>/prowadzenie/:
  zadania/*.md       linia "Stan: ..." (otwarte | w sprawdzeniu | zamkniete | wstrzymane)
                     i daty w sekcji "## Przebieg",
  werdykty.jsonl     werdykty bramki (opcjonalnie),
  terminy.md         "- RRRR-MM-DD · co · co zrobic", zrobione: " · zrobione" na koncu,
  przelaczniki.md    "- nazwa: wlaczone od RRRR-MM-DD" albo "- nazwa: wylaczone",
  sesje/             notatki z sesji "RRRR-MM-DD-nazwa.md".
Tryb --biuro: projekty.txt ma sciezki repozytoriow (po jednej w linii, # to komentarz);
obok niego moze lezec zasoby.md, ktory program wypisuje na koncu.

Zadanie bez linii "Stan:" dostaje stan z werdyktow. Ostatni ruch to najpozniejsza
data z "## Przebieg" (RRRR-MM-DD albo slowami, np. "21 listopada 2026") i z werdyktow; gdy nie ma zadnej - dzien ostatniego commitu
pliku zadania (git). Zadanie stoi, gdy nie jest
zamkniete ani wstrzymane, a od ostatniego ruchu minelo ponad DNI_POSTOJU dni.
Program niczego nie zapisuje. Kazda wypisywana linia jest w ASCII.
"""
import argparse
import collections
import datetime
import json
import os
import re
import subprocess
import sys
import unicodedata

DNI_POSTOJU = 3
HORYZONT_TERMINOW = 30
PROG_ZADAN = 75

_BEZ_OGONKOW = str.maketrans({"ł": "l", "Ł": "L", "–": "-", "—": "-", "„": '"', "”": '"', "·": "|"})
_DATA = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")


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
    try:
        return datetime.date.fromisoformat(tekst)
    except ValueError:
        raise argparse.ArgumentTypeError(ascii(f"zla data '{tekst}', potrzebna RRRR-MM-DD")) from None


NIECZYTELNY = object()  # plik jest, ale nie da sie go odczytac (np. nie UTF-8)


def czytaj(sciezka):
    """Tresc pliku; None, gdy go nie ma; NIECZYTELNY, gdy jest, ale sie nie czyta."""
    try:
        with open(sciezka, encoding="utf-8-sig") as plik:
            return plik.read()
    except FileNotFoundError:
        return None
    except (OSError, UnicodeDecodeError):
        return NIECZYTELNY if os.path.exists(sciezka) else None


_MIESIACE = {"stycznia": 1, "lutego": 2, "marca": 3, "kwietnia": 4, "maja": 5, "czerwca": 6,
             "lipca": 7, "sierpnia": 8, "wrzesnia": 9, "pazdziernika": 10, "listopada": 11, "grudnia": 12}
_DATA_SLOWAMI = re.compile(r"\b(\d{1,2}) (" + "|".join(_MIESIACE) + r") (\d{4})\b")


def daty_w_tekscie(tekst):
    """Daty RRRR-MM-DD oraz zapisane slowami ("21 listopada 2026")."""
    wynik = [d for d in (jako_data(x) for x in _DATA.findall(tekst)) if d]
    for dzien, miesiac, rok in _DATA_SLOWAMI.findall(ascii(tekst).lower()):
        try:
            wynik.append(datetime.date(int(rok), _MIESIACE[miesiac], int(dzien)))
        except ValueError:
            pass
    return wynik


def jako_data(tekst):
    try:
        return datetime.date.fromisoformat(tekst)
    except ValueError:
        return None


def data_z_gita(plik):
    """Dzien ostatniego commitu, ktory zmienil plik; None bez gita albo bez historii."""
    try:
        wynik = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", os.path.basename(plik)],
            cwd=os.path.dirname(plik), capture_output=True, text=True, timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return jako_data(wynik.stdout.strip()) if wynik.returncode == 0 else None


# --- werdykty ---------------------------------------------------------------

def werdykty(katalog):
    """zadanie -> lista wynikow w kolejnosci czasu, plus dzien pierwszego i ostatniego."""
    tresc = czytaj(os.path.join(katalog, "werdykty.jsonl"))
    wynik = {}
    if not isinstance(tresc, str) or not tresc:
        return wynik
    wiersze = []
    for linia in tresc.splitlines():
        try:
            w = json.loads(linia)
            if (isinstance(w.get("zadanie"), str) and w["zadanie"] and isinstance(w.get("kiedy"), str)
                    and w.get("wynik") in ("przeszlo", "nie-przeszlo")):
                t = datetime.datetime.fromisoformat(w["kiedy"])
                t = t if t.tzinfo else t.replace(tzinfo=datetime.timezone.utc)
                wiersze.append((t, w["kiedy"][:10], w["zadanie"], w["wynik"]))
        except (ValueError, TypeError, AttributeError):
            continue
    wiersze.sort(key=lambda r: r[0])
    for _, dzien, zadanie, rezultat in wiersze:
        z = wynik.setdefault(zadanie, {"rundy": [], "pierwszy": jako_data(dzien), "ostatni": None})
        z["rundy"].append(rezultat)
        z["ostatni"] = jako_data(dzien)
    return wynik


# --- zadania ----------------------------------------------------------------

_STANY = {"otwarte", "w sprawdzeniu", "zamkniete", "wstrzymane"}


def zadania(katalog, dzis):
    sciezka = os.path.join(katalog, "zadania")
    werd = werdykty(katalog)
    lista = []
    nazwy = sorted(n for n in os.listdir(sciezka) if n.endswith(".md")) if os.path.isdir(sciezka) else []
    for plik in nazwy:
        nazwa = plik[:-3]
        tresc = czytaj(os.path.join(sciezka, plik))
        tresc = tresc if isinstance(tresc, str) else ""
        naglowek, _, przebieg = tresc.partition("\n## Przebieg")
        stan = None
        for linia in naglowek.splitlines():
            if linia.startswith("## "):
                break
            m = re.match(r"\s*Stan:\s*(.+?)\s*$", linia)
            if m:
                stan = ascii(m.group(1)).lower()
                break
        daty = [d for d in daty_w_tekscie(przebieg) if d <= dzis]
        w = werd.get(nazwa)
        if w and w["ostatni"]:
            daty.append(w["ostatni"])
        if not daty:
            z_gita = data_z_gita(os.path.join(sciezka, plik))
            if z_gita and z_gita <= dzis:
                daty.append(z_gita)
        ruch = max(daty) if daty else None
        rundy = w["rundy"] if w else []
        if stan is None:
            if not rundy:
                stan_opis, zamkniete = "bez werdyktu", False
            elif rundy[-1] == "przeszlo":
                stan_opis, zamkniete = "przeszlo (bez linii Stan)", True
            else:
                stan_opis, zamkniete = "w poprawkach (bez linii Stan)", False
        else:
            stan_opis = stan if stan in _STANY else f"{stan} (nieznany stan)"
            zamkniete = stan == "zamkniete"
        lista.append({
            "nazwa": nazwa, "stan": stan_opis, "zamkniete": zamkniete,
            "wstrzymane": stan == "wstrzymane", "rundy": rundy, "ruch": ruch,
        })
    bez_pliku = sorted(set(werd) - {z["nazwa"] for z in lista})
    return lista, bez_pliku, werd


def alarmy(lista, dzis):
    wynik = []
    for z in lista:
        if z["wstrzymane"]:
            wynik.append(f"{z['nazwa']}: wstrzymane - czeka na wlasciciela")
        elif not z["zamkniete"] and z["ruch"] and (dzis - z["ruch"]).days > DNI_POSTOJU:
            wynik.append(f"{z['nazwa']}: stoi od {(dzis - z['ruch']).days} dni (stan: {z['stan']})")
    return wynik


# --- terminy ----------------------------------------------------------------

def terminy(katalog, dzis):
    tresc = czytaj(os.path.join(katalog, "terminy.md"))
    if tresc is None or tresc is NIECZYTELNY:
        return tresc
    wynik = []
    for linia in tresc.splitlines():
        m = re.match(r"\s*[-*]\s*(\d{4}-\d{2}-\d{2})\s*(.*)$", linia)
        if not m or not jako_data(m.group(1)):
            continue
        reszta = ascii(m.group(2)).strip(" |:-")
        pola = [p.strip() for p in reszta.split("|")]
        # zrobione tylko jako osobne, ostatnie pole: "... · zrobione"
        zrobione = len(pola) >= 2 and pola[-1].lower().rstrip(" .") == "zrobione"
        wynik.append({"dzien": jako_data(m.group(1)), "opis": reszta, "zrobione": zrobione})
    wynik.sort(key=lambda t: t["dzien"])
    return wynik


def terminy_do_pokazania(lista, dzis):
    zalegle = [t for t in lista if t["dzien"] < dzis and not t["zrobione"]]
    bliskie = [t for t in lista if dzis <= t["dzien"] <= dzis + datetime.timedelta(days=HORYZONT_TERMINOW)
               and not t["zrobione"]]
    dalsze = [t for t in lista if t["dzien"] > dzis + datetime.timedelta(days=HORYZONT_TERMINOW)
              and not t["zrobione"]]
    return zalegle, bliskie, dalsze


def opis_terminu(t, dzis):
    roznica = (t["dzien"] - dzis).days
    kiedy = "DZIS" if roznica == 0 else (f"{-roznica} dni temu" if roznica < 0 else f"za {roznica} dni")
    return f"{t['dzien']} ({kiedy}) | {t['opis']}"


# --- przelaczniki i sesje ---------------------------------------------------

def przelaczniki(katalog):
    tresc = czytaj(os.path.join(katalog, "przelaczniki.md"))
    wynik = collections.OrderedDict()
    if tresc is NIECZYTELNY:
        return NIECZYTELNY
    if not tresc:
        return wynik
    for linia in tresc.splitlines():
        m = re.match(r"\s*[-*]\s*([\w-]+)\s*:\s*(.+?)\s*$", linia)
        if not m:
            continue
        stan = ascii(m.group(2)).lower()
        od = _DATA.search(stan)
        if not stan.startswith("wlaczone"):
            wynik[ascii(m.group(1))] = None
        elif od and jako_data(od.group(1)):
            wynik[ascii(m.group(1))] = jako_data(od.group(1))
        else:
            wynik[ascii(m.group(1))] = "bez daty"
    return wynik


def ostatnia_zmiana(przel):
    daty = [(d, n) for n, d in przel.items() if isinstance(d, datetime.date)]
    return max(daty) if daty else None


def sesje(katalog, dzis):
    sciezka = os.path.join(katalog, "sesje")
    if not os.path.isdir(sciezka):
        return None
    pliki = sorted(n for n in os.listdir(sciezka) if n.endswith(".md"))
    z_data = [(d, n) for n in pliki if (d := jako_data(n[:10])) and d <= dzis]
    ostatnie = [n for d, n in z_data if (dzis - d).days < 7]
    return len(pliki), len(ostatnie), (max(z_data)[1] if z_data else None)


# --- wypisywanie ------------------------------------------------------------

def projekt(repo, dzis, krotko=False):
    katalog = os.path.join(repo, "prowadzenie")
    nazwa = os.path.basename(os.path.abspath(repo).rstrip("\\/")) or repo
    if not os.path.isdir(katalog):
        pisz(f"== {nazwa}: nie ma katalogu prowadzenie/ w {repo}")
        return 1
    pisz(f"== {nazwa}   (stan na {dzis})")

    lista, bez_pliku, werd = zadania(katalog, dzis)
    term = terminy(katalog, dzis)
    pisz("Terminy:")
    if term is None:
        pisz("  brak pliku terminy.md")
    elif term is NIECZYTELNY:
        pisz("  terminy.md jest, ale nie da sie go odczytac (czy to UTF-8?)")
    else:
        zalegle, bliskie, dalsze = terminy_do_pokazania(term, dzis)
        for t in zalegle:
            pisz("  ZALEGLY:", opis_terminu(t, dzis))
        for t in bliskie:
            pisz("  " + opis_terminu(t, dzis))
        if not zalegle and not bliskie:
            pisz(f"  nic zaleglego ani w ciagu {HORYZONT_TERMINOW} dni")
        if dalsze:
            pisz(f"  dalej: {len(dalsze)} (najblizszy {opis_terminu(dalsze[0], dzis)})")

    alarm = alarmy(lista, dzis)
    pisz("Alarmy:")
    for a in alarm:
        pisz("  " + a)
    if not alarm:
        pisz("  brak")

    przel = przelaczniki(katalog)
    if przel is NIECZYTELNY:
        pisz("Przelaczniki: przelaczniki.md jest, ale nie da sie go odczytac (czy to UTF-8?)")
    elif przel:
        pisz("Przelaczniki:", "; ".join(
            f"{n} od {d}" if isinstance(d, datetime.date)
            else (f"{n} WLACZONE BEZ DATY (dopisz 'od RRRR-MM-DD')" if d else f"{n} wylaczone")
            for n, d in przel.items()))
        zmiana = ostatnia_zmiana(przel)
        if zmiana:
            od_zmiany = sum(1 for w in werd.values() if w["pierwszy"] and w["pierwszy"] >= zmiana[0])
            pisz(f"  Od ostatniej zmiany ({zmiana[1]}, {zmiana[0]}): {od_zmiany} zadan z werdyktem;"
                 f" nastepny przelacznik po ok. {PROG_ZADAN}.")
    else:
        pisz("Przelaczniki: brak pliku przelaczniki.md (wszystkie wylaczone)")

    if krotko:
        otwarte = sum(1 for z in lista if not z["zamkniete"])
        pisz(f"Zadania: {len(lista)}, niezamkniete: {otwarte}")
        return 0

    s = sesje(katalog, dzis)
    if s is None:
        pisz("Sesje: brak katalogu sesje/")
    else:
        pisz(f"Sesje: {s[0]} notatek, w ostatnich 7 dniach {s[1]}; ostatnia: {s[2] or '-'}")

    pisz("Zadania (stan | rundy: + przeszlo, - nie przeszlo | ostatni ruch):")
    if not lista:
        pisz("  brak plikow w zadania/")
    for z in sorted(lista, key=lambda z: (z["zamkniete"], z["ruch"] or datetime.date.min), reverse=False):
        znaki = " ".join("+" if r == "przeszlo" else "-" for r in z["rundy"]) or "."
        pisz(f"  {z['nazwa'][:38]:<38} {z['stan'][:30]:<30} {znaki:<16} {z['ruch'] or '?'}")
    if bez_pliku:
        pisz(f"Werdykty bez pliku zadania ({len(bez_pliku)}):", ", ".join(bez_pliku))
    return 0


def biuro(plik, dzis):
    tresc = czytaj(plik)
    if not isinstance(tresc, str):
        pisz("Nie da sie przeczytac", plik)
        return 1
    sciezki = [l.strip() for l in tresc.splitlines() if l.strip() and not l.strip().startswith("#")]
    if not sciezki:
        pisz("Lista projektow jest pusta:", plik)
        return 1
    for repo in sciezki:
        projekt(os.path.expanduser(repo), dzis, krotko=True)
        pisz()
    zasoby = czytaj(os.path.join(os.path.dirname(os.path.abspath(plik)), "zasoby.md"))
    if isinstance(zasoby, str) and zasoby:
        pisz("== Zasoby wspolne (zasoby.md)")
        for linia in zasoby.splitlines():
            pisz("  " + linia)
    return 0


def main(argv=None):
    parser = Parser(prog="stan.py", description="Stan prowadzenia wyliczony z plikow.")
    parser.add_argument("repo", nargs="?", default=".")
    parser.add_argument("--dzis", type=data, default=datetime.date.today())
    parser.add_argument("--biuro", default=None, help="plik z lista sciezek repozytoriow")
    args = parser.parse_args(argv)
    if args.biuro:
        return biuro(args.biuro, args.dzis)
    return projekt(args.repo, args.dzis)


if __name__ == "__main__":
    sys.exit(main())
