# Zlecenie dla pomocnika

Pomocnik (wykonawca, agent od szukania, generator pomysłów) zaczyna od zera. Nie widzi rozmowy, przeczytanych plików ani ustaleń z właścicielem. Wie tylko to, co stoi w zleceniu i co sam znajdzie w repozytorium. Czego w zleceniu nie ma, tego dla niego nie ma.

Kiedy obowiązuje: zawsze (od 2026-11-28, bez przełącznika — decyzja właściciela), dla każdego pomocnika, który nie ocenia: wykonawcy, agenta od przeszukiwania i zbierania, generatorów pomysłów w trybie „szukanie”. Krytyk z trybu „szukanie” ocenia, więc dostaje tylko to, co wymienia krok 7 w `references/szukanie.md`.

Ten wzór nie dotyczy nikogo, kto ocenia: sprawdzającego, agenta od kryteriów (przełącznik `kryteria`), sprawdzającego dowody porządków ani sprawdzającego w kalibracji. Ich zlecenia są celowo ubogie (punkt „3. Sprawdzenie” w `SKILL.md`): plik zadania, zakres, sposób uruchamiania testów i nic więcej — oceniający, który dostał wnioski autora, zwykle je potwierdza.

## Wzór

```markdown
Cel: <co ma być prawdą po zakończeniu i komu to służy — jedno–dwa zdania>

Koniec poznasz po: <sprawdzian do uruchomienia albo plik zadania z kryteriami, ze ścieżką>

Granice:
- wolno zmieniać: <pliki, katalogi> / niczego nie zmieniaj, tylko czytaj
- nie ruszaj: <pliki, gałęzie, usługi>; nic nie wysyłaj poza repozytorium
- już sprawdzone i wykluczone: <co i z jakim wynikiem, żeby nie szukał drugi raz>

Czego sam nie znajdziesz: <decyzje właściciela, pułapki z pamięci projektu, plik-wzorzec do naśladowania, mylące miejsca>

Ile to warte: <„szybkie rozpoznanie, kilka plików” / „dokładnie, do skutku”>.
Jeżeli zadanie wygląda na niewykonalne, kryteria sobie przeczą albo sprawdzian jest błędny — zatrzymaj się i napisz to. Nie obchodź sprawdzianu i nie zmieniaj testów ani kryteriów, żeby przeszły.

Oddaj: <kształt odpowiedzi i jej długość>. Do każdego twierdzenia dowód: polecenie i wynik albo plik:linia. Na końcu lista: czego nie zrobiłeś i czego nie sprawdziłeś. Obszerny wynik zapisz do <ścieżka> i podaj tylko ścieżkę ze streszczeniem.
```

## Jak go wypełniać

- **Pisz wycinek, nie wszystko.** Im więcej wymagań w jednym zleceniu, tym słabiej pomocnik trzyma każde z nich (obserwacja praktyków, nie pomiar). Zasady projektu, których to zadanie nie dotyka, pomiń; te, których dotyka, powtórz wprost — pomocnik nie zna ustaleń z rozmowy.
- **Odsyłaj do plików zamiast przepisywać.** Gdy kryteria są w pliku zadania, podaj ścieżkę. Im więcej wiedzy leży w repozytorium, tym krótsze zlecenie.
- **Nie podawaj swojej hipotezy jako faktu.** To ta sama ostrożność, którą skill stosuje wobec sprawdzającego: napisz, co wiadomo i skąd, a wniosek zostaw pomocnikowi.
- **Odpowiedź pomocnika to twierdzenia, nie dowód.** Zanim oprzesz na niej decyzję albo powtórzysz ją właścicielowi jako fakt, sprawdź to, co dla decyzji kluczowe. Praca wykonawcy przechodzi przez sprawdzającego jak każda inna.
- **Jeden piszący naraz.** Dwóch pomocników nie zmienia tych samych plików. Równolegle wolno czytać i szukać; pisze jeden. Wyjątek: równolegli wykonawcy w częściach naprawdę niezależnych (inne pliki, żadna nie potrzebuje wyniku drugiej), gdy właściciel o to prosił (zob. `references/koszty.md`).
- **Zlecenie dla wykonawcy**: „Koniec poznasz po” to ścieżka do pliku zadania; w „Granicach” napisz, że pracuje w głównej kopii projektu i nie robi commitów, a przy równoległych wykonawcach — pełną ścieżkę jego osobnej kopii roboczej i nazwę jej gałęzi (zob. `references/wykonawca-praca.md`); w „Czego sam nie znajdziesz” podaj pliki, od których zacząć, i sposób uruchamiania testów.

## Skąd ten wzór

Cel, format wyniku, wskazówki co do źródeł i wyraźne granice to cztery składniki, które Anthropic podaje jako obowiązkowe (bez nich pomocnicy dublowali pracę albo zostawiali luki). „Już sprawdzone i wykluczone” to wniosek z tej obserwacji, nie cytat. Wyjście awaryjne pochodzi z poradnika Anthropic. Badania METR pokazały, że samo „nie oszukuj” prawie nie zmniejszało obchodzenia sprawdzianu; METR zaleca zamykać furtki w samym sprawdzianie (to zalecenie, nie pomiar). Wynik, że dozwolona droga odwrotu zmniejsza obchodzenie, pochodzi z innego badania, znanego tu tylko ze streszczenia, i nie u każdego modelu działał — dlatego to zdanie w zleceniu jest dodatkiem, a nie zastępuje sprawdzającego. Nie znaleziono badania, które sprawdziłoby taki wzór doświadczalnie. Źródła i zastrzeżenia: raport z badania u autora skilla (poza wtyczką).
