# Wątek: kalendarz (podróż 07)
<!-- Brief pisze Archi. Wyko czyta tylko ten plik: wszystko, co ustalone, musi być tutaj. -->

## Brief
- **Cel:**
  - Z12: kalendarz kamieni milowych każdego projektu w dzienniku.
  - Z13: projekt w folderze innego projektu (zwzt w lukrum) nie podwaja commitów ani kosztów; zwzt nie ma „przed systemem pracy”.
- **Rodzaj:** trudny
- **Ustalone (nie sprawdzaj ponownie):**
  - **Format** `dokumentacja/Kalendarz.md` w projekcie (szablon dopisuje Archi, nie Ty):
    ```
    # Kalendarz
    <!-- Kamienie milowe projektu (najwyżej ok. 10). Pisze Archi. Linia: - RRRR-MM-DD · nazwa (· uwagi) -->
    - 2026-12-07 · Lekcja pilotażowa z nauczycielem WOS · Szkoła Przykładowa
    ```
    Linia bez daty albo z błędną datą jest pomijana. Uwagi są opcjonalne. Kolejność w pliku dowolna, sortujesz po dacie.
  - **generuj.py:**
    - nowa `czytaj_kalendarz(projekt) -> [{"data": "RRRR-MM-DD", "nazwa": str, "uwagi": str|None}]` (brak pliku daje `[]`);
    - nowy klucz `kalendarz` w `zbuduj()`;
    - schemat dopisz w `dokumentacja/podroze/01-dziennik/watek-generator.md`, sekcja ze schematem JSON (znajdź grepem `"commity"`).
  - **strona.html** (artifact dziennika; zachowaj CRLF, styl i tokeny kolorów, tryb ciemny, telefon 16 px marginesu):
    - **strona główna:** sekcja „Najbliższe terminy”, najbliższe 5 kamieni ze wszystkich projektów, data ≥ dziś. Każdy ma kropkę albo pasek w kolorze projektu, nazwę projektu, nazwę kamienia, datę i opis „dziś”, „jutro” albo „za N dni”. Bez kamieni sekcji nie ma. Miejsce: wysoko, zaraz pod nagłówkiem albo kafelkami stanu (wybierz sam, krótko uzasadnij w raporcie).
    - **strona projektu:** oś etapów (jak oś etapów na platformie konkursu: punkty na linii z datą i nazwą):
      - minione wyszarzone z ✓;
      - najbliższy przyszły wyróżniony;
      - przyszłe z „za N dni”.
      Na telefonie oś pionowa albo przewijana, bez poziomego przewijania strony. Bez kamieni nic nie pokazujesz.
    - Liczenie dni po dacie lokalnej przeglądarki (nie UTC).
  - **Z13, zagnieżdżone projekty:** w `projekty.yaml` zwzt ma `sciezka: Pulpit/lukrum/zwzt`, a lukrum `Pulpit/lukrum`, to samo repo.
    - Dziś `commity()` robi `git log --all` w obu (podwójnie), a `wpisy_projektu()` liczy sesje z cwd `...\lukrum\zwzt` także do lukrum (koszty podwójnie).
    - Zrób:
      - rodzic wie o podfolderach-projektach (wykryj po ścieżkach z rejestru projektów, który generuj już czyta; dopasuj do istniejącego przekazywania danych);
      - rodzic liczy commity z `-- . ":(exclude)<podfolder>"`, a dziecko commity `-- .` w swoim folderze (pathspec względem cwd);
      - `wpisy_projektu` dla rodzica pomija cwd dziecka (i jego worktree, jeśli są pod dzieckiem).
    - **`przed: false`** w `projekty.yaml` dla zwzt: w `koszty()` zamiast „przed” jest „poza” (decyzja szefa: zwzt „przed systemem pracy” liczyć jako „poza podróżą”). Pole opisz w komentarzu na górze `projekty.yaml`.
  - Testy `unittest` w `narzedzia/dziennik/testy/`:
    - parser kalendarza (dobre i złe linie, brak pliku);
    - zagnieżdżony projekt na prawdziwym tymczasowym repo git (commit w podfolderze liczy się tylko dziecku, poza nim tylko rodzicowi);
    - sesje dziecka nie trafiają do rodzica;
    - `przed: false`.
