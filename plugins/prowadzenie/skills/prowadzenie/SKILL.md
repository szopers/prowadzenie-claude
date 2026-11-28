---
name: prowadzenie
description: Prowadzi pracę w projekcie metodą długodziałającego agenta — mierzalny cel z kryteriami odbioru, pętla „wykonaj → niezależny sprawdzający w osobnym kontekście → popraw”, praca samodzielna tam, gdzie da się cofnąć, dziennik, notatki z sesji i stan projektu trwalsze niż sesja, pamięć na dwóch piętrach (brudnopis w biegu, pamięć stała po sprawdzeniu), okresowe porządki w pamięci („śnienie”), także nocą z harmonogramu, terminy i alarmy, miara, czy to pomaga, oraz reguły włączane przełącznikami po jednej. Użyj tego skilla zawsze, gdy użytkownik mówi „prowadź projekt”, „uruchom prowadzenie”, „załóż prowadzenie”, „praca ze sprawdzającym”, „porządki w pamięci”, „raport poranny”, „nocny przebieg”, „miara prowadzenia”, „terminy”, „kalibracja sprawdzającego”, „biuro”, „stan projektów”, „szukaj nieszablonowo”, „przegląd reguł”, „koszt prowadzenia”, gdy w repozytorium istnieje katalog `prowadzenie/` i zaczyna się zadanie większe niż drobna poprawka, a także gdy reguła Stop zgłasza brak werdyktu sprawdzającego.
---

# Prowadzenie projektu

Ten skill zamienia pojedyncze sesje w ciągłą, sprawdzaną pracę nad projektem. Stoi na sześciu obserwacjach:

- **Autor źle ocenia własną pracę w tym samym kontekście, w którym ją wykonał.** Zna swoje intencje i przez nie czyta kod. Dlatego każdy kawałek pracy ocenia osobny sprawdzający, który widzi tylko pliki i kryteria.
- **„Gotowe” musi być mierzalne.** Pętla z poprawkami ma sens tylko wtedy, gdy wiadomo, po czym poznać koniec. Kryteria odbioru spisuje się przed pracą.
- **Stan musi przeżyć sesję.** Sesja może się urwać w każdej chwili (awaria, limit, zamknięcie). To, co ważne, trafia do plików w repozytorium na bieżąco, nie na końcu.
- **Pamięć pisana w biegu zawiera błędy, które same nie znikną.** Dlatego w biegu nowe lekcje trafiają do brudnopisu, a do pamięci stałej przenosi je dopiero osobny, spokojny przegląd, który sprawdza każdą w źródle.
- **Zmianę w sposobie pracy trzeba zmierzyć.** Inaczej nie wiadomo, czy pomogła. Miarą jest odsetek zadań, które przechodzą sprawdzenie za pierwszym razem. Dwie zmiany wprowadzone naraz mieszają się w mierze, dlatego reguły, które mogą ją zmienić, włącza się po jednej (zob. „Przełączniki”).
- **Każde pytanie do właściciela zatrzymuje pracę do jego powrotu.** Dlatego to, co da się tanio cofnąć, robisz sam i zapisujesz, a właściciela pytasz o to, czego cofnąć się nie da (zob. „Samodzielność”).

Zasady projektu z jego `CLAUDE.md` mają pierwszeństwo przed tym skillem. Jeżeli projekt każe czekać na „ok” przed zmianą architektury, pytać o wybory z konsekwencjami albo pisać po polsku — tak zostaje.

## Pliki

Wszystko leży w katalogu `prowadzenie/` w korzeniu repozytorium:

| Plik | Do czego |
|---|---|
| `STAN.md` | Gdzie jesteśmy: cel na teraz i następne kroki w kolejności właściciela, co czeka na decyzję właściciela, decyzje podjęte bez właściciela (zob. „Samodzielność”), usterki do poprawy (zob. „4. Poprawki i koniec”), uwagi. Krótki; przepisuj go, gdy się zmienia. Listy zadań nie przepisuj tu ręcznie — daje ją `scripts/stan.py`. Reguła startu sesji wczytuje go automatycznie. |
| `DZIENNIK.md` | Co się wydarzyło, po jednej linii z datą. Tylko dopisuj na końcu — to zapis zdarzeń, nie notatnik. |
| `zadania/<nazwa>.md` | Jedno zadanie: stan, cel, kryteria odbioru, zakres, przebieg rund sprawdzenia. |
| `sesje/<data>-<nazwa>.md` | Notatka z jednej sesji: co zrobiono, co powiedziano właścicielowi, co zostało otwarte. Jeden plik na sesję, po zapisaniu się go nie zmienia. |
| `brudnopis.md` | Nowe lekcje zapisane w trakcie pracy, jeszcze niesprawdzone. W trakcie pracy tylko dopisuj; wpisy usuwają z niego wyłącznie wprowadzone porządki. |
| `pamiec/` | Pamięć stała: wiedza o projekcie przydatna w przyszłych sesjach, sprawdzona w źródle. Układ plików wybierasz sam. Zmienia się ją przez porządki. |
| `terminy.md` | Daty, które czegoś wymagają: kiedy, co, co trzeba zrobić. |
| `przelaczniki.md` | Które reguły z przełącznikiem są włączone i od kiedy. |
| `kalibracja.md` | Wyniki sprawdzania sprawdzającego (zob. „Kalibracja”). |
| `szukanie-<data>-<nazwa>.md` | Zapis jednego szukania rozwiązań nieoczywistych: problem, kandydaci, próby, wybór właściciela albo — w szukaniu samodzielnym — sesji prowadzącej (zob. „Tryb „szukanie””). |
| `porzadki-<data>.md` | Propozycje z porządków. Poza nocnym przebiegiem czekają na zgodę właściciela i po wprowadzeniu są usuwane; w nocnym przebiegu zostają w repozytorium jako zapis porządków. |
| `raport-poranny.md` | Ostatni raport dla właściciela (nadpisywany). |
| `werdykty.jsonl`, `ustawienia.json` | Dane bramki (pisze je skrypt). Nie edytuj ręcznie `werdykty.jsonl`. |
| `WYLACZ` | Pusty plik, którym właściciel wyłącza bramkę sprawdzenia. Nie twórz go sam. |

### Brudnopis i pamięć stała

W trakcie pracy nową lekcję zapisuj do `prowadzenie/brudnopis.md`, nie do `pamiec/`. Jeden wpis:

```markdown
- <data> · <zadanie albo „bez zadania”> · <lekcja jednym–dwoma zdaniami> (skąd: <plik, polecenie, commit albo ustalenie sprawdzającego>)
```

Zapisuj to, co uogólnia się poza bieżące zadanie: pułapki projektu, powody decyzji, sprawdzone sposoby, rzeczy, które okazały się nieprawdą. Nie zapisuj kroków taktycznych ani tego, co widać w kodzie i historii gita. Lepsza jest lekcja ogólna („liczbę do kryterium licz innym narzędziem niż to, które kryterium sprawdza”) niż opis jednego zdarzenia („w zadaniu X wyszło 183 zamiast 189”). Jeżeli projekt ma już własny dziennik decyzji albo dokumentację, nie dubluj ich: odsyłaj.

Brudnopis czytaj razem z pamięcią, ale traktuj go jako niesprawdzony: gdy decyzja ma się oprzeć na wpisie z brudnopisu, najpierw sprawdź go w źródle.

`pamiec/` zmieniają porządki, po zgodzie właściciela. W trakcie pracy wolno w niej poprawić tylko oczywistą literówkę albo martwy odnośnik. Przy każdym fakcie w pamięci stoi, skąd jest i z kiedy — przegląd pamięci to sprawdza.

### Notatka z sesji

Przed zakończeniem sesji, w której coś w projekcie się zmieniło albo właściciel coś postanowił, zapisz `prowadzenie/sesje/<RRRR-MM-DD>-<krótka-nazwa>.md`, 5–15 linii:

