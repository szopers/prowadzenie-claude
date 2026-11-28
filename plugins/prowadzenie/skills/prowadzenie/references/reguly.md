# Reguły

Ta kopia skilla jest częścią wtyczki: reguły startu sesji i końca pracy przychodzą razem z wtyczką
(`hooks/hooks.json`) i działają w każdym projekcie, w którym wtyczka jest włączona. Projekt bez
katalogu `prowadzenie/` jest dla nich przezroczysty. Tych dwóch reguł nie dopisuj do
`.claude/settings.json` projektu — uruchamiałyby się dwa razy. Reguły odmawiające odczytu plików
z sekretami (sekcja „Klucze i sekrety” w `SKILL.md`) dopisuje się do tego pliku jak zwykle,
po zgodzie użytkownika.

Wyłączanie w jednym projekcie: pusty plik `prowadzenie/WYLACZ`.
