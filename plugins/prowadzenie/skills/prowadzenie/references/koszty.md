# Koszty

Liczy się koszt działającego wyniku, nie koszt przebiegu. Tani przebieg, który oddaje błędną pracę, jest najdroższy, bo płaci się za niego drugi raz i dokłada czas właściciela. Dlatego te zasady tną to, co kosztuje i nic nie daje, a nie to, co łapie błędy.

Skąd się bierze rachunek (kolejność według tego, jak duży wpływ dokumentują źródła):

1. **Zniżka za powtarzany początek rozmowy — albo jej utrata.** Każde polecenie wysyła modelowi całą dotychczasową rozmowę. Dopóki rozmowa trwa bez dłuższych przerw, jej powtarzany początek liczy się za 2,5–10% ceny, zależnie od modelu (najtaniej na Fable 5.1 i 5.2, 10% na Haiku 5.5). Po przerwie dłuższej niż pamięć tej zniżki (około godziny na abonamencie, pięć minut przy rozliczeniu za użycie) rozmowa liczy się od nowa po pełnej cenie z dopłatą za ponowne zapamiętanie: 1,25 ceny przy pamięci pięciominutowej, dwukrotność ceny przy godzinnej. Wyjątek opisany w dokumentacji Claude Code: na abonamencie sesja powyżej około 200 tysięcy tokenów zostawiona bez ruchu jest streszczana tuż przed wygaśnięciem zniżki, więc po przerwie wraca się do streszczenia, nie do pełnej rozmowy.
2. **Model.** Haiku 5.5 jest 80 razy tańszy od Fable 5.2 według cennika z 2026-11-28, ale tylko przy poleceniach do 100 tysięcy tokenów; powyżej najtańszy model drożeje pięciokrotnie i różnica spada do 16 razy.
3. **Ilość tekstu przed oczami modelu.** Cały dziennik zamiast linii z błędem, wklejony plik zamiast ścieżki.
4. **Głębokość namysłu i długość odpowiedzi.** W sesji, w której zniżka z punktu 1 działa dobrze, to one stają się największą pozycją (wniosek z cennika, nie pomiar).

Osobno: **pomocnicy.** Każdy czyta projekt od nowa. Pojedynczy agent zużywa około 4 razy więcej niż zwykła rozmowa, układ wielu agentów około 15 razy (pomiary Anthropic).

## Zawsze (bez przełącznika — to sam zapis i bezpiecznik, pracy nie zmienia)

- **Zapisuj koszt rund sprawdzenia.** W „Przebiegu” zadania przy każdej rundzie: liczba tokenów i czas, które sesja podaje przy zakończeniu pomocnika; gdy ich nie podaje — „koszt: brak danych”. Bez tych liczb nie da się rozstrzygnąć, czy próg sprawdzania jest ustawiony dobrze.
- **Praca bez nadzoru ma limit.** Zakładając przebieg z harmonogramu albo uruchomienie bez okna rozmowy, ustaw limit kroków albo wydatku wszędzie, gdzie narzędzie go ma (w Claude Code bez okna rozmowy: `--max-turns`, `--max-budget-usd`). Gdzie narzędzie limitu nie ma, powiedz to właścicielowi wprost przy zakładaniu. Samo założenie harmonogramu nadal czeka na właściciela.

Na pytanie „koszt prowadzenia” zsumuj koszty rund z „Przebiegów” zadań od wskazanej daty i podaj obok miary: ile rund, ile tokenów, ile z tego na rundy pierwsze (pierwsze sprawdzenie każdego zadania), a ile na rundy kolejne (każda następna runda tego samego zadania, także sprawdzenie poprawek po przejściu). Każdą rundę licz raz, więc obie części sumują się do całości. Nie opisuj „przeszło za pierwszym razem” jako „sprawdzający niczego nie znalazł”: werdykt „przeszło” może mieć ustalenia istotne i drobne, które potem się poprawia (punkt „4. Poprawki i koniec”). Stąd nie widać kosztu głównej sesji ani pomocników, których koszt nie jest zapisywany: wykonawców, agenta od kryteriów, sprawdzających porządków i kalibracji oraz trybu „szukanie” — powiedz to. Podaj też, ile rund nie ma zapisanego kosztu (brak danych albo sprzed tej zasady); suma ich nie obejmuje.

## Za przełącznikiem `koszty` (zmienia sposób pracy, więc i miarę)