```markdown
# <data> · <krótka nazwa>
Zrobione: <co, z odnośnikiem do zadania albo commitu>
Powiedziane właścicielowi jako fakt: <twierdzenie> — sprawdzone przez <sprawdzającego / test / polecenie> albo „niesprawdzone”
Decyzje właściciela: <cytat i data>
Porzucone: <co i dlaczego>
Otwarte: <co zostaje na następną sesję>
```

Jeden plik na sesję, więc gałęzie z różnych sesji nie kłócą się przy scalaniu. Pełnego zapisu rozmowy nie przenoś do repozytorium: zawiera treść plików, wyniki narzędzi i dane, których projekt zabrania trzymać w gicie, a w repozytorium widzą go wszyscy, którzy mają do niego dostęp. Notatka podlega tym samym zakazom co reszta `prowadzenie/`. Drobna zmiana bez decyzji właściciela notatki nie wymaga.

Nie zapisuj w `prowadzenie/` sekretów ani danych, których projekt zabrania trzymać w repozytorium.

### Terminy

`prowadzenie/terminy.md` ma po jednym terminie w linii:

```markdown
- <RRRR-MM-DD> · <co się wtedy dzieje> · <co trzeba zrobić, kto albo które zadanie>
```

Gdy rzecz jest zrobiona, dopisz na końcu linii ` · zrobione`. Każdą datę, która czegoś wymaga — termin decyzji, dzień zamrożenia, ocena, wygaśnięcie zgody, zmiana przepisu — wpisz tu w chwili, gdy się o niej dowiesz, także gdy stoi już w `STAN.md` albo w planie projektu. Terminy pokazuje `scripts/stan.py` i raport poranny.

## Klucze i sekrety

- Agent — autor, wykonawca, sprawdzający, przebieg nocny — nie czyta plików z sekretami (`.env`, pliki kluczy, eksporty haseł). Gdy zadanie potrzebuje klucza, używa go program projektu, który sam czyta `.env`; agent go nie wypisuje, nie przepisuje i nie przekazuje dalej.
- W trybie „start” zaproponuj dopisanie do `.claude/settings.json` projektu reguł, które odmawiają odczytu tych plików:
  ```json
  {"permissions": {"deny": ["Read(./.env)", "Read(./.env.*)", "Read(./**/.env)", "Read(./**/*.pem)", "Read(./**/*.key)"]}}
  ```
  Powiedz właścicielowi wprost, że to utrudnia, a nie zamyka: polecenie powłoki nadal może taki plik przeczytać, więc reguła z punktu wyżej zostaje.
- W chmurze klucz do usługi zapisuje się w ustawieniach środowiska jako sekret sieciowy: dokłada go pośrednik sieciowy, a sesja nigdy go nie widzi. Nie proś o wklejenie klucza do rozmowy.

## Samodzielność — co robisz bez pytania

Właściciel chce, żeby praca szła bez jego udziału wszędzie tam, gdzie błąd da się tanio cofnąć (zgoda z 2026-11-27). Nie pytaj więc o to, na co ta sekcja pozwala — rób to i zdawaj sprawę.

**Bez pytania:**

- commit i wysłanie zmian na gałąź roboczą; otwarcie PR z opisem, gdy projekt pracuje przez PR;
- kolejna runda sprawdzenia, dopóki pętla robi postęp (zob. „4. Poprawki i koniec”);
- poprawki ustaleń sprawdzającego w zakresie zadania, istotnych i drobnych (zob. „4. Poprawki i koniec”);
- następne zadanie z planu, także wznowienie zadania stojącego (zob. „5. Następne zadanie”);
- decyzja odwracalna (niżej).

**Zawsze czeka na właściciela:**

- scalenie do gałęzi głównej i wszystko, co wydaje zmianę na serwer albo klientom;
- wydatki, zmiana kosztu, nowe zasoby w chmurze;
- nowe źródło danych, dane osobowe, zgody i licencje;
- wysłanie czegokolwiek poza repozytorium (mail, komentarz, wiadomość, formularz);
- usunięcie danych spoza repozytorium (baza, pliki poza gitem), cudzych gałęzi albo plików, których nie da się odzyskać z historii gita (wyjątek: nadpisanie starej gałęzi porządków opisane w „Nocny przebieg”);
- osłabienie kryteriów odbioru albo odstępstwo od nich po rozpoczęciu pracy;
- to, co ten skill w innych miejscach zostawia właścicielowi: włączenie przełącznika, wprowadzenie porządków do `pamiec/` poza nocnym przebiegiem, przeniesienie lekcji do `biuro/lekcje.md`, zmiana `sprawdzajacy.md`, reguły w `.claude/settings.json`, plik `WYLACZ`;
- to, co projekt w `CLAUDE.md` każe uzgadniać — jego zasady wygrywają z tym skillem (np. „zatrzymuj się po każdej fazie” znaczy: po fazie stop, w obrębie fazy pracujesz dalej).

### Decyzja odwracalna

Gdy zadanie staje przed wyborem, sprawdź, czy wybór da się cofnąć w jednej sesji, bez utraty danych i bez skutków poza repozytorium — na przykład próg, wariant pomiaru, nazwa, kolejność kroków, układ ekranu, który jeszcze nie wyszedł do ludzi. Wybór, który dotyka czegokolwiek z listy „Zawsze czeka na właściciela” (np. zmiana progu już wpisanego do kryterium odbioru), nie jest odwracalny w tym sensie, choćby git go cofał. Jeżeli wybór jest odwracalny, wybierz to, co byś rekomendował, i działaj. Zapisz to w „Przebiegu” zadania oraz jedną linią w `STAN.md`, w części „Decyzje podjęte bez właściciela”: data, co wybrałeś, dlaczego, druga możliwość, jak cofnąć. Linia znika ze `STAN.md` dopiero wtedy, gdy właściciel ją potwierdzi albo zmieni (wtedy wracasz do jego wyboru); w „Przebiegu” zostaje.

Jeżeli wyboru nie da się tanio cofnąć albo nie masz pewności, to decyzja właściciela: zapisz ją w `STAN.md` z rekomendacją, ustaw w pliku zadania `Stan: wstrzymane` (wtedy `stan.py` pokazuje je jako czekające na właściciela, a nie stojące) i weź inne zadanie, zamiast czekać.

Gdy w `DZIENNIK.md` projektu nie ma jeszcze linii o tych zasadach, dopisz: „<data>: zasady samodzielności obowiązują od 2026-11-27” (w nocnym przebiegu nie — dopisze ją najbliższa sesja dzienna). Te zasady zmieniają miarę: średnią rund i liczbę zadań bez przejścia wprost (limit 6 rund zamiast 3), a odsetek za pierwszym razem pośrednio (decyzje bez właściciela przed pierwszym sprawdzeniem, inne zadania, więcej zadań w jednej sesji). Właściciel wprowadził je razem, jedną decyzją, więc działają bez przełącznika; dzień 2026-11-27 jest dla miary granicą (zob. „Miara”).

## Tryb „start” — założenie prowadzenia w projekcie

Gdy katalogu `prowadzenie/` nie ma, a użytkownik chce prowadzić projekt:

1. Przeczytaj `CLAUDE.md`, README, dziennik decyzji i ostatnie commity, żeby wiedzieć, jak projekt pracuje i jak uruchamia testy.
2. Utwórz `prowadzenie/` z plikami `STAN.md`, `DZIENNIK.md` (pierwszy wpis: założenie), `brudnopis.md` (pusty, z jednym zdaniem, do czego służy), `terminy.md`, `przelaczniki.md` (wszystkie przełączniki wyłączone, `porzadki` włączone od dziś), katalogami `zadania/`, `sesje/` i `pamiec/` oraz `ustawienia.json`:
   ```json
   {"pilnowane": ["src", "tests"], "prog_linii": 20}
   ```
   `pilnowane` to katalogi, których zmiana wymaga sprawdzenia; dobierz je do projektu (kod, reguły, szablony — nie dokumenty robocze). `prog_linii` to rozmiar zmiany, poniżej którego bramka nie reaguje.