- **Decyzje szefa (01.12):**
  - widok na stronie głównej (najbliższe terminy) i w projekcie;
  - kamienie wpisywane ręcznie, nie z podróży ani zadań;
  - „nie może być ich za dużo”.
  Zob. `dokumentacja/Decyzje.md`.
- **Pliki do zmiany:** `narzedzia/dziennik/generuj.py`, `narzedzia/dziennik/strona.html`, `narzedzia/dziennik/testy/*`, `projekty.yaml`, `dokumentacja/podroze/01-dziennik/watek-generator.md` (schemat).
  **Nie ruszaj:** `szablony/`, `role/`, `skille/`, `zasady/`, `README.md`, reszta dokumentacji, pliki w `C:/Users/PC/Pulpit/lukrum` (tylko czytasz). Strony nie publikujesz, robi to Archi.
- **Gotowe, gdy:**
  - `python -X utf8 -m unittest discover -s narzedzia/dziennik/testy` daje OK;
  - `python -X utf8 narzedzia/dziennik/generuj.py --projekt lukrum` i `--projekt zwzt`: suma commitów z dni 30.11 i 01.12 w obu równa się `git -C C:/Users/PC/Pulpit/lukrum log --all` z tych dni (podaj liczby);
  - w `_robocze/dziennik/zwzt.json` w `koszty.role` nie ma `przed`;
  - kalendarz sprawdzony na danych próbnych: skopiuj projekt próbny do folderu tymczasowego z `Kalendarz.md` (3–4 kamienie, w tym miniony i dzisiejszy); `czytaj_kalendarz` daje poprawną listę.
- **Zrzuty ekranu:** nie (stronę obejrzy Archi po publikacji).
- **Dokumenty do poprawienia:** `narzedzia/dziennik/README.md` (kalendarz, zagnieżdżone projekty, `przed`).
- **Archi:** archi-cyberiada

## Raport
<!-- Pisze wyko na końcu. -->

**Stan: gotowe (Z12 i Z13).** Gałąź `worktree-podroz-07-kalendarz`, 3 commity (generator + testy + `projekty.yaml`; strona; dokumentacja + raport).

### Co zrobiono
- **`generuj.py`:** `czytaj_kalendarz(projekt)` (linia `- RRRR-MM-DD · nazwa (· uwagi)`, zła data lub brak daty pomijane, sortowanie po dacie, brak pliku → `[]`), klucz `kalendarz` w `zbuduj()`. Schemat dopisany w `watek-generator.md`.
- **Z13:** `podprojekty(projekt, rejestr)` wykrywa foldery projektów leżące w projekcie (po ścieżkach z `projekty.yaml`), `main()` przekazuje je do `zbuduj(zagniezdzone=…)`, a to do `commity`, `koszty`, `aktywnosc` i `wpisy_projektu(pomin=…)`. Sesje z cwd dziecka (i jego worktree) nie trafiają do rodzica.
- **`przed: false`:** `zbuduj(przed=…)` → `koszty()`: zamiast „przed” jest „poza”. Pole dla zwzt dodane w `projekty.yaml` i opisane w komentarzu na górze.
- **`strona.html`** (CRLF zachowane, tokeny kolorów i tryb ciemny bez zmian): sekcja „Najbliższe terminy” (5 najbliższych, pasek i kropka w kolorze projektu, nazwa projektu, nazwa kamienia, uwagi, data i „dziś”/„jutro”/„za N dni”; kliknięcie otwiera projekt; bez kamieni sekcji nie ma) oraz blok „Kalendarz” w projekcie (oś: minione szare z ✓, najbliższy wyróżniony wypełnioną kropką z obwódką, przyszłe z „za N dni”; od 720 px pozioma, na telefonie pionowa, bez poziomego przewijania strony). Dni liczone po lokalnej północy przeglądarki; po zmianie dnia strona sama się odświeża.
- **Miejsce sekcji terminów:** w Przeglądzie, zaraz pod kafelkami stanu, nad wykresami. „Czeka na Ciebie” zostaje pierwsze (wymaga decyzji szefa), terminy są drugą rzeczą, którą szef zobaczy, a ciężkie wykresy zaczynają się dopiero niżej.
- **README:** `narzedzia/dziennik/README.md` (kalendarz, projekty zagnieżdżone, `przed`).