### Model i namysł dobierane do roli

Zamiast dziedziczyć po głównej sesji. Wbudowany pomocnik do przeszukiwania projektu sam z siebie nie działa na najtańszym modelu (bierze model głównej sesji, a gdy ta działa na Fable — zależnie od sposobu połączenia Opus albo Fable), więc tanie szukanie trzeba ustawić wprost.

| Rola | Model | Namysł |
|---|---|---|
| Szukanie i zbieranie: znajdź pliki, wypisz wystąpienia, sprawdź odnośniki, zbierz liczby z dokumentów | najtańszy (`model: "haiku"`) | niski |
| Wykonawca zadania rutynowego: kryteria jasne, wzorzec w projekcie już jest | średni (`model: "sonnet"`) | domyślny |
| Wykonawca zadania trudnego: nowa konstrukcja, błąd merytoryczny kosztuje, dziedzina z przepisami | jak główna sesja | domyślny |
| Sprawdzający | jak główna sesja — bez zmian | domyślny |
| Generatorzy pomysłów i krytyk w trybie „szukanie” | jak główna sesja albo różne modele (`references/szukanie.md`) — nie najtańszy | domyślny |
| Główna sesja | wybiera właściciel | wybiera właściciel |

- **Gdy narzędzie do uruchamiania pomocników nie pozwala ustawić namysłu** (według dokumentacji ustawienie namysłu dla pojedynczego pomocnika wymaga Claude Code 2.1.292 lub nowszego), pomiń kolumnę „Namysł” i ustaw sam model.
- **Pomocnik na najtańszym modelu ma być krótki.** Wąskie pytanie, mało plików, szybki koniec: powyżej 100 tysięcy tokenów polecenia najtańszy model przestaje być aż tak tani.
- **Sprawdzającego nie tnij na oko.** Jego trafność jest tym, za co się płaci. Tańszy model dla sprawdzającego wolno zaproponować dopiero po kalibracji: dwa–trzy podrzucone błędy złapane na tańszym modelu. To osobna zmiana, z własną datą w `przelaczniki.md`.
- **Najpierw jakość, potem cena.** Rolę przenoś na tańszy model dopiero wtedy, gdy na mocniejszym działa dobrze. Gdy zadanie na średnim modelu nie przechodzi sprawdzenia dwa razy z rzędu, zleć je od nowa na modelu głównej sesji i zapisz to w „Przebiegu” — to informacja, gdzie leży granica.
- **Rutynowe czy trudne** rozstrzyga plik zadania, nie przeczucie: zadanie jest trudne, gdy dotyka czegokolwiek z listy „Zawsze czeka na właściciela”, liczb pokazywanych klientom, przepisów albo gdy w projekcie nie ma jeszcze wzorca do naśladowania. W razie wątpliwości — trudne.
- **Głębszy namysł niż ustawiony domyślnie** tylko na prośbę właściciela, bo kosztuje: w jednym przykładzie Anthropic z maja 2026 poziom wysoki kosztował około 2 razy tyle co niski, a najwyższy około 10 razy. O poziomach powyżej wysokiego dokumentacja Anthropic mówi (dla Fable 5.2), że zysk bywa tam mały i nierówny.
- **Niski namysł potrafi iść na skróty** (uwaga z wystąpienia Anthropic z maja 2026). Wynik pomocnika na niskim namyśle czytaj uważniej: sprawdź, czy zrobił to, o co prosiłeś, a nie coś łatwiejszego.
- **Gdy liczy się czas, nie cena:** do trudnej pracy, która ma być szybko, lepszy jest większy model z niskim namysłem niż mały z najgłębszym (rada Anthropic z maja 2026). To rada na szybkość — w ich przykładzie oba zużyły podobnie dużo, więc większy model wyszedł drożej.

### Mniej tekstu, mniej pomocników