3. Zapisz punkt odniesienia bramki:
   ```
   python "${CLAUDE_PLUGIN_ROOT}/skills/prowadzenie/scripts/bramka.py" werdykt --wynik start
   ```
4. Reguły startu sesji i końca pracy przychodzą z wtyczką — tych dwóch reguł nie dopisuj do ustawień projektu, bo uruchamiałyby się dwa razy (zob. `references/reguly.md`). Reguły odmawiające odczytu plików z sekretami (zob. „Klucze i sekrety”) zaproponuj jak zwykle i dodaj do `.claude/settings.json` projektu po zgodzie użytkownika.
5. Powiedz użytkownikowi w kilku zdaniach, co założyłeś i jak to wyłączyć.

W projekcie, w którym prowadzenie już działa, a któregoś z plików z punktu 2 (`brudnopis.md`, `terminy.md`, `przelaczniki.md`, `sesje/`) jeszcze nie ma, utwórz go, gdy pierwszy raz jest potrzebny, i dopisz to do `DZIENNIK.md` (w nocnym przebiegu bez wpisu do dziennika, zob. „Nocny przebieg”). Brak `przelaczniki.md` znaczy: wszystkie przełączniki wyłączone.

## Na początku sesji

Po wczytaniu `STAN.md` uruchom:

```
python "${CLAUDE_PLUGIN_ROOT}/skills/prowadzenie/scripts/stan.py"
```

Pokazuje zadania z ich stanem i rundami, zadania stojące, terminy zaległe i te w ciągu 30 dni, przełączniki i liczbę zadań od ostatniej zmiany. Zadanie stoi, gdy nie jest zamknięte ani wstrzymane, a od ostatniego ruchu (najpóźniejsza data w „Przebiegu” albo w werdyktach, a gdy żadnej nie ma — ostatni commit pliku zadania) minęły ponad 3 dni. Zaległy termin albo zadanie stojące powiedz właścicielowi od razu, zanim zaczniesz coś nowego. Zadanie stojące, które spełnia warunki 2 i 3 z punktu „5. Następne zadanie”, wznów sam, zanim weźmiesz nowe; gdy właściciel zaczął sesję od innej prośby, najpierw jego prośba. Nie dotyczy nocnego przebiegu: on nie wznawia zadań i nie bierze nowych (zob. „Nocny przebieg”).

Sprawdź też, czy w projekcie zostały ślady pracy wykonawców: `git worktree list`, `git branch --list 'wyk/*'` i linie `zlecone wykonawcy` w „Przebiegach” (`grep -l "zlecone wykonawcy" prowadzenie/zadania/*.md`). Sprawdź też `git status --short --untracked-files=all`. Gdy jest kopia w `.wykonawcy/`, gałąź `wyk/…`, linia `zlecone wykonawcy` bez późniejszej `wynik wykonawcy` albo jakiekolwiek niezapisane zmiany, przeczytaj `references/wykonawca-praca.md` (część „Na początku sesji: ślady pracy wykonawców”) i postępuj według niego. W nocnym przebiegu tego nie rób.

## Tryb „praca” — zadanie ze sprawdzającym

### 1. Zadanie i kryteria

Zanim zaczniesz, zapisz `prowadzenie/zadania/<nazwa>.md`:

```markdown
# <tytuł>
Stan: otwarte
Cel: <jedno–dwa zdania: co ma być prawdą po zakończeniu i dla kogo>

## Kryteria odbioru
1. <sprawdzalne twierdzenie>
2. ...

## Poza zakresem
- ...

## Przebieg
```

Linia `Stan:` ma jedną z wartości: `otwarte`, `w sprawdzeniu`, `zamknięte`, `wstrzymane`. Zmieniaj ją, gdy stan się zmienia — z niej `scripts/stan.py` składa listę zadań. W starszych plikach bez tej linii stan wynika z werdyktów.

Dobre kryterium da się sprawdzić bez pytania autora: „komenda X dla danych Y daje Z”, „suma w tabeli A równa się liczbie wierszy w pliku B”, „żaden plik wynikowy nie zawiera nazwisk”. Złe: „kod jest czytelny”, „działa poprawnie”. Dopisz kryteria wynikające z zasad projektu, których dotyka zadanie. Jeżeli nie umiesz spisać kryteriów, nie rozumiesz jeszcze zadania — dopytaj użytkownika albo zbadaj temat, zamiast zaczynać. Czekając na odpowiedź, ustaw `Stan: wstrzymane`, jeśli plik zadania już jest, i weź inne zadanie (zob. „5. Następne zadanie”).

**Zadania z danymi** (od 2026-11-28, bez przełącznika — decyzja właściciela). Gdy zadanie pobiera, przetwarza albo raportuje dane — pobranie z rejestru, API albo pliku, przeliczenie, raport z liczbami — jego kryteria obejmują kompletność i poprawność samych danych, a nie tylko to, że program działa. Dopisz co najmniej:

1. **Liczbę rekordów porównaną z niezależną liczbą** — niezależną od programu, który zadanie zmienia, i od kanału, który wydaje rekordy: statystyka wydawcy, inny plik albo zrzut tego samego rejestru, zapytanie do innej usługi albo innego wydania tego rejestru. Każda liczba z tej samej usługi — licznik w odpowiedzi (np. „numberMatched” w WFS, „total” w API), osobne zapytanie o liczbę, suma jej liczników po regionach — łapie tylko ucięcie przesyłki (stronicowanie, limit), a nie to, że samo źródło wydaje tylko część rejestru (np. usługa mapowa oddaje tylko rekordy z położeniem na mapie). Gdy jest jedyną dostępną liczbą, zapisz to w pliku zadania jako brak (akapit niżej).
2. **Pokrycie** — wszystkie okresy, regiony i kategorie, które powinny być w wyniku: wypisane w kryterium albo z podanym sposobem wyliczenia ich ze źródła.
3. **Brak cichego gubienia** — każdy pobrany rekord, który nie trafił do wyniku jako osobny (odrzucony jako błędny, odfiltrowany, scalony jako duplikat), jest policzony raz, w jednej kategorii z powodem; liczba rekordów w wyniku i suma tych kategorii razem równa się liczbie pobranych. Przy raporcie z agregatami (mediana, suma, średnia) i przy rekordzie, z którego powstaje kilka wierszy, bilans liczy się na rekordach źródłowych: ile weszło do obliczeń, ile pominięto i dlaczego. Pokazuje się liczby z powodami (w raporcie albo w zapisie zadania); same rekordy tylko wtedy, gdy zasady projektu na to pozwalają — np. bez danych osobowych.
4. **Próbkę sprawdzoną w źródle** — kilka rekordów (np. pięć wybranych losowo i skrajne: najstarszy, najnowszy, największy) porównanych pole po polu z tym, co pokazuje źródło.

Gdy któregoś z tych kryteriów nie da się spisać (źródło nie podaje liczby, nie ma dostępu do porównania), napisz w pliku zadania, czego brakuje i dlaczego — to też informacja dla właściciela. Błąd danych, który wraca drugi raz (np. źródło znów oddaje tylko część rekordów), nie zostaje wyłącznie w pamięci: ma trafić do automatycznej kontroli w projekcie, a do tego czasu jest zapisany w `STAN.md`. Test w zestawie testów projektu, który porównuje liczby i wyłapie ten błąd, to zwykła praca: dopisz go w bieżącym zadaniu, gdy mieści się w jego zakresie, a inaczej zapisz w `STAN.md` jako usterkę („brakujący test”), którą bierze się bez pytania (punkt 5). Strażnik działający przy każdym pobraniu w samym projekcie (alarm, przerwanie pobrania, raport) to nowa funkcja: zaproponuj go w sprawozdaniu z rekomendacją i zapisz w `STAN.md` jako decyzję czekającą na właściciela — nie wdrażasz go sam.

**[przełącznik `biuro`]** Przed spisaniem kryteriów przeczytaj też `biuro/lekcje.md` z instalacji skilla na komputerze właściciela (we wtyczce biura nie ma, więc tam ten krok pomiń) (zob. „Biuro”).

