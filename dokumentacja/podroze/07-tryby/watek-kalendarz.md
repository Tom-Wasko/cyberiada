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
    - 2026-12-07 · Lekcja pilotażowa z nauczycielem WOS · NLO Altum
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
