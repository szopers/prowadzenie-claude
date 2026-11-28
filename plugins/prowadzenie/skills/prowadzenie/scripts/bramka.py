#!/usr/bin/env python3
"""Bramka skilla „prowadzenie”: stan projektu na starcie sesji i pilnowanie sprawdzenia.

Polecenia:
  stan     — (reguła SessionStart) wypisuje stan projektu i koniec dziennika jako kontekst sesji
  stop     — (reguła Stop) wstrzymuje zakończenie pracy, gdy pilnowane pliki zmieniły się
             bardziej niż próg, a nie ma werdyktu sprawdzającego dla obecnego stanu
  werdykt  — zapisuje werdykt dla obecnego stanu plików (wywołuje go sprawdzający)
  odcisk   — pokazuje obecny stan względem ostatniego werdyktu (diagnostyka)

Wszystko trzyma się w katalogu `prowadzenie/` w korzeniu repozytorium. Projekt bez tego
katalogu jest dla bramki przezroczysty. Plik `prowadzenie/WYLACZ` wyłącza regułę Stop.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

DOMYSLNE = {"pilnowane": ["src", "tests"], "prog_linii": 20}
WYNIKI = ("przeszlo", "nie-przeszlo", "start")


def git(korzen: Path, *args: str, env: dict | None = None) -> str:
    wynik = subprocess.run(
        ["git", "-C", str(korzen), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )
    if wynik.returncode != 0:
        raise RuntimeError(wynik.stderr.strip() or f"git {' '.join(args)}: kod {wynik.returncode}")
    return wynik.stdout.strip()


def korzen_repo() -> Path | None:
    start = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    try:
        return Path(git(start, "rev-parse", "--show-toplevel"))
    except (RuntimeError, OSError):
        return None


def ustawienia(katalog: Path) -> dict:
    wynik = dict(DOMYSLNE)
    plik = katalog / "ustawienia.json"
    if plik.exists():
        try:
            wynik.update(json.loads(plik.read_text(encoding="utf-8")))
        except (ValueError, OSError):
            pass
    return wynik


def odcisk(korzen: Path, pilnowane: list[str]) -> str:
    """Drzewo gita: HEAD plus obecna zawartość pilnowanych ścieżek (także niezapisane zmiany).

    Liczone na tymczasowym indeksie, więc nie rusza prawdziwego indeksu ani plików.
    """
    istniejace = [p for p in pilnowane if (korzen / p).exists()]
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))
        try:
            git(korzen, "read-tree", "HEAD", env=env)
        except RuntimeError:
            pass  # repozytorium bez pierwszego commita
        if istniejace:
            git(korzen, "add", "-A", "--", *istniejace, env=env)
        return git(korzen, "write-tree", env=env)


def zmienione_linie(korzen: Path, stare: str, nowe: str, pilnowane: list[str]) -> int | None:
    """Suma dodanych i usuniętych linii w pilnowanych ścieżkach; None, gdy nie da się policzyć."""
    if stare == nowe:
        return 0
    try:
        tekst = git(korzen, "diff", "--numstat", stare, nowe, "--", *pilnowane)
    except RuntimeError:
        return None  # stare drzewo usunięte przez sprzątanie gita
    suma = 0
    for linia in tekst.splitlines():
        pola = linia.split("\t")
        if len(pola) < 3:
            continue
        for pole in pola[:2]:
            suma += int(pole) if pole.isdigit() else 50  # plik binarny liczymy jak dużą zmianę
    return suma


def werdykty(katalog: Path) -> list[dict]:
    plik = katalog / "werdykty.jsonl"
    if not plik.exists():
        return []
    wynik = []
    for linia in plik.read_text(encoding="utf-8").splitlines():
        try:
            wynik.append(json.loads(linia))
        except ValueError:
            continue
    return wynik


def dopisz(plik: Path, tekst: str) -> None:
    plik.parent.mkdir(parents=True, exist_ok=True)
    with plik.open("a", encoding="utf-8", newline="\n") as f:
        f.write(tekst)


def zapisz_werdykt(katalog: Path, drzewo: str, wynik: str, zadanie: str, uwagi: str) -> dict:
    wpis = {
        "kiedy": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "wynik": wynik,
        "zadanie": zadanie,
        "drzewo": drzewo,
        "uwagi": uwagi,
    }
    dopisz(katalog / "werdykty.jsonl", json.dumps(wpis, ensure_ascii=False) + "\n")
    return wpis


def cmd_stan(korzen: Path, katalog: Path) -> int:
    czesci = []
    stan = katalog / "STAN.md"
    if stan.exists():
        czesci.append("## prowadzenie/STAN.md\n" + stan.read_text(encoding="utf-8").strip())
    dziennik = katalog / "DZIENNIK.md"
    if dziennik.exists():
        ogon = dziennik.read_text(encoding="utf-8").strip().splitlines()[-15:]
        czesci.append("## prowadzenie/DZIENNIK.md (ostatnie wpisy)\n" + "\n".join(ogon))
    if (katalog / "WYLACZ").exists():
        czesci.append("Uwaga: plik prowadzenie/WYLACZ istnieje — bramka sprawdzenia jest wyłączona.")
    if not czesci:
        return 0
    tekst = (
        "Projekt jest prowadzony skillem „prowadzenie”. Stan z poprzednich sesji:\n\n"
        + "\n\n".join(czesci)
    )
    print(
        json.dumps(
            {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": tekst}},
            ensure_ascii=False,
        )
    )
    return 0


def cmd_stop(korzen: Path, katalog: Path) -> int:
    try:
        wejscie = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        wejscie = {}
    if wejscie.get("stop_hook_active") or (katalog / "WYLACZ").exists():
        return 0
    ust = ustawienia(katalog)
    drzewo = odcisk(korzen, ust["pilnowane"])
    wpisy = werdykty(katalog)
    if not wpisy:
        zapisz_werdykt(katalog, drzewo, "start", "", "punkt odniesienia założony przez bramkę")
        return 0
    ostatni = wpisy[-1]
    powod = None
    if ostatni["wynik"] == "nie-przeszlo" and ostatni["drzewo"] == drzewo:
        powod = (
            f"Sprawdzający odrzucił ten stan plików (zadanie: {ostatni.get('zadanie') or '?'}). "
            "Popraw ustalenia i oddaj do ponownego sprawdzenia albo powiedz właścicielowi wprost, "
            "co zostaje niepoprawione i dlaczego."
        )
    else:
        zaliczone = [w for w in wpisy if w["wynik"] in ("przeszlo", "start")]
        if zaliczone and zaliczone[-1]["drzewo"] != drzewo:
            linie = zmienione_linie(korzen, zaliczone[-1]["drzewo"], drzewo, ust["pilnowane"])
            if linie is None or linie > ust["prog_linii"]:
                ile = "nie da się policzyć" if linie is None else f"{linie} linii"
                powod = (
                    f"Pilnowane pliki ({', '.join(ust['pilnowane'])}) zmieniły się od ostatniego "
                    f"sprawdzenia ({ile}, próg {ust['prog_linii']}), a nie ma werdyktu "
                    "sprawdzającego dla obecnego stanu. Oddaj zmianę sprawdzającemu według skilla "
                    "„prowadzenie” (tryb praca). Jeżeli to nie jest praca do sprawdzenia, powiedz "
                    "to właścicielowi jednym zdaniem i zakończ."
                )
    if powod:
        print(json.dumps({"decision": "block", "reason": powod}, ensure_ascii=False))
    return 0


def cmd_werdykt(korzen: Path, katalog: Path, args: argparse.Namespace) -> int:
    drzewo = odcisk(korzen, ustawienia(katalog)["pilnowane"])
    wpis = zapisz_werdykt(katalog, drzewo, args.wynik, args.zadanie, args.uwagi)
    if args.wynik != "start":
        slowo = "PRZESZŁO" if args.wynik == "przeszlo" else "NIE PRZESZŁO"
        dopisz(
            katalog / "DZIENNIK.md",
            f"- {wpis['kiedy'][:16].replace('T', ' ')} — sprawdzenie „{args.zadanie}”: {slowo}."
            + (f" {args.uwagi}" if args.uwagi else "")
            + "\n",
        )
    print(f"Zapisano werdykt „{args.wynik}” dla stanu {drzewo[:12]}.")
    return 0


def cmd_odcisk(korzen: Path, katalog: Path) -> int:
    ust = ustawienia(katalog)
    drzewo = odcisk(korzen, ust["pilnowane"])
    wpisy = werdykty(katalog)
    print(f"obecny stan: {drzewo[:12]}; pilnowane: {', '.join(ust['pilnowane'])}; próg: {ust['prog_linii']}")
    if wpisy:
        o = wpisy[-1]
        linie = zmienione_linie(korzen, o["drzewo"], drzewo, ust["pilnowane"])
        print(f"ostatni werdykt: {o['wynik']} ({o['kiedy']}), zmienione linie od niego: {linie}")
    else:
        print("brak werdyktów")
    return 0


def main() -> int:
    for strumien in (sys.stdout, sys.stderr):
        try:
            strumien.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    sub = parser.add_subparsers(dest="polecenie", required=True)
    sub.add_parser("stan")
    sub.add_parser("stop")
    sub.add_parser("odcisk")
    w = sub.add_parser("werdykt")
    w.add_argument("--wynik", required=True, choices=WYNIKI)
    w.add_argument("--zadanie", default="")
    w.add_argument("--uwagi", default="")
    args = parser.parse_args()

    reguly = args.polecenie in ("stan", "stop")
    korzen = korzen_repo()
    if korzen is None:
        if reguly:
            return 0  # poza repozytorium reguły milczą
        print("To nie jest repozytorium gita.", file=sys.stderr)
        return 1
    katalog = korzen / "prowadzenie"
    if not katalog.is_dir():
        if reguly:
            return 0
        print("Brak katalogu prowadzenie/ — najpierw tryb „start” skilla.", file=sys.stderr)
        return 1
    try:
        if args.polecenie == "stan":
            return cmd_stan(korzen, katalog)
        if args.polecenie == "stop":
            return cmd_stop(korzen, katalog)
        if args.polecenie == "werdykt":
            return cmd_werdykt(korzen, katalog, args)
        return cmd_odcisk(korzen, katalog)
    except RuntimeError as blad:
        if reguly:
            return 0  # błąd bramki nie może blokować pracy
        print(f"Błąd: {blad}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