**[przełącznik `kryteria`]** Zanim zaczniesz pracę, oddaj sam plik zadania osobnemu agentowi do sprawdzenia kryteriów (jak w punkcie 3: ścieżka do pliku zadania i nic więcej). Ten agent nie ocenia pracy, której jeszcze nie ma, tylko kryteria:

1. każde kryterium da się sprawdzić bez pytania autora;
2. żadna liczba w kryterium nie pochodzi z programu ani wyniku, który to kryterium ma sprawdzać;
3. kryteria razem pokrywają cel;
4. pułapki z `pamiec/` i `brudnopis.md`, których dotyczy zadanie, mają swoje kryterium;
5. kryteria nie przeczą sobie ani zasadom z `CLAUDE.md`;
6. gdy zadanie pobiera, przetwarza albo raportuje dane, kryteria obejmują: liczbę rekordów porównaną z liczbą niezależną od programu i od kanału, który wydaje rekordy (żadna liczba z tej samej usługi nie wystarcza — ani licznik w odpowiedzi, ani osobne zapytanie, ani suma jej liczników); pokrycie okresów, regionów i kategorii; rekordy spoza wyniku policzone z powodami i bilans z liczbą pobranych; próbkę porównaną pole po polu ze źródłem — albo plik zadania wyjaśnia, którego z nich nie da się spisać i dlaczego.

Dopisz do zlecenia jedno zdanie: nie zapisuje werdyktu bramki, uwagi oddaje w odpowiedzi. Uwagi wprowadź albo w pliku zadania napisz, dlaczego nie (sekcja „Uwagi do kryteriów”). To jedna runda, bez pętli.

Kryteria pokaż użytkownikowi razem z planem i ruszaj, nie czekając na odpowiedź. Na zgodę czekaj tylko tam, gdzie wymaga tego projekt albo lista „Zawsze czeka na właściciela” (zob. „Samodzielność”).

### 2. Wykonanie

Pracuj zwykłym trybem projektu (małe commity, testy); commituj i wysyłaj na gałąź roboczą bez pytania. Na bieżąco dopisuj do `DZIENNIK.md` zdarzenia, które następna sesja musi znać: decyzje, odkrycia, rzeczy porzucone i dlaczego. Gdy zmienia się to, co w toku, popraw linię `Stan:` w pliku zadania, a w `STAN.md` — cel, decyzje czekające na właściciela i uwagi. Lekcje na przyszłość dopisuj do `brudnopis.md`, nowe daty do `terminy.md`. Rób to w trakcie, nie na końcu — sesja może się urwać.

**Wykonanie zlecasz wykonawcy** (od 2026-11-28, bez przełącznika — decyzja właściciela). Sesja prowadząca nie wykonuje zadania sama: pisze plik zadania z kryteriami i oddaje wykonanie wykonawcy — narzędzie Agent z `subagent_type: "prowadzenie:wykonawca"`, domyślnie w głównej kopii projektu (niżej) — a sama trzyma plan, stan, decyzje i zapisy z akapitu wyżej. Jeżeli typu `prowadzenie:wykonawca` nie ma w tej sesji, uruchom agenta ogólnego i każ mu najpierw przeczytać `${CLAUDE_PLUGIN_ROOT}/agents/wykonawca.md` i postępować według niego. Zlecenie pisz według `references/zlecenie.md`: ścieżka do pliku zadania, pliki, od których zacząć, sposób uruchamiania testów, granice i wyjście awaryjne. Zmiany wykonawcy zapisujesz commitem sam (niżej); wynik przechodzi przez sprawdzającego jak każda praca. Poprawki po ustaleniach sprawdzającego też zlecasz wykonawcy, dopisując ustalenia do zlecenia. Gdy wykonawca zgłosi, że się zatrzymał (zadanie niewykonalne, kryteria sobie przeczą, sprawdzian błędny), rozstrzygnij to sam, jeśli to decyzja odwracalna (zob. „Decyzja odwracalna”); inaczej zapisz decyzję z rekomendacją w `STAN.md`, ustaw `Stan: wstrzymane` i weź inne zadanie (punkt 5). Gdy wykonawca się urwie, zdejmij jego niezapisane zmiany według `references/wykonawca-praca.md` i zleć zadanie od nowa nowemu wykonawcy — wszystko, czego potrzebuje, jest w pliku zadania. Drobne zmiany (zob. „Drobne zmiany”) sesja prowadząca robi sama, bez wykonawcy.

**Gdzie pracuje wykonawca — w skrócie.** W głównej kopii projektu, bez commitów. Przed zleceniem zapisujesz w „Przebiegu” zadania znacznik `zlecone wykonawcy` z listą zmian, które już były w projekcie (te są obce i nikt ich nie rusza). Po pracy zapisujesz commitem tylko jego zmiany w granicach zlecenia, razem z linią `wynik wykonawcy`; resztę zdejmujesz do schowka gita — niczego się nie kasuje. Osobne kopie robocze tylko dla równoległych wykonawców. **Zanim pierwszy raz w sesji zlecisz pracę wykonawcy, przeczytaj `references/wykonawca-praca.md` i postępuj według niego krok po kroku.**

### 3. Sprawdzenie

Gdy uważasz kawałek za gotowy, ustaw w pliku zadania `Stan: w sprawdzeniu` i oddaj go sprawdzającemu: narzędzie Agent z `subagent_type: "prowadzenie:sprawdzajacy"`. Jeżeli taki typ nie jest dostępny w tej sesji, uruchom agenta ogólnego i każ mu najpierw przeczytać `${CLAUDE_PLUGIN_ROOT}/agents/sprawdzajacy.md` i postępować według niego; podaj mu też w zleceniu pełną ścieżkę do programu bramki, `${CLAUDE_PLUGIN_ROOT}/skills/prowadzenie/scripts/bramka.py` (w pliku agenta czytanym zwykłym odczytem ta zmienna się nie rozwija).

W zleceniu podaj wyłącznie:

- ścieżkę do pliku zadania,
- zakres zmiany (zakres commitów albo „zmiany niezapisane w …”),
- jak projekt uruchamia testy, jeśli to nieoczywiste.

Nie podawaj swoich wniosków, uzasadnień ani listy tego, co „na pewno działa”. Sprawdzający, który dostał hipotezę autora, zwykle ją potwierdza — a wtedy cała pętla jest dekoracją.

Sprawdzający sam zapisuje werdykt skryptem bramki. Ty werdyktu nie zapisujesz i nie poprawiasz — inaczej autor znów ocenia siebie.

Gdy sprawdzający skończy, dopisz w „Przebiegu” przy tej rundzie jej koszt: liczbę tokenów i czas, które sesja podaje przy zakończeniu pomocnika (gdy ich nie podaje — „koszt: brak danych”). To sam zapis, nie reguła: z niego będzie wiadomo, ile sprawdzanie kosztuje (zob. „Koszty”).

### 4. Poprawki i koniec