- **Pomocnik dostaje wycinek, nie wszystko.** Linie z błędem zamiast całego dziennika, ścieżka zamiast wklejonej treści pliku. I oddaje krótko: streszczenie, a obszerny wynik w pliku (`references/zlecenie.md`).
- **Jeden kawałek pracy, jeden pomocnik.** Nie oddawaj tego samego zadania drugiemu pomocnikowi „żeby wyszło lepiej”: pomocnik daje równoległość albo świeże spojrzenie, nie mądrzejszą odpowiedź. Świeże spojrzenie to sprawdzający. Nie dotyczy generatorów w trybie „szukanie”: tam kilku niezależnych kandydatów jest celem.
- **Bez zespołów równoległych wykonawców**, chyba że części są naprawdę niezależne (inne pliki, żadna nie potrzebuje wyniku drugiej) i właściciel o to prosił. Gdy wąskim gardłem jest sprawdzanie, więcej wykonawców niczego nie przyspiesza.
- **Powtarzalny kawałek zapisz jako skrypt.** Jeżeli trzeci raz piszesz od zera to samo polecenie albo ten sam kod pomocniczy, zapisz go w projekcie i odtąd uruchamiaj.

### Zniżka za powtarzany początek

- **Nowe zadanie po długiej przerwie: nowa sesja.** Gdy właściciel wraca do bardzo długiej sesji po przerwie i zaczyna niepowiązane zadanie, powiedz jednym zdaniem, że taniej będzie zacząć nową — stan jest w plikach, więc nic nie ginie. Decyzja jego. Przerwę poznajesz tylko po tym, co widać: właściciel sam o niej mówi albo bieżąca data jest późniejsza niż data ostatnich wpisów tej sesji w `DZIENNIK.md` i notatkach; gdy tego nie widać, nie zgaduj i niczego nie proponuj. W obrębie jednej ciągłej pracy sesji nie przerywaj: punkt „5. Następne zadanie” w `SKILL.md` ma pierwszeństwo.
- **Zmiana modelu albo namysłu głównej sesji to decyzja właściciela — powiedz mu, ile kosztuje.** Gdy właściciel w trakcie pracy chce zmienić model, powiedz jednym zdaniem, że każdy model ma własną pamięć zniżki, więc po zmianie cała dotychczasowa rozmowa liczy się od nowa (dokumentacja Claude Code); decyzja jego. Zmiana głębokości namysłu kasuje zniżkę na większości modeli; na najnowszych (Fable 5.1 i nowsze, Opus 5.5, Sonnet 5.5, Haiku 5.5) przy abonamencie albo kluczu API jej nie kasuje. Podłączenie albo odłączenie narzędzi w trakcie sesji przy domyślnych ustawieniach niczego nie kasuje; kasuje tam, gdzie narzędzia ładują się w całości z góry. Edycja instrukcji projektu (`CLAUDE.md` w korzeniu projektu) w trakcie sesji zniżki nie rusza, bo plik czyta się raz, na starcie.
- **Streszczanie rozmowy: między zadaniami tak, po przerwie nie.** Streszczenie i nową sesję uruchamia właściciel, nie agent. Dopóki zniżka działa, streszczenie kosztuje ułamek tego, co sugeruje rozmiar rozmowy; po przerwie dłuższej niż ważność zniżki przelicza całą rozmowę po pełnej cenie — najdroższe jest przy wznawianiu starej sesji (dokumentacja Claude Code). Gdy właściciel po przerwie chce streszczać starą sesję, powiedz jednym zdaniem, że taniej będzie zacząć nową ze stanu w plikach; decyzja jego.

Po włączeniu przełącznika patrz na dwie liczby razem: odsetek zadań przechodzących za pierwszym razem i koszt rund. Tańszy wykonawca, który częściej nie przechodzi, może kosztować więcej.

## Czego te zasady nie robią

- Nie zmieniają progu bramki (`prog_linii`) ani tego, kiedy praca idzie do sprawdzającego. To decyzja właściciela, do podjęcia po zebraniu kosztów rund (zob. `references/przeglad-regul.md`).
- Nie wybierają modelu głównej sesji.
- Nie liczą złotówek. Na abonamencie płaci się limitami, a źródła nie podają, jak te techniki przekładają się na zużycie limitu; skill zapisuje tokeny i czas.

## Na ile to pewne

Rady i liczby opisane jako „z maja 2026” pochodzą z maszynowych zapisów wystąpień, niesprawdzonych przez człowieka. Prawie wszystkie liczby to deklaracje producenta albo rachunek z cennika; niezależnych pomiarów oszczędności nie znaleziono. Ceny, nazwy modeli i czasy ważności zniżki są z 2026-11-28 i się zestarzeją — przy „przeglądzie reguł” sprawdź je w dokumentacji. Źródła: raport z badania u autora skilla (poza wtyczką).
