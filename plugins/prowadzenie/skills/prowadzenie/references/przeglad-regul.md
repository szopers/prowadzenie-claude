# Przegląd reguł — co zdjąć, gdy przychodzi nowy model

Każda reguła tego skilla, która ogranicza albo dubluje pracę, zakłada jakąś słabość modelu: że sam źle oceni własną pracę, że pętla poprawek się nie zbiegnie, że drobna zmiana nie wymaga sprawdzenia. Część tych założeń przestaje być prawdą z nowym modelem, a reguła zostaje i kosztuje. Anthropic opisuje własne obejścia dodane dla starszego modelu jako „martwy ciężar” na nowszym i radzi zdejmować je po jednym, sprawdzając wynik. Przełączniki mówią, czy dodana reguła pomaga; przegląd pyta odwrotnie: czy stara jest jeszcze potrzebna.

## Kiedy

- Na słowo właściciela („przegląd reguł”).
- Gdy w sesji dziennej na komputerze właściciela widzisz, że pracujesz na modelu, którego nie ma w żadnej linii `biuro/przeglad-regul.md` (w instalacji skilla na komputerze właściciela, obok `lekcje.md`; gdy pliku nie ma — przy pierwszej okazji). Powiedz to właścicielowi jednym zdaniem i zaproponuj przegląd; nie rób go bez zgody i nie w nocnym przebiegu. **Zapisz to od razu, w chwili gdy proponujesz**: linia „<data> · <model> · przegląd zaproponowany” w `biuro/przeglad-regul.md` (nie w tym pliku z `references/`) wystarcza, żeby żadna kolejna sesja na tym modelu nie pytała ponownie — także wtedy, gdy właściciel odmówi albo nie odpowie, i także wtedy, gdy pracuje na dwóch modelach na zmianę.
- Tam, gdzie katalogu `biuro/` nie widać (chmura, skill wgrany jako wtyczka), przegląd uruchamia się wyłącznie na słowo właściciela.

## Jak

1. Wypisz reguły-kandydatów i przy każdej jedno zdanie: jakie założenie o słabości modelu koduje i po czym poznalibyśmy, że już nie jest prawdziwe. Lista na dziś:
   - limit 6 rund sprawdzenia i hamulec na drobne ustalenia od rundy 4;
   - nowy sprawdzający w każdej rundzie zamiast tego samego;
   - próg bramki liczony w liniach (`prog_linii`);
   - zatrzymanie pętli, gdy to samo ustalenie wraca trzeci raz;
   - reguły za przełącznikami `kryteria`, `biuro`, `koszty` — jeśli są włączone;
   - zlecanie wykonania wykonawcom, wzór zlecenia i samodzielne szukanie przy utknięciu (od 2026-11-28 bez przełącznika);
   - punkty z listy „szukaj tego, czego kryteria nie przewidziały” w `sprawdzajacy.md`;
   - długość samego `SKILL.md`: co da się przenieść do `references/`, żeby nie ładowało się zawsze.