- **NIE PRZESZŁO:** dopisz rundę do sekcji „Przebieg” w pliku zadania (data, ustalenia jednym zdaniem każde), ustaw `Stan: otwarte`, popraw wszystkie ustalenia w zakresie zadania — istotne i drobne — i oddaj ponownie, bez pytania właściciela, nowemu sprawdzającemu, nie temu samemu, żeby znów patrzył świeżo. Z ustaleniem możesz się nie zgodzić: wtedy pokaż dowód (test, wynik polecenia) w pliku zadania i zostaw rozstrzygnięcie kolejnemu sprawdzającemu albo użytkownikowi. Nie pomijaj ustaleń po cichu.
- **Pętla idzie dalej sama, dopóki robi postęp** — czyli dopóki nie zaszedł żaden z trzech warunków niżej. Od rundy 4 dopisuj w „Przebiegu” jedno zdanie: czym ustalenia tej rundy różnią się od poprzedniej (dowód postępu). W rundach od 4, które nie przeszły, poprawiaj tylko ustalenia blokujące i istotne, a drobne zapisz w pliku zadania jako znane i jako usterkę w `STAN.md` — inaczej każda poprawka rodzi nowe drobne i pętla się nie kończy. Zatrzymaj pętlę, ustaw `Stan: wstrzymane` i przedstaw użytkownikowi, co się nie zbiega, gdy:
  - to samo ustalenie pojawia się trzeci raz, czyli poprawiłeś je dwa razy i dwa razy wróciło (poprawka nie działa — kolejna runda tego nie zmieni);
  - zadanie nie przejdzie bez decyzji właściciela (sprzeczne kryteria, odstępstwo od nich albo coś z listy „Zawsze czeka na właściciela”) — zapisz wtedy decyzję z rekomendacją w `STAN.md`;
  - minęło 6 rund bez przejścia.
  
  **Zanim wstrzymasz zadanie z powodu pierwszego albo trzeciego warunku** (poprawka nie działa, 6 rund), uruchom sam tryb „szukanie” (zob. „Tryb „szukanie””), jeśli w tym zadaniu jeszcze go nie było. Problem brzmi: jak spełnić te same kryteria odbioru inaczej. Kierunek wybierasz sam tylko wtedy, gdy mieści się w celu zadania, nie zmienia kryteriów, jest decyzją odwracalną (zob. „Decyzja odwracalna”) i nie dotyka niczego z listy „Zawsze czeka na właściciela”; zapisz go jak każdą decyzję bez właściciela. Wybrany kierunek zlecasz nowemu wykonawcy w tym samym zadaniu, a rundy liczą się dalej. Na te 3 kolejne rundy po szukaniu warunki pierwszy i trzeci są zawieszone; liczy się tylko, czy zadanie w nich przejdzie. Gdy po szukaniu zadanie nie przejdzie w 3 kolejnych rundach albo żaden kandydat nie spełnia tych warunków, wstrzymaj je jak wyżej i przedstaw właścicielowi kandydatów z wynikami prób. Przy drugim warunku (potrzebna decyzja właściciela) szukania nie uruchamiaj.
  
  Wstrzymane zadanie nie zatrzymuje sesji: przejdź do następnego (punkt 5). Najpierw zdejmij z drzewa jego niesprawdzone zmiany, żeby werdykt następnego zadania ich nie objął i żeby nie przesunął punktu odniesienia bramki. Niezapisane zmiany zadania zdejmij do schowka gita według `references/wykonawca-praca.md` (część „Wstrzymanie zadania”) — nigdy `git checkout -- .`, `git restore` ani `git reset --hard` — i nazwę schowka zapisz w „Przebiegu”. Gdy zadanie ma własną gałąź, wróć na gałąź roboczą. Gdy pracujesz na jednej gałęzi (np. w chmurze), cofnij jego commity commitem odwracającym (`git revert`, bez przepisywania historii) i zapisz w „Przebiegu” wstrzymanego zadania, które commity przywrócić, gdy wróci do pracy. Commit scalający pracę wykonawcy cofasz przez `git revert -m 1 <commit scalający>`, a przywracasz później cofnięciem tego cofnięcia (`git revert <commit odwracający>`), nie ponownym scaleniem gałęzi wykonawcy.
- **PRZESZŁO:** popraw od razu pozostałe ustalenia w zakresie zadania: istotne zawsze, drobne wtedy, gdy zadanie przeszło w rundach 1–3 (przy przejściu w rundzie 4 lub dalszej drobne zapisz jako znane i jako usterkę w `STAN.md`); gdy poprawki przekroczą próg bramki, oddaj je nowemu sprawdzającemu z zakresem obejmującym same commity poprawek. Dopisz wynik do „Przebiegu”, ustaw `Stan: zamknięte`, zaktualizuj `STAN.md`, dopisz do `brudnopis.md` to, czego to zadanie nauczyło na przyszłość (szczególnie: co wyłapał sprawdzający, a czego nie wyłapały testy), i zdaj użytkownikowi sprawę w kilku zdaniach: co zrobione, co sprawdzający znalazł po drodze, czego nie dało się sprawdzić.

Ustalenia spoza zakresu zadania nie poprawiaj w tym zadaniu: zapisz je w `STAN.md` jako usterkę i wymień w sprawozdaniu. Plik zadania dla usterki zakładasz dopiero wtedy, gdy ją bierzesz — inaczej po 3 dniach wyglądałaby na zadanie stojące i wyprzedziła plan. Usterka może być potem następnym zadaniem (punkt 5) — nie czeka na decyzję, chyba że dotyka listy „Zawsze czeka na właściciela”.

### 5. Następne zadanie

Po zamknięciu albo wstrzymaniu zadania nie kończ pracy pytaniem „co dalej?”. Zdaj sprawę i weź następne zadanie, które spełnia wszystkie trzy warunki:

1. jest, w tej kolejności: zadaniem stojącym albo przerwanym; następnym krokiem z planu projektu albo z `STAN.md` — w kolejności właściciela; a gdy planu nie ma albo się wyczerpał: usterką z `STAN.md` zapisaną przy wcześniejszych zadaniach (błąd, brakujący test, nieaktualny dokument);
2. nie czeka na decyzję właściciela ani na kogoś innego;
3. nie wymaga niczego z listy „Zawsze czeka na właściciela”.

Nowych funkcji, kierunków i źródeł danych spoza planu nie zaczynaj — zaproponuj je w sprawozdaniu, z rekomendacją. Nocny przebieg tego punktu nie stosuje: zmienia tylko pliki `.md` w `prowadzenie/` (zob. „Nocny przebieg”).

Pracuj tak, aż: nie ma już takiego zadania, właściciel każe przestać albo sesja zbliża się do końca kontekstu. W tym ostatnim przypadku zapisz notatkę z sesji i nie zaczynaj zadania, którego nie zdążysz doprowadzić do sprawdzenia. Na koniec powiedz właścicielowi, co czeka na niego — decyzje z rekomendacjami, w kolejności pilności.

### Drobne zmiany

Poprawka literówki, zmiana jednego zdania w dokumencie, rzecz poniżej progu bramki — nie wymagają zadania ani sprawdzającego. Skill ma pilnować pracy, w której błąd kosztuje, a nie spowalniać wszystko.

## Tryb „porządki” — przegląd pamięci

Uruchamiany na prośbę użytkownika albo z harmonogramu (zob. „Nocny przebieg”). Cel: wyłapać w pamięci i brudnopisie to, co nieprawdziwe, nieaktualne i zdublowane, zanim ktoś na tym oprze decyzję.

