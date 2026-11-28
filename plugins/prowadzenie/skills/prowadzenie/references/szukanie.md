# Tryb „szukanie” — rozwiązania nieoczywiste

Uruchamiany na słowo właściciela („szukaj nieszablonowo”, „tryb szukania”) albo samodzielnie, raz na zadanie, gdy praca nad zadaniem utknie (warunki w punkcie „4. Poprawki i koniec” w `SKILL.md`). Nigdy w nocnym przebiegu i nigdy bez takiego powodu: uruchamia kilku pomocników naraz, więc kosztuje wyraźnie więcej niż zwykła sesja, i nie jest pracą do sprawdzenia, tylko przygotowaniem decyzji.

Dlaczego osobny tryb. Tryb „praca” zbiega do jednego celu. Pomysły modeli mocno się powtarzają: w jednym badaniu z 4000 wygenerowanych pomysłów tylko około 200 było niepowtarzalnych. Podkręcanie losowości daje mało (jedno badanie, którego szczegóły znane są tu tylko ze streszczenia). Szerokość daje dopiero układ: wielu kandydatów powstających osobno, oceniający inny niż autor, tania próba na rzeczywistości, wybór przez człowieka.

## Kroki

1. **Postaw problem.** Zapisz `prowadzenie/szukanie-<data>-<nazwa>.md`: co ma się poprawić i dla kogo, po czym poznamy „lepiej” (liczba, jeśli istnieje: czas, koszt, trafność na znanych danych), czego zmienić nie wolno. Jeżeli nie umiesz tego spisać, dopytaj właściciela, zanim cokolwiek uruchomisz. **Gdy w repozytorium nie ma katalogu `prowadzenie/`, nie zakładaj go** — prowadzenie zakłada się wyłącznie trybem „start”. Plik szukania zapisz wtedy w katalogu tymczasowym sesji, nie w repozytorium, i podaj właścicielowi jego pełną ścieżkę; wpisu do `DZIENNIK.md` z kroku 9 nie ma.
2. **Spisz odpowiedzi domyślne.** Trzy–pięć rozwiązań, które każdy zaproponowałby od ręki. Są punktem odniesienia: kandydat musi być od nich wyraźnie inny albo wyraźnie lepszy.
3. **Powiedz właścicielowi cenę.** Jednym zdaniem: ilu pomocników uruchomisz. Domyślnie czterech generujących i jeden krytyk. W szukaniu samodzielnym zapisz to zdanie w „Przebiegu” zadania i nie czekaj na odpowiedź.
4. **Kandydaci powstają osobno.** Uruchom pomocników równolegle, każdego w osobnym kontekście (wzór zlecenia: `references/zlecenie.md`, „niczego nie zmieniaj, tylko czytaj”). Żaden nie widzi pracy pozostałych: w jednym badaniu gęsta dyskusja agentów zawężała pole pomysłów, a inne badania, znane tu tylko ze streszczeń, wskazują w różne strony, więc bezpieczniej łączyć dopiero przy ocenie. Każdy startuje z innego miejsca, na przykład:
   - bez żadnej z odpowiedzi domyślnych (lista z kroku 2 jako zakazana);
   - z ostrym ograniczeniem (dziesięć razy taniej, bez nowego kodu, w jeden dzień);
   - przez przeniesienie z innej dziedziny (jak ten sam kłopot rozwiązuje logistyka, bank, biblioteka);
   - od odwrócenia założenia (co, gdyby tego kroku w ogóle nie było; co musiałoby być prawdą, żeby problem zniknął).
   
   Każdego poproś o pięć propozycji, w tym mało typowe, z oceną przy każdej, na ile jest typowa, i z jednym zdaniem „po czym poznamy, że to nie działa”. Gdy dostępne są różne modele, daj pomocnikom różne: w badaniu pule pomysłów od różnych dostawców modeli mniej się powtarzały. Czy to samo dają różne modele jednego dostawcy, nie wiadomo — pomiaru nie znaleziono, więc traktuj to jako tani dodatek, nie jako warunek. Generatorom i krytykowi nie dawaj najtańszego modelu, także wtedy, gdy przełącznik `koszty` jest wyłączony: to praca wymagająca, nie zbieranie danych.