### Odstępstwo od briefu (celowe)
Brief proponował `git log -- . ":(exclude)zwzt"` dla rodzica. Na prawdziwych danych sprawdziłem, że samo ograniczenie ścieżką gubi scalenia (commity merge bez zmian w plikach), a commit dotykający obu folderów liczy się dwa razy, więc suma nie równała się `git log --all` (30.11: 66 zamiast 67, 01.12: 15 zamiast 14). Dlatego rodzic liczy `git log --all` minus hasze commitów dotykających podfolderu (`git log --all -- <podfolder>`), a dziecko `-- .` w swoim folderze. Commit zmieniający oba foldery liczy się dziecku; scalenia zostają przy rodzicu. Projekt będący korzeniem repo (cyberiada) liczy dokładnie jak dotąd (bez `-- .`, ze scaleniami). Opisane w README dziennika; do wglądu Archiego.

### Dowody
- `python -X utf8 -m unittest discover -s narzedzia/dziennik/testy` → `Ran 120 tests in 14.270s` / `OK` (nowy plik `testy/test_kalendarz.py`, 11 testów: parser z dobrymi i złymi liniami i brakiem pliku; zagnieżdżone projekty na prawdziwym tymczasowym repo git ze scaleniem i wspólnym commitem; sesje dziecka i jego worktree nie trafiają do rodzica; `przed: false`. W `test_generuj.py` dopisany klucz `kalendarz` w teście schematu).
- Commity (`generuj.py --projekt lukrum` i `--projekt zwzt` vs `git log --all` w `C:/Users/PC/Pulpit/lukrum`):
  - 2026-11-30: lukrum 52 + zwzt 15 = **67**, git **67**
  - 2026-12-01: lukrum 4 + zwzt 10 = **14**, git **14**
- `_robocze/dziennik/zwzt.json`: `koszty.role` tylko `01` i `poza` (`grep -c '"przed"'` → `0`); lukrum nadal ma `przed`.
- Kalendarz na danych próbnych (kopia projektu próbnego w folderze tymczasowym, `Kalendarz.md`: kamienie sprzed 9 dni, dziś, za 6 dni, za 40 dni i zła linia): `czytaj_kalendarz` zwraca 4 wpisy posortowane (`2026-11-22 Start projektu`, `2026-12-01 Dzisiejszy kamień`, `2026-12-07 Lekcja pilotażowa` z uwagami `Szkoła Przykładowa`, `2027-01-10 Konkurs`); zła linia pominięta.
- Strona: `node --check` składni skryptu OK; test logiki z atrapą DOM (node): `norm` odrzuca złą datę i pusty tytuł, sekcja terminów daje 5 pozycji („dziś”, „jutro”, „za 2 dni”, „za 3 dni”, „za 6 dni”), projekt bez kamieni → `null` (nic nie rysuje), oś daje klasy `minal` / `najblizszy` / `przyszly`. Wyglądu w przeglądarce nie oglądałem (zrzutów nie robiłem, zgodnie z briefem): Archi obejrzy po publikacji.

### Do wiedzy Archiego
- Strony nie publikowałem. Plików `Kalendarz.md` w projektach jeszcze nie ma (szablon dopisuje Archi); do czasu wpisania kamieni strona nic nie pokaże.
- JSON-y z moich prób leżały w `_robocze/dziennik/` mojego worktree (poza gitem); po scaleniu trzeba je wygenerować od nowa w głównym repo i zapisać do bazy strony.
- Polecenie `rm -rf` w moim worktree zostało zablokowane, więc folder `_robocze/kalendarz/` (skrypty pomocnicze prób, poza gitem) zostaje do usunięcia razem z worktree.

### Propozycje
- Nie testowałem trzech poziomów zagnieżdżenia (rodzic pomija wszystkich potomków, więc powinno działać).