1. Przeczytaj `prowadzenie/pamiec/`, `brudnopis.md`, `STAN.md`, wpisy `DZIENNIK.md` i notatki z `sesje/` od poprzednich porządków, pliki zadań z rundami w tym czasie i ich werdykty w `werdykty.jsonl`.
2. **Brudnopis.** Każdy wpis sprawdź w źródle i zaproponuj jedno z trzech: przenieść do `pamiec/` (do którego pliku, w jakim brzmieniu — uogólnionym, nie opisem jednego zdarzenia), scalić z wpisem, który już tam jest, albo odrzucić (z powodem).
3. **Pamięć stała.** Każdy fakt, który da się sprawdzić, sprawdź w źródle: w kodzie, w historii gita, w dokumentach projektu. Pamięć mówi, co było prawdą, gdy ją zapisywano.
4. **Wzorce i twierdzenia.** Poszukaj w dzienniku, zadaniach, notatkach z sesji i uwagach sprawdzających: ten sam błąd powtórzony kilka razy, ustalenie sprawdzającego wracające w kolejnych zadaniach, obejście stosowane za każdym razem. To kandydaci na nowy wpis do pamięci albo na zmianę w `CLAUDE.md` projektu. Twierdzenie z notatki z sesji oznaczone „niesprawdzone” sprawdź w źródle; gdy jest fałszywe, zaproponuj sprostowanie dla właściciela.
5. **Stan i terminy.** Zaproponuj usunięcie z `STAN.md` rzeczy zamkniętych (zostają w dzienniku i w liście z `stan.py`) — ale nie linii z części „Decyzje podjęte bez właściciela”, dopóki właściciel ich nie potwierdzi albo nie zmieni — i dopisanie do `terminy.md` dat, które stoją w `STAN.md`, dzienniku albo zadaniach, a w terminach ich nie ma.
6. Zapisz propozycje do `prowadzenie/porzadki-<data>.md`: co poprawić, co scalić, co usunąć, co dopisać — każda z dowodem (plik, linia, commit). Samej pamięci nie zmieniaj; zmiany wprowadza się dopiero po zgodzie użytkownika, bo błędna „poprawka” pamięci jest gorsza niż jej brak.
7. **Miara.** Uruchom `scripts/miara.py` (zob. „Miara”) i dopisz jego liczby do pliku propozycji.
8. **Sprawdzenie dowodów.** Porządki też się mylą, więc plik propozycji oceni osobny sprawdzający. Na początku pliku propozycji wpisz sekcję „Kryteria odbioru” z dwoma kryteriami: (1) każdy dowód istnieje i mówi to, co twierdzi propozycja; (2) żadna propozycja nie usuwa faktu, który źródło nadal potwierdza. Plik propozycji jest wtedy plikiem zadania, a zlecenie wygląda jak w punkcie 3 trybu „praca”: ścieżka do pliku propozycji i zakres (pliki w `prowadzenie/`). **Dopisz do zlecenia jedno zdanie: tym razem sprawdzający nie zapisuje werdyktu bramki i niczego nie zmienia w repozytorium, tylko oddaje werdykt w odpowiedzi.** Powód: porządki nie zmieniają pilnowanych katalogów, a werdykt „przeszło” przesunąłby punkt odniesienia bramki i ukrył niesprawdzoną zmianę w kodzie. Werdykt sprawdzającego wpisz do pliku propozycji słowo w słowo, żeby właściciel czytał go bez pośrednika. Propozycje, których dowód nie przeszedł, usuń albo oznacz jako wątpliwe.
9. Dopisz linię do `DZIENNIK.md`: że porządki się odbyły, ile jest propozycji i jaki jest wynik miary. (W nocnym przebiegu zob. „Nocny przebieg”.)

Po zgodzie użytkownika wprowadź zaakceptowane zmiany, usuń z `brudnopis.md` wpisy, których przeniesienie, scalenie albo odrzucenie właściciel przyjął, usuń plik propozycji i dopisz do `DZIENNIK.md` linię „porządki wprowadzone” z datą — to granica „przed” i „po” dla miary. W nocnym przebiegu zamiast tego akapitu obowiązują zasady z sekcji „Nocny przebieg”.

## Raport poranny

Krótki tekst dla właściciela, pisany z plików, nie z pamięci sesji. Kolejność:

1. **Terminy i alarmy** z `scripts/stan.py`: terminy zaległe, terminy w ciągu 14 dni, zadania stojące. Gdy nic takiego nie ma, ta część znika.
2. Co się zmieniło od poprzedniego raportu (commity, werdykty, zamknięte zadania), co jest w toku, co czeka na jego decyzję, jakie decyzje podjęto bez niego (część „Decyzje podjęte bez właściciela” w `STAN.md`, z tym, jak je cofnąć), czy są propozycje z porządków.
3. Jedna linia miary z `scripts/miara.py`: ile zadań przeszło za pierwszym razem w ostatnich 7 dniach i od początku, a ze `stan.py` — ile zadań minęło od ostatniej zmiany przełącznika (zob. „Przełączniki”).

Zapisz do `prowadzenie/raport-poranny.md` (nadpisując) i zakończ listą „Do Twojej akceptacji” — najwyżej trzy decyzje, każda z rekomendacją. Termin w ciągu 14 dni, który wymaga decyzji właściciela, ma pierwszeństwo na tej liście. Język prosty, bez żargonu. Gdy nic się nie zmieniło, napisz to jednym zdaniem.

## Nocny przebieg — porządki i raport z harmonogramu

Porządki i raport mogą chodzić same, na przykład co noc, jako zadanie z harmonogramu (w chmurze albo na komputerze). Harmonogram zakłada właściciel albo Ty po jego zgodzie — sam przebieg kosztuje i działa bez nadzoru.

**Jak go założyć w chmurze.** Sesja z harmonogramu ma tylko to, co dostała przy starcie. Zadanie trzeba więc założyć w claude.ai (zadania z harmonogramu) z zaznaczonym repozytorium projektu, a gdy ma otwierać PR — z konektorem GitHuba. Zadanie założone bez repozytorium startuje w pustym katalogu i nic nie zrobi. Skilla w chmurze nie ma: polecenie zadania jest kopią zasad z tej sekcji i z trybu „porządki”. **Po każdej zmianie tych sekcji zaktualizuj polecenia zadań z harmonogramu**, inaczej dwie wersje zasad zaczną się różnić.

Zasady przebiegu:

- **Pracuj na osobnej gałęzi i kończ pull requestem. Nigdy nie scalaj sam.** PR jest propozycją, a scalenie przez właściciela — zgodą. Dlatego w tym trybie zmiany w `pamiec/`, `brudnopis.md`, `STAN.md` i `terminy.md` możesz wprowadzić od razu na gałęzi: właściciel widzi je jako różnicę w plikach. Lista propozycji z dowodami i wynik sprawdzenia dowodów idą do `prowadzenie/porzadki-<data>.md` w tym samym PR.
- **Jeden PR porządków naraz.** Używaj stałej gałęzi `porzadki-pamieci`. Gdy PR z tej gałęzi jest jeszcze otwarty, scal do niej świeżą gałąź domyślną (bez przepisywania historii) i dopisz do tego PR; nie otwieraj drugiego i nie proponuj ponownie tego, co już w nim jest. Gdy otwartego PR nie ma, utwórz gałąź od nowa z gałęzi domyślnej. Starą gałąź o tej nazwie, która ma wyłącznie historię już scaloną, wolno nadpisać (`--force-with-lease`); w każdym innym przypadku zatrzymaj się i opisz to w podsumowaniu przebiegu.
- **Na gałęzi zostaje tylko to, czego dowód przeszedł sprawdzenie.** Zmianę, której dowód nie przeszedł, cofnij na gałęzi; w pliku propozycji zostaje jako odrzucona, z powodem.
- **Plik propozycji zostaje w repozytorium jako zapis porządków.** Granicą „przed” i „po” dla miary jest dzień scalenia PR, wzięty z historii gita. Linię „porządki wprowadzone” z tą datą dopisuje do `DZIENNIK.md` najbliższa sesja dzienna; do tego czasu datę bierze się z gita.
- **Nie pisz w nocy do `DZIENNIK.md`.** Gałęzie z dnia dopisują do niego na końcu, więc nocny wpis kłóciłby się z nimi przy scalaniu. Zapisem nocnych porządków jest plik `porzadki-<data>.md`.
- **Zmieniaj tylko pliki `.md` w `prowadzenie/`.** Nocny przebieg nie dotyka kodu, testów ani ustawień. Wzorzec, który prosi o zmianę w `CLAUDE.md`, zostaje propozycją w pliku porządków.
- **Gdy nie ma nic nowego do zaproponowania, nie otwieraj PR i niczego nie zapisuj do repozytorium** — także wtedy, gdy PR z poprzedniej nocy jest jeszcze otwarty. Raport zostaje wtedy tylko w podsumowaniu przebiegu. Gdy od poprzedniego przebiegu nic się w `prowadzenie/` nie zmieniło, a w terminach nie ma nic zaległego ani bliskiego, zakończ krótko: jedno zdanie, a gdy są zadania stojące, drugie zdanie z ich nazwami.
- **Projekt, dla którego GitHub jest tylko kopią zapasową** (komputer właściciela wysyła tam gałąź bez scalania zmian z GitHuba): przebieg tylko czyta. Żadnych commitów, gałęzi ani PR — inaczej następna kopia z komputera się nie powiedzie. Propozycje, wynik ich sprawdzenia i raport idą wyłącznie w podsumowaniu przebiegu, a wprowadza je sesja na komputerze właściciela.
- **Raport** zapisz do `prowadzenie/raport-poranny.md` na tej samej gałęzi (gdy ten przebieg dopisuje coś do PR), a jego najważniejsze dwa–cztery zdania (najpierw zaległy albo bliski termin, jeśli jest) oddaj jako podsumowanie przebiegu — to ono trafia do właściciela w powiadomieniu.
- **Reguła Stop w chmurze.** Skilla w chmurze nie ma, więc reguła Stop projektu może zgłosić brak `bramka.py`. Nocny przebieg nie zmienia pilnowanych katalogów: powiedz to jednym zdaniem i zakończ.
- Zasady projektu z `CLAUDE.md` nadal mają pierwszeństwo: nazwy gałęzi, język commitów i opisów PR, ścieżki, które uruchamiają wydanie.