2. Zajrzyj w dane, zanim cokolwiek zaproponujesz: `miara.py` (odsetek za pierwszym razem, średnia rund), `kalibracja.md` (trafność sprawdzającego), koszt rund zapisany w „Przebiegach” zadań. Reguła, która od dawna nie zadziałała (żadne zadanie nie doszło do rundy 4, żadne ustalenie nie wróciło trzeci raz), jest kandydatem do zdjęcia. Reguła, która działa co tydzień, nie jest.
3. Wybierz **jedną** regułę i zaproponuj właścicielowi jej zdjęcie albo poluzowanie: co się zmieni, po czym poznamy, że było warto, jak wrócić. Zdjęcie reguły zmienia miarę tak samo jak dodanie, więc wprowadza się je jak przełącznik: po zgodzie właściciela, z linią w `przelaczniki.md` projektu w brzmieniu `- bez-<nazwa-reguły>: włączone od RRRR-MM-DD`, na przykład `- bez-limitu-rund: włączone od 2027-01-15` (nazwa bez spacji, dokładnie w tym układzie, bo `stan.py` liczy odstęp zadań tylko od linii z „włączone od”). Pod nią, w osobnej linii bez myślnika, dopisz `Zdjęte: „<zdanie reguły przepisane ze SKILL.md>” — zamiast tego: <co obowiązuje>`, bo tylko stąd kolejne sesje dowiedzą się, czego nie stosować (zob. „Przełączniki” w `SKILL.md`). **To działa tylko dla reguł zapisanych w `SKILL.md`.** Dwie pozycje z listy kandydatów mieszkają gdzie indziej i sama linia w `przelaczniki.md` ich nie zmieni: próg bramki zmienia się w `prowadzenie/ustawienia.json` projektu (`prog_linii`), a punkt z listy sprawdzającego — w `sprawdzajacy.md` w źródle wtyczki, na komputerze właściciela (nie w katalogu zainstalowanej wtyczki — tam zmiana zniknęłaby przy jej aktualizacji; po zmianie trzeba przebudować wtyczkę ze źródła i ją zaktualizować, a datę w `przelaczniki.md` liczyć od dnia aktualizacji), co samo czeka na zgodę właściciela. W tych dwóch przypadkach najpierw wprowadź zmianę tam, gdzie reguła mieszka, a linie `bez-…` i `Zdjęte:` dopisz jako zapis daty i tego, co zmieniono (w `Zdjęte:` podaj plik i dawną wartość albo dawne brzmienie); bez zmiany w tamtym pliku linii nie dopisuj. Do tego linia w `DZIENNIK.md`, a następną zmianę dopiero po około 75 zadaniach.
4. **Fakty w `references/koszty.md`.** Sprawdź w aktualnej dokumentacji Anthropic ceny, nazwy modeli i czasy ważności zniżki, które ten plik podaje. Różnice zaproponuj właścicielowi jako poprawkę pliku; to poprawka faktów, nie zmiana reguły, więc nie wymaga przełącznika.
5. Zapisz przegląd jedną linią w `biuro/przeglad-regul.md`: data, model, którą regułę zaproponowano, co postanowił właściciel. Gdzie biura nie widać (chmura, skill wgrany jako wtyczka), zapisz tę linię w `DZIENNIK.md` projektu i podaj ją właścicielowi w odpowiedzi.
6. Po zdjęciu reguły w części sprawdzania zrób kalibrację (podrzucony błąd). Gdy trafność sprawdzającego spadła albo odsetek za pierwszym razem wyraźnie się pogorszył przy porównywalnej liczbie zadań, zaproponuj właścicielowi powrót reguły. Po jego zgodzie: jeśli zmiana była w `ustawienia.json` albo `sprawdzajacy.md`, najpierw przywróć tam dawną wartość albo brzmienie; potem w `przelaczniki.md` usuń linię `Zdjęte:`, a linię `- bez-<nazwa-reguły>: …` zastąp linią `- wraca-<nazwa-reguły>: włączone od RRRR-MM-DD` (data powrotu jest wtedy nową granicą dla miary i dla odstępu około 75 zadań); dopisz linię do `DZIENNIK.md`.

## Czego przegląd nie rusza

Te zasady nie kodują słabości modelu, tylko to, czyje są decyzje i co wolno zepsuć. Nie są kandydatami niezależnie od tego, jak dobry jest model:

- lista „Zawsze czeka na właściciela”;
- zakaz czytania plików z sekretami;
- to, że końca pracy nie orzeka jej autor (sprawdzający w osobnym kontekście, werdykt zapisuje on);
- kryteria odbioru spisane przed pracą i zakaz ich osłabiania w trakcie;
- stan w plikach;
- reguła „Zadania z danymi” — chroni poprawność danych w produktach właściciela, a nie zakłada słabości modelu.

Wolno natomiast proponować tańszy sposób spełnienia tych zasad (na przykład sprawdzającego na tańszym modelu — po kalibracji, która pokaże, że łapie podrzucone błędy).

## Rady, które źródła uznały za przestarzałe (stan na 2026-11-28)

Sprawdź przy przeglądzie, czy któraś nie wróciła do instrukcji projektu albo do zleceń:

- „pracuj dalej, nie przerywaj, nie leń się” — częściej powoduje nadmiar pracy, niż leczy przestój; działa sprawdzian do zaliczenia;
- WIELKIE LITERY i „to bardzo ważne” jako sposób na posłuch;
- „pomyśl głęboko” w treści zlecenia — głębokość namysłu ustawia się ustawieniem, nie słowami;
- pomocnicy uruchamiani tylko po to, żeby oszczędzać miejsce w kontekście głównej sesji;
- to samo zadanie oddane pomocnikowi „żeby wyszło lepiej” — pomocnik daje równoległość albo świeże spojrzenie, nie mądrzejszą odpowiedź;
- opis architektury i układu plików w stałych instrukcjach projektu, skoro agent odczyta je z kodu (lista rad do porzucenia w dokumentacji Claude Code).

## Na ile to pewne

Ze źródeł pochodzą dwie rzeczy: rada Anthropic, żeby przy nowym modelu zdejmować części obudowy po jednej i sprawdzać wynik, oraz rada z wystąpień z maja 2026 (znanych z maszynowych zapisów, niesprawdzonych przez człowieka), żeby mieć sprawdzian na własnych, prawdziwych zadaniach i puszczać go ponownie na każdym nowym modelu. Szczegółowego przepisu krok po kroku w przeczytanych materiałach nie znaleziono; kroki powyżej to własne złożenie tych rad z mechanizmami, które skill już ma (miara, kalibracja, przełączniki). Źródła i zastrzeżenia: raport z badania u autora skilla (poza wtyczką).
