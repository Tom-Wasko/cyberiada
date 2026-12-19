# dziennik
Panel stanu wszystkich projektów na claude.ai: https://claude.ai/artifact/5c5LeHX3ohn5qRanw6XyoT
(adres też w `projekty.yaml`, pole `dziennik`). Strona tylko pokazuje dane; źródłem prawdy jest dokumentacja
projektu (`Stan.md`, `Zadania.md`, `Decyzje.md`, `podroze/`), logi sesji (`zuzycie.py`) i git.

## Odświeżenie (robi Klapek swojego projektu)
1. Wygeneruj dane:
   `python -X utf8 ~/.claude/cyberiada/narzedzia/dziennik/generuj.py --projekt <nazwa>`
   (zapisuje `~/.claude/cyberiada/_robocze/dziennik/<nazwa>.json`).
2. Łatka: `python -X utf8 ~/.claude/cyberiada/narzedzia/dziennik/latka.py --projekt <nazwa>` wypisuje jedną
   operację z samymi zmianami od ostatniego wysłania (`merge`; pierwszy raz albo z `--pelny`: `set` całości;
   `{"brak_zmian": true}` = nic). Wyślij ją narzędziem `mcp__claude-artifacts__db_write` (slug = url strony),
   z `ifVersion` z poprzedniego zapisu (gdy odmówi, odmowa podaje aktualną wersję). Narzędzie bazy nie czyta
   plików z dysku, dlatego wysyłamy tylko zmiany. Baza scala słowniki w głąb, listy podmienia w całości.
3. W `Stan.md` wpisz puls: `Klapek żył: RRRR-MM-DD GG:MM`.

Każdy Klapek zapisuje tylko dokument swojego projektu. Strony nie publikuje się ponownie przy odświeżeniu.

## Na żywo (postęp)
Sesje wyko i Klapka mają hook `hook_commit.py` (PostToolUse, przez `--settings`: `narzedzia/wyko/ustawienia.json`,
`narzedzia/klapek/ustawienia.json`). Po każdym `git commit` hook podaje sesji gotowy zapis: `db_write` `set`,
dokument `postep/<nazwa sesji>`, pola `projekt, watek, rola, krok, commity, galaz, czas`. Klapek dodatkowo
generuje i zapisuje dokument projektu. Strona słucha obu kolekcji, więc zmiany widać bez odświeżania.

## Pytania do szefa
Sekcja „Czeka na szefa” w `Stan.md`; strona pokazuje je w „Czeka na Ciebie” jako listę (zwiniętą; rozwija się sama przy nowych sprawach).
Szef odpowiada w czacie Klapka, np. `cyberiada P1: A`. Format:
```
- P1: Treść pytania?
  - A: opcja (rekomendowane)
  - B: opcja
- Zwykła sprawa bez opcji (bez przycisku).
```

## Kalendarz (kamienie milowe)
Ręcznie, w `dokumentacja/Kalendarz.md` projektu (najwyżej ok. 10 linii; pisze Klapek):
```
# Kalendarz
- 2026-12-07 · Lekcja pilotażowa z nauczycielem WOS · Szkoła Przykładowa
```
Linia: `- RRRR-MM-DD · nazwa` i opcjonalnie `· uwagi`; kolejność dowolna (generator sortuje po dacie), linie bez
daty albo z błędną datą są pomijane. Strona pokazuje „Najbliższe terminy” (5 najbliższych ze wszystkich projektów,
pod kafelkami w Przeglądzie) i w projekcie oś etapów (minione z ✓, najbliższy wyróżniony). Dni liczy po dacie
lokalnej przeglądarki. Bez kamieni nie pojawia się nic.

## Projekt w folderze innego projektu
Gdy `sciezka` projektu leży w folderze innego (podprojekt w projekcie, to samo repo), generator wykrywa to z `projekty.yaml`:
rodzic nie liczy commitów dotykających podfolderu ani sesji z cwd w podfolderze (z jego worktree), dziecko liczy
commity tylko ze swojego folderu. Commit zmieniający oba foldery liczy się dziecku, scalenia (bez zmian w plikach)
zostają przy rodzicu, więc suma obu projektów równa się `git log --all`.

## Pole `przed` w `projekty.yaml`
`przed: false` = praca sprzed pierwszej podróży projektu wchodzi w koszty jako „poza podróżą”, nie „przed systemem
pracy” (np. podprojekt). Bez pola: jak dotąd („przed”; sama cyberiada go nie ma).

## Pole `program` i kolor `lawenda`
`program: <nazwa>` w `projekty.yaml` łączy projekty w grupę (np. Levas: mojprojekt, revas, podprojekt). Generator zapisuje je
w JSON jako `program` (tekst albo `null`). Strona tylko grupuje: klocki projektów i boczne menu stoją pod nagłówkiem
programu (kolejność programów wg pierwszego projektu, projekty bez programu na końcu pod „Inne”), bez żadnych sum.
Gdy nikt nie ma programu, strona wygląda jak dawniej. Dodatkowy kolor projektu `lawenda` (obok szmaragd, kosmos, amarant).

## Pliki
- `hook_commit.py`: hook po commicie (zapis postępu).
- `generuj.py`: składa JSON projektu (w tym `kalendarz`) (schemat: `dokumentacja/podroze/01-dziennik/watek-generator.md`).
- `strona.html`: strona (baza `db`, kolekcja `projekty`; strona tylko czyta, zapisuje admin).
- `testy/`: `python -X utf8 -m unittest discover -s narzedzia/dziennik/testy`.