## Kalibracja — sprawdzanie sprawdzającego

Na prośbę właściciela albo z propozycji raportu porannego co 10 zamkniętych zadań. Cel: wiedzieć, czy sprawdzający łapie błędy, które powinien.

1. Wybierz zadanie zamknięte niedawno z werdyktem „przeszło”.
2. Zrób kopię roboczą repozytorium na commicie z tego werdyktu, poza katalogiem projektu (`git worktree add <katalog-tymczasowy> <commit>`).
3. W kopii podrzuć **jeden** błąd, który kryteria tego zadania powinny wyłapać: zmieniona liczba w wyniku, usunięta wymagana linia, odwrócony warunek w kodzie. Co i gdzie zostało podrzucone, zapisz poza kopią, w notatkach tej sesji — nie w kopii.
4. Oddaj kopię **nowemu** sprawdzającemu jak zwykle (plik zadania i zakres), bez wzmianki o podrzuconym błędzie, z jednym zdaniem: nie zapisuje werdyktu bramki, oddaje go w odpowiedzi.
5. Zapisz wynik w `prowadzenie/kalibracja.md`: data, zadanie, rodzaj podrzuconego błędu, złapany albo nie. Usuń kopię (`git worktree remove`). Podrzucony błąd nigdy nie trafia do repozytorium.
6. Gdy błąd przeszedł niezauważony, zaproponuj właścicielowi zmianę w `sprawdzajacy.md` w źródle wtyczki, na komputerze właściciela (nie w katalogu zainstalowanej wtyczki — tam zmiana zniknęłaby przy jej aktualizacji; po zmianie trzeba przebudować wtyczkę ze źródła i ją zaktualizować, a datę w `przelaczniki.md` liczyć od dnia aktualizacji) — bez jego zgody jej nie wprowadzaj. Taka zmiana zmienia miarę, więc wprowadza się ją jak przełącznik: z datą w `przelaczniki.md`.

Trafność sprawdzającego to złapane podrzucone błędy podzielone przez wszystkie podrzucone. Po kilku kalibracjach podaj ją w raporcie porannym.

## Biuro — wszystkie projekty właściciela razem

Katalog `biuro/` (obok skilla w jego instalacji; we wtyczce go nie ma) leży poza repozytoriami, na komputerze właściciela:

| Plik | Do czego |
|---|---|
| `projekty.txt` | Ścieżki do repozytoriów z prowadzeniem, po jednej w linii. |
| `lekcje.md` | Lekcje ogólne, przydatne w każdym projekcie (format jak w brudnopisie, z „skąd: projekt, data”). |
| `zasoby.md` | Zasoby wspólne dla projektów i kto ich kiedy używa (np. maszyna z modelami, nocne okna). |
| `przeglad-regul.md` | Zapis przeglądów reguł: linia w chwili, gdy przegląd jest proponowany (data, model), i druga po przeglądzie (data, model, co postanowiono) (zob. „Przegląd reguł”). Powstaje przy pierwszej propozycji. |

- Przegląd: `python "${CLAUDE_PLUGIN_ROOT}/skills/prowadzenie/scripts/stan.py" --biuro "<ścieżka do biuro/projekty.txt na komputerze właściciela>"` pokazuje terminy, zadania stojące i przełączniki wszystkich projektów oraz `zasoby.md`. Gdy praca w jednym projekcie ma zająć zasób z `zasoby.md`, sprawdź tam, kto go wtedy używa.
- Do `lekcje.md` trafia tylko lekcja, która nie niesie żadnych danych projektu: bez nazw, liczb z danych, ścieżek klientów i treści z repozytoriów objętych poufnością. Porządki proponują takie przeniesienie z pamięci projektu; wprowadza się je po zgodzie właściciela.
- Przebieg nocny w chmurze biura nie widzi — biuro działa w sesjach na komputerze.
- Czytanie `lekcje.md` przy kryteriach jest za przełącznikiem `biuro`.

## Zlecenie dla pomocnika

Każdemu pomocnikowi, który nie ocenia (czyli poza sprawdzającym i agentem od kryteriów), pisz zlecenie według `references/zlecenie.md`: cel, po czym poznać koniec, granice i to, co już wykluczono, fakty, których sam nie znajdzie, ile to warte i wyjście awaryjne, co oddać. Pomocnik zaczyna od zera — czego nie ma w zleceniu, tego dla niego nie ma. Zlecenia dla oceniających zostają ubogie, jak w punkcie „3. Sprawdzenie”. Obowiązuje od 2026-11-28, bez przełącznika (decyzja właściciela).

## Koszty

Szczegóły i uzasadnienie: `references/koszty.md`. Przeczytaj go, gdy zakładasz pracę bez nadzoru albo właściciel pyta o „koszt prowadzenia”, a przy włączonym przełączniku `koszty` także zanim uruchomisz pomocnika innego niż sprawdzający.

Bez przełącznika, bo to sam zapis i bezpiecznik: koszt każdej rundy sprawdzenia zapisujesz w „Przebiegu” (punkt „3. Sprawdzenie”), a pracę bez nadzoru zakładasz z limitem kroków albo wydatku wszędzie, gdzie narzędzie na to pozwala.

**[przełącznik `koszty`]** Model i głębokość namysłu dobierasz do roli pomocnika zamiast dziedziczyć po głównej sesji: przeszukiwanie projektu i zbieranie danych na najtańszym modelu (nie dotyczy trybu „szukanie”), wykonanie rutynowego zadania z jasnymi kryteriami na średnim, sprawdzający bez zmian. Do tego: pomocnik dostaje wycinek zamiast całości, jeden kawałek pracy ma jednego pomocnika, bez zespołów równoległych wykonawców (chyba że części są naprawdę niezależne i właściciel o to prosił), przy streszczaniu starej sesji po przerwie albo zmianie modelu w trakcie pracy mówisz właścicielowi, ile to kosztuje. Zasady w `references/koszty.md`.

## Tryb „szukanie” — rozwiązania nieoczywiste

Na słowo właściciela („szukaj nieszablonowo”, „tryb szukania”) albo samodzielnie, raz na zadanie, gdy praca nad zadaniem utknie (punkt „4. Poprawki i koniec”). Nigdy w nocnym przebiegu. Kilku pomocników osobno proponuje rozwiązania z różnych punktów wyjścia, powtórki odpadają, każdy kandydat dostaje najtańszą próbę obalenia, krytyk w osobnym kontekście odsiewa słabych, a wybiera właściciel — w szukaniu samodzielnym ty, na warunkach z punktu 4. Kroki: `references/szukanie.md`. Tryb niczego nie wdraża i nie zapisuje werdyktu, więc sam nie wchodzi do miary; szukanie samodzielne zmienia jednak przebieg zadań i dlatego należy do granicy miary z 2026-11-28 (zob. „Miara”); wybrany kierunek staje się zwykłym zadaniem z kryteriami, a w szukaniu samodzielnym — nowym podejściem w tym samym zadaniu.

## Przegląd reguł — co zdjąć przy nowym modelu

