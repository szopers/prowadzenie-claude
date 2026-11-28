# prowadzenie — skill do Claude Code

Skill (dostarczany jako wtyczka Claude Code), który zamienia pojedyncze sesje w ciągłą, sprawdzaną pracę nad projektem. Teksty skilla są po polsku.

## Na czym polega

- **Kryteria odbioru przed pracą.** Każde zadanie dostaje plik z celem i sprawdzalnymi kryteriami, spisany zanim ruszy praca.
- **Wykonawca i niezależny sprawdzający.** Sesja prowadząca nie wykonuje zadania sama: zleca je agentowi `wykonawca`, a wynik ocenia agent `sprawdzajacy` w osobnym kontekście — widzi tylko plik zadania i zmianę, bez rozumowania autora. Werdykt zapisuje on, nie autor.
- **Bramka końca pracy.** Reguła Stop nie pozwala zakończyć pracy, gdy pilnowane pliki zmieniły się ponad próg, a nie ma werdyktu dla dokładnie tego stanu.
- **Samodzielność tam, gdzie da się cofnąć.** To, co odwracalne, agent robi i zapisuje; o rzeczy nieodwracalne (wydanie, wydatki, wysyłka na zewnątrz, usuwanie danych) pyta właściciela.
- **Zadania z danymi.** Zadanie, które pobiera albo przetwarza dane, musi mieć kryteria kompletności: liczbę rekordów porównaną z liczbą niezależną od programu i od usługi wydającej dane, pokrycie, bilans odrzuconych rekordów i próbkę sprawdzoną w źródle.
- **Stan trwalszy niż sesja.** `prowadzenie/` w repozytorium projektu: stan, dziennik, zadania, notatki z sesji, brudnopis i pamięć stała, porządkowana osobnym przeglądem.
- **Koszty, szukanie nieoczywistych rozwiązań, przegląd reguł przy nowym modelu** — w `skills/prowadzenie/references/`.

## Instalacja

W Claude Code:

```
/plugin marketplace add szopers/prowadzenie-claude
/plugin install prowadzenie@szopers
```

Druga komenda otwiera wtyczkę w panelu `/plugin`, gdzie potwierdzasz instalację. Z terminala, bez panelu: `claude plugin marketplace add szopers/prowadzenie-claude`, a potem `claude plugin install prowadzenie@szopers`.

Potem w repozytorium projektu powiedz „załóż prowadzenie” — skill założy katalog `prowadzenie/` i opisze, co zrobił.

Wymagania: `git` i Python 3 dostępny jako `python` (z tej nazwy korzystają reguły startu sesji i końca pracy). Sprawdzane na Windows z Git Bash.

## Zawartość

```
.claude-plugin/marketplace.json
plugins/prowadzenie/
  .claude-plugin/plugin.json
  agents/sprawdzajacy.md       niezależny sprawdzający
  agents/wykonawca.md          wykonawca jednego zadania
  hooks/hooks.json             reguły startu sesji i końca pracy
  skills/prowadzenie/
    SKILL.md
    references/                zlecenie, koszty, szukanie, przegląd reguł, procedura gita wykonawcy
    scripts/                   bramka.py, stan.py, miara.py
```

## Licencja

MIT — zob. [LICENSE](LICENSE).
