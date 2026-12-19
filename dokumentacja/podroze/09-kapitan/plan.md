# Podróż 09: kapitan
Start: 2026-12-16 · tryb: komp · gałąź: `main`
Zadania: Z20, Z21, Z22, Z23, Z25, Z26

## Cel
Nauczyciel szefa (Kapitan) chce „narzędzia do tworzenia projektów z AI” bez umiejętności kodowania.
Analiza, jak cyberiada może mu służyć, i krótka prezentacja na spotkanie 17.12.

## Kryteria sukcesu (zatwierdzone przez szefa)
- [x] analiza poziomu „kapitan” gotowa
- [x] PDF 6–8 slajdów u szefa
- [x] ściąga z pytaniami gotowa
- [x] repo bez odniesień do szefa (grep pusty)
- [x] formularz w instalatorze tworzy profil (próba w pustym katalogu domowym)
- [x] u szefa po migracji wszystko działa jak przedtem
- [x] Klapek odpowiada w języku rozmówcy
- [x] szef ręcznie sprawdził instalację (Z25)
- [x] klapek pyta o aktualizację, gdy jest nowa wersja (Z26)

## Wątki
| Wątek | Kto | Plik | Stan |
|---|---|---|---|
| analiza (Z20) | Klapek | `analiza.md` | gotowy |
| prezentacja (Z21) | Klapek | `prezentacja.html` (PDF i zrzuty dziennika: `_robocze/kapitan/`), `sciaga.md` | gotowy |
| profil (Z22, Z23) | wyko | `watek-profil.md` | scalony 19.12 |
| teksty (Z22) | Klapek | zasady, role, skille, szablony, README, CLAUDE.md, dokumentacja | gotowy |

Ciąg dalszy od 19.12: pusta cyberiada (profil `~/.cyberiada/`, repo bez danych szefa) i formularz w instalatorze.

## Podsumowanie
Zamknięta 2026-12-19 (szef).
- **Zrobione:** Z20 analiza, Z21 prezentacja PDF i ściąga (spotkanie 17.12), Z22 pusta cyberiada (profil `~/.cyberiada/`,
  repo bez danych szefa, język rozmówcy), Z23 formularz w instalatorze, Z25 instalator na dwuklik `zainstaluj.bat`
  (sprawdzony przez szefa od zera), Z26 aktualizacja przy starcie `klapek`.
- **Odłożone:** Z24 inne subskrypcje (Zaplanowane).
- **Koszt (od 16.12):** ważone ok. 8,2 mln tokenów (Klapek Opus 7,6 mln, wyko Sonnet 0,6 mln).