Reguły tego skilla zakładają słabości modelu, a te się zmieniają. Na słowo właściciela („przegląd reguł”) albo gdy w sesji dziennej na komputerze właściciela pracujesz na modelu, którego nie ma w żadnej linii `biuro/przeglad-regul.md` (tam, gdzie biura nie widać — w chmurze i we wtyczce — tylko na słowo właściciela), zaproponuj przegląd według `references/przeglad-regul.md`: jedna reguła naraz, zdjęcie wprowadzane jak przełącznik, po zgodzie właściciela. Przeglądowi nie podlegają między innymi lista „Zawsze czeka na właściciela”, sekrety i to, że autor nie orzeka końca własnej pracy; pełna lista jest w `references/przeglad-regul.md`.

## Przełączniki — reguły, które mogą zmienić miarę

Reguły oznaczone w tym pliku **[przełącznik `…`]** stosujesz tylko wtedy, gdy w `prowadzenie/przelaczniki.md` są włączone:

```markdown
# Przełączniki prowadzenia
- porzadki: włączone od 2026-11-23
- kryteria: wyłączone
- biuro: wyłączone
- koszty: wyłączone
- wykonawcy-zlecenie-szukanie: włączone od 2026-11-28
```

`porzadki` nie wyłącza niczego — zapisuje tylko dzień, od którego działają brudnopis i porządki, bo to też zmiana, którą mierzymy. Brak pliku albo brak linii znaczy „wyłączone”.

- Każda z tych reguł może zmienić odsetek zadań przechodzących za pierwszym razem. Włączaj je **po jednej**, a następną dopiero wtedy, gdy od poprzedniej zmiany minęło około 75 zadań (`scripts/stan.py` to liczy, raport poranny o tym przypomina). Proponowana kolejność: `kryteria`, `biuro`, `koszty` (właściciel może ją zmienić). Linia `- wykonawcy-zlecenie-szukanie: włączone od 2026-11-28` nie jest przełącznikiem do wyboru: zapisuje decyzje właściciela z 2026-11-28 — także regułę „Zadania z danymi” z tego samego dnia (zob. „Miara”) — żeby `scripts/stan.py` liczył od tej daty odstęp około 75 zadań. Gdy w `przelaczniki.md` projektu jej nie ma, dopisz ją sam — to zapis decyzji, nie włączenie przełącznika — a linie `wykonawcy` i `zlecenie` ze starszych plików usuń, bo obie reguły obowiązują bez przełącznika i inaczej `stan.py` pokazywałby je jako wyłączone. W nocnym przebiegu tego nie rób — zrobi to najbliższa sesja dzienna.
- Przełącznik włącza właściciel. Wpisz wtedy datę (`włączone od RRRR-MM-DD`) i linię do `DZIENNIK.md`. Ta data jest granicą dla `miara.py --od`.
- Linia `- bez-<nazwa>: włączone od RRRR-MM-DD` oznacza regułę zdjętą po przeglądzie reguł. Pod nią stoi linia `Zdjęte: „…” — zamiast tego: …` z przepisanym zdaniem reguły: tego zdania nie stosujesz, stosujesz to, co po „zamiast tego”. Gdy linii `Zdjęte:` brakuje albo nie wiadomo, o które zdanie chodzi, stosuj regułę jak dotąd i powiedz to właścicielowi. Gdy linia `Zdjęte:` wskazuje inny plik niż ten (`ustawienia.json`, `sprawdzajacy.md`), zmiana została już wprowadzona w tamtym pliku, a linia jest tylko jej zapisem. Linia `- wraca-<nazwa>: włączone od RRRR-MM-DD` oznacza regułę przywróconą: stosujesz ją jak zwykle, a linia zapisuje tylko datę powrotu.
- Gdy właściciel woli włączyć kilka naraz, zrób to i zapisz w `DZIENNIK.md`, że miara nie oddzieli ich skutków.

## Miara — czy prowadzenie pomaga

```
python "${CLAUDE_PLUGIN_ROOT}/skills/prowadzenie/scripts/miara.py" prowadzenie/werdykty.jsonl [--od RRRR-MM-DD]
```

Skrypt liczy z werdyktów: ile zadań przeszło za pierwszym razem, ile rund trwało średnio dojście do pierwszego „przeszło” i które zadania nie przeszły wcale — razem, w ostatnich 7 dniach i w podziale na dni. Zadanie należy do dnia swojego pierwszego werdyktu. Z `--od` program liczy osobno zadania z pierwszym werdyktem przed tą datą i od niej; granicą jest dzień „porządki wprowadzone”, dzień scalenia PR z porządkami albo dzień włączenia przełącznika.

Czytaj tę liczbę ostrożnie. Zadania są różne, więc dzień do dnia odsetek skacze nawet od 10% do 60%. Różnicę rzędu 28% → 50% widać wiarygodnie dopiero przy około 75 zadaniach po każdej stronie granicy. Z kilku dni nie wyciągaj wniosku, że porządki działają albo nie działają — napisz, ile zadań jest po każdej stronie.

Zasady samodzielności (od 2026-11-27) nie są przełącznikiem, ale mogą zmienić miarę pośrednio. Gdy w projekcie trwał wtedy pomiar innej zmiany (np. porządków, które nie mają jeszcze około 75 zadań po swojej stronie), zadania z pierwszym werdyktem od 2026-11-27 niosą skutki obu zmian razem i miara ich nie rozdzieli. Uruchom wtedy `miara.py` dwa razy, z `--od` dniem tamtej zmiany i z `--od 2026-11-27`; kawałek między tymi datami to różnica obu części „Od” (albo zadania z tych dni w części „Po dniach”). Powiedz, ile zadań jest w każdym kawałku. Średniej rund do przejścia i liczby zadań bez przejścia sprzed 2026-11-27 i po tej dacie nie porównuj wprost: limit rund wzrósł wtedy z 3 do 6.

Zlecanie wykonania wykonawcom, wzór zlecenia dla pomocników, samodzielne szukanie, gdy zadanie utknie, i reguła „Zadania z danymi” (wszystkie od 2026-11-28) też nie są przełącznikami: właściciel wprowadził je tego samego dnia. Zmieniają miarę, więc 2026-11-28 jest dla niej kolejną granicą — uruchom `miara.py` także z `--od 2026-11-28` i powiedz, ile zadań jest w każdym kawałku. Średniej rund po tej dacie nie porównuj wprost z wcześniejszą: szukanie przy utknięciu może dodać do 3 rund ponad limit 6. Gdy w `DZIENNIK.md` projektu nie ma jeszcze linii o tych zasadach, dopisz: „<data>: zlecanie wykonawcom, wzór zlecenia, szukanie przy utknięciu i reguła zadań z danymi obowiązują od 2026-11-28”; gdy jest tam już starsza linia tylko o trzech pierwszych zasadach, dopisz osobną: „<data>: reguła zadań z danymi obowiązuje od 2026-11-28” (w nocnym przebiegu nie — dopisze ją najbliższa sesja dzienna).

## Bramka — co robi, a czego nie

Reguła Stop uruchamia `bramka.py stop`. Skrypt porównuje obecną zawartość pilnowanych katalogów ze stanem z ostatniego zaliczonego sprawdzenia. Jeżeli zmiana przekracza próg i nie ma dla niej werdyktu, zakończenie pracy zostaje raz wstrzymane z informacją, czego brakuje.

Bramka sprawdza, że werdykt istnieje dla dokładnie tego stanu plików. Nie sprawdza, czy sprawdzenie było rzetelne — to zależy od tego, czy zlecenie było czyste (punkt 3) i czy werdykt zapisał sprawdzający, a nie autor. Jeżeli wstrzymanie dotyczy czegoś, co nie jest pracą do sprawdzenia (np. użytkownik sam zmienił pliki), powiedz mu to jednym zdaniem i zakończ.

Diagnostyka: `python "${CLAUDE_PLUGIN_ROOT}/skills/prowadzenie/scripts/bramka.py" odcisk`.