5. **Odsiej powtórki.** Zrób to sam. Zostaw to, co różni się mechanizmem, nie słowami. Spodziewaj się, że większość się powtórzy.
6. **Najtańsza próba obalenia.** Przy każdym pozostałym kandydacie zapisz, co najtaniej pokazałoby, że nie zadziała. Próby, które trwają minuty i nie dotykają niczego z listy „Zawsze czeka na właściciela” (odczyt danych, które projekt już ma, mały pomiar, szkic na gałęzi roboczej), wykonaj; pozostałe opisz i zostaw właścicielowi. Kandydat, który przeszedł próbę, jest wart więcej niż trzy ładnie opisane: pomysły modeli oceniane na papierze wypadają dużo lepiej niż po wykonaniu.
7. **Krytyk w osobnym kontekście.** Jeden nowy pomocnik dostaje problem, kandydatów i wyniki prób — bez informacji, skąd który pochodzi — i porównuje ich parami. Służy do odsiania słabych, nie do wskazania zwycięzcy: w jednym badaniu modele zgadzały się z ekspertami co do „najlepszego” mniej więcej w połowie przypadków.
8. **Wybiera właściciel.** Przedstaw dwóch–trzech: co to jest, czym różni się od odpowiedzi domyślnych, co pokazała próba, ile kosztuje spróbowanie i jak to cofnąć. Dodaj rekomendację. Obok pokaż najlepszą odpowiedź domyślną — czasem wygrywa ona i to też jest wynik. W szukaniu samodzielnym wybierasz sam, tylko na warunkach z punktu „4. Poprawki i koniec” w `SKILL.md`; wybór zapisz jak każdą decyzję bez właściciela (zob. „Decyzja odwracalna” w `SKILL.md`): w „Przebiegu” zadania i jedną linią w `STAN.md`, w części „Decyzje podjęte bez właściciela” — data, co wybrałeś, dlaczego, druga możliwość, jak cofnąć.
9. **Dalej zwykłym trybem.** Wybrany kierunek staje się zadaniem z kryteriami (tryb „praca”); w szukaniu samodzielnym — nowym podejściem w tym samym zadaniu, z tymi samymi kryteriami. W projekcie z prowadzeniem dopisz linię do `DZIENNIK.md`: szukanie, ilu kandydatów, co wybrano. Odrzuconych zostaw w pliku szukania z powodem — za pół roku ktoś zaproponuje to samo.

## Granice

- Tryb niczego nie wdraża i nie zmienia pilnowanych katalogów poza próbami na gałęzi roboczej; próbę, która zostawia ślad, cofnij.
- Nie zapisuje werdyktu bramki, więc sam nie wchodzi do miary. Szukanie samodzielne zmienia jednak przebieg zadań, dlatego należy do granicy miary z 2026-11-28 (zob. „Miara” w `SKILL.md`).
- Nowy kierunek, źródło danych albo wydatek, który z niego wyniknie, nadal czeka na właściciela. W szukaniu samodzielnym kandydat wychodzący poza cel zadania jest właśnie takim nowym kierunkiem.

## Na ile to pewne

Układ „wielu kandydatów → osobny oceniający → próba → powtórka” pochodzi z systemów, które dały nowe wyniki naukowe, a liczby o różnorodności — z badań nad pomysłami naukowymi i produktami konsumenckimi. Dla decyzji w oprogramowaniu i w firmie nie znaleziono żadnego pomiaru. Starty z kroku 4 są udokumentowane nierówno: to, że różne ograniczenia i role podnoszą różnorodność, ma pomiar (jedno badanie, znane z abstraktu); dla przeniesienia z innej dziedziny są dwa badania z dodatnim wynikiem, znane tu tylko ze streszczeń; dla odwrócenia założenia pomiaru nie znaleziono. To rozsądne sposoby na różne punkty wyjścia, nie udowodniona metoda. Źródła: raport z badania u autora skilla (poza wtyczką).
