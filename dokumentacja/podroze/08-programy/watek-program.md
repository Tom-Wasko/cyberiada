# Wątek: program (podróż 08)
<!-- Brief pisze Archi. Wyko czyta tylko ten plik: wszystko, co ustalone, musi być tutaj. -->

## Brief
- **Cel:** Z14: program jako poziom nad projektami w dzienniku. Na stronie lista projektów jest zgrupowana pod nagłówkami programów. Trurl dostaje kolor `lawenda`.
- **Rodzaj:** średni
- **Ustalone (nie sprawdzaj ponownie):**
  - **`projekty.yaml`:**
    - nowe pole `program: <nazwa wyświetlana>`. Opisz je w komentarzu na górze, w tym samym stylu co inne pola.
    - Wartości: lukrum, revas, zwzt → `program: Levas`; cyberiada, trurl → `program: cyberiada`.
    - Wpis `trurl` już jest (dopisał go Archi). Folder `C:/Users/PC/trurl` Archi zakłada równolegle, więc w trakcie Twojej pracy może go jeszcze nie być.
    - Pole `archi:` zostaw, nie dotyczy Ciebie.
  - **`generuj.py`:**
    - klucz `program` (str albo null) w JSON projektu (`zbuduj()`), czytany z rejestru tak jak `kolor`;
    - `lawenda` dopisz do `KOLORY_DODATKOWE`;
    - schemat dopisz w `dokumentacja/podroze/01-dziennik/watek-generator.md` (sekcja ze schematem JSON, znajdź grepem `"kalendarz"`).
  - **`strona.html`** (zachowaj CRLF, styl, tokeny kolorów, tryb ciemny, telefon z marginesem 16 px):
    - token `--lawenda` w jasnym motywie (lekka lawenda, np. ok. `#8b7fd4`) i w ciemnym (jaśniejsza, np. ok. `#b3a8f0`) we wszystkich trzech blokach `:root`;
    - kolor musi przejść przez walidację tak jak inne (regex w `kolorProjektu` i w generuj);
    - kontrast i odróżnialność od `kosmos` (#7c3aed) sprawdź skryptem walidatora dataviz, jeśli go masz; inaczej wybierz rozsądnie i opisz.
    - **Grupowanie, tylko porządek i nagłówki, bez sum (decyzja szefa):**
      - w sekcji „Projekty” klocki (`#klocki`) i karty (`#projekty`) zgrupowane pod nagłówkiem programu (mały nagłówek, np. h3 lub h5 w stylu strony);
      - kolejność programów: po kolejności pierwszego projektu w danych;
      - projekty bez programu na końcu, bez nagłówka (albo „Inne”, gdy są też programy);
      - gdy nikt nie ma programu, strona wygląda jak dziś;
      - boczna nawigacja `#skok` też grupuje projekty pod nazwą programu (mały szary podpis nad grupą), na telefonie w poziomym pasku wystarczy kolejność;
      - inne miejsca (wykresy, Najbliższe terminy, pracownicy) bez zmian.
  - **Testy** `unittest` w `narzedzia/dziennik/testy/`:
    - `program` w JSON (jest / brak → null);
    - `lawenda` akceptowany;
    - klucz w teście schematu.
- **Decyzje szefa (02.12):**
  - program to tylko grupowanie listy, bez sum;
  - Levas: lukrum, revas, zwzt;
  - cyberiada: cyberiada, trurl;
  - kolory Trurla: lekka lawenda i krem.
  Zob. `dokumentacja/Decyzje.md`.
- **Pliki do zmiany:** `projekty.yaml` (tylko komentarz i pola `program`), `narzedzia/dziennik/generuj.py`, `narzedzia/dziennik/strona.html`, `narzedzia/dziennik/testy/*`, `narzedzia/dziennik/README.md`, `dokumentacja/podroze/01-dziennik/watek-generator.md` (schemat).
  **Nie ruszaj:** `narzedzia/dziennik/hook_commit.py` (zmienia go Archi w wątku zapis), `narzedzia/archi.py`, `szablony/`, `role/`, `skille/`, `zasady/`, reszta dokumentacji, pliki poza repo cyberiady (tylko czytasz). Strony nie publikujesz, robi to Archi.
- **Gotowe, gdy:**
  - `python -X utf8 -m unittest discover -s narzedzia/dziennik/testy` daje OK;
  - `generuj.py --projekt lukrum` daje `"program": "Levas"`, a `--projekt cyberiada` daje `"program": "cyberiada"` (podaj grep);
  - strona: `node --check` dla skryptu oraz test logiki grupowania z atrapą danych (jak w wątku 07/kalendarz): dwa programy plus projekt bez programu dają poprawną kolejność i nagłówki.
- **Zrzuty ekranu:** nie (Archi obejrzy po publikacji).
- **Dokumenty do poprawienia:** `narzedzia/dziennik/README.md` (pole `program`, kolor `lawenda`).
- **Archi:** archi-cyberiada

## Raport
<!-- Pisze wyko na końcu. -->

**Zrobione (Z14):**
- `projekty.yaml`: pole `program` (komentarz + wartości: lukrum/revas/zwzt = Levas, cyberiada/trurl = cyberiada); komentarz o kolorze uzupełniony o lawendę.
- `generuj.py`: klucz `program` (tekst albo null), `lawenda` w `KOLORY_DODATKOWE`.
- `strona.html` (CRLF zachowane): `--lawenda` (#8b7fd4 jasny, #b3a8f0 ciemny) w 3 blokach `:root`, regex koloru; funkcja `grupujProgramy(P)`; klocki pod nagłówkami h5; karty w tej samej kolejności; w menu bocznym szary podpis programu (na telefonie ukryty, wystarczy kolejność); bez programów strona wygląda jak dawniej.
- Karty projektów są pokazywane po jednej (nie ma listy), więc nagłówek programu dałem jako chip „Program: …” w karcie zamiast nagłówka nad kartami. Do decyzji Archiego, czy to wystarczy.
- Kolejność grup liczona po sortowaniu alfabetycznym projektów (tak jak dane trafiają do renderu): cyberiada, Levas.
- Walidatora dataviz nie uruchamiałem: lawenda (odcień ok. 250°, jasna) różni się od kosmosu (#7c3aed, nasycony fiolet) jasnością i nasyceniem; kolory też mają obok kropkę i nazwę, więc nie polegają tylko na kolorze.
- Dokumenty: `narzedzia/dziennik/README.md`, schemat w `watek-generator.md`.

**Dowody:**
- `python -X utf8 -m unittest discover -s narzedzia/dziennik/testy` → `Ran 121 tests in 12.988s` / `OK` (w tym nowe `test_program.py`: grupowanie w node z atrapą: dwa programy + projekt bez → cyberiada, Levas, Inne; oraz `TestProgram`, `lawenda`, klucz w schemacie).
- `generuj.py --projekt lukrum` → `"program": "Levas"`; `--projekt cyberiada` → `"program": "cyberiada"`.
- `node --check` skryptu ze `strona.html` → kod 0.

**Propozycje:** brak.
