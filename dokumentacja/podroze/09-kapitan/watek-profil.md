# Wątek: profil (podróż 09)
<!-- Brief pisze Klapek. Wyko czyta tylko ten plik: wszystko, co ustalone, musi być tutaj. -->

## Brief
- **Cel:** cyberiada w repo ma być „pusta”: nowa osoba (np. nauczyciel bez umiejętności kodowania) instaluje ją
  i dostaje system bez danych obecnego autora. Wszystko osobiste ląduje w lokalnym profilu `~/.cyberiada/`
  (poza gitem), który tworzy formularz w instalatorze. Ten wątek robi część w Pythonie (narzędzia, instalator).
  Teksty (`zasady/`, `role/`, `skille/`, `szablony/*.md` oprócz dwóch niżej, README, CLAUDE.md) robi równolegle Klapek.

- **Ustalone (umowa wspólna z Klapkiem, nie zmieniaj):**
  - Profil: `~/.cyberiada/` = `profil.yaml` (odpowiedzi z formularza + dane komputera), `preferencje.md`
    (wygenerowane z odpowiedzi), `projekty.yaml` (rejestr projektów, ten sam format co dziś `projekty.yaml` w repo).
  - W repo zostaje tylko przykład: `szablony/projekty.yaml` (pusty rejestr z komentarzami formatu, bez prawdziwych
    projektów, bez adresu dziennika) i `szablony/preferencje.md` (szablon, z którego instalator generuje preferencje).
    `projekty.yaml` z katalogu głównego repo i `zasady/preferencje.md` usuwasz z repo (`git rm`) dopiero, gdy
    instalator umie je przenieść (patrz migracja).
  - `~/.claude/rules` przestaje być dowiązaniem do `zasady/`: staje się zwykłym katalogiem z dowiązaniami
    `baza.md` → `<repo>/zasady/baza.md` i `preferencje.md` → `~/.cyberiada/preferencje.md`. Instalator zamienia stare
    dowiązanie na katalog (bez kasowania plików w repo!).
  - Instalator tworzy dowiązanie (junction na Windows) `~/.claude/cyberiada` → repo. Teksty ról i skilli będą
    pisały `~/.claude/cyberiada/narzedzia/...` zamiast `C:/Users/PC/cyberiada/...`.
  - `narzedzia/wspolne.py`: nowa stała `PROFIL = DOM / ".cyberiada"`; `rejestr()` czyta `PROFIL / "projekty.yaml"`
    (brak pliku → pusty rejestr, nie błąd). Wszystkie narzędzia biorą ścieżki z `wspolne.py` (`CYBERIADA`, `DOM`,
    `PROFIL`), nie z twardych `C:/Users/PC`.
  - Adres dziennika (dziś pole `dziennik:` w `projekty.yaml`) zostaje w `~/.cyberiada/projekty.yaml`. Brak adresu =
    dziennik wyłączony: hook po commicie (`dziennik/hook_commit.py`) i skrypty dziennika kończą się cicho, bez błędu.
  - Autor commitów: z `profil.yaml` (`github`); brak → zwykła konfiguracja gita. Jeśli jakieś narzędzie wpisuje
    `Tom-Wasko`, ma brać wartość z profilu.
  - Hooki w `narzedzia/klapek/ustawienia.json` i `narzedzia/wyko/ustawienia.json` mają dziś `C:/Users/PC/cyberiada/...`.
    Ścieżka ma być przenośna: użyj `~/.claude/cyberiada/...` jeśli hook to rozwinie (sprawdź próbą), inaczej
    `klapek.py`/`wyko.py` niech podstawiają ścieżkę przy starcie (np. generują plik ustawień w `~/.cyberiada/`).
  - `narzedzia/eksperyment/zadania.json` ma ścieżki do prywatnych projektów: zamień na przykład względny albo
    przenieś prawdziwy plik do `_robocze/` (poza gitem) i zostaw w repo `zadania.przyklad.json`.
  - Docstringi (`wyko.py`, `zuzycie.py`, `klapek.py`): przykłady bez prywatnych nazw projektów i bez `C:/Users/PC`
    (np. `klapek mojprojekt`).

- **Formularz w instalatorze** (`zainstaluj.ps1` → `narzedzia/instaluj.py`; tekst w konsoli, `input()`):
  - Uruchamia się, gdy nie ma `~/.cyberiada/profil.yaml`, albo z flagą `--profil` (odpowiedz jeszcze raz,
    poprzednie odpowiedzi jako domyślne). Z istniejącym profilem instalator nie pyta.
  - Najpierw 5–6 zdań opisu, prostym językiem: cyberiada to sposób pracy z Claude Code; Klapek to kierownik projektu,
    z którym rozmawiasz; wyko to wykonawcy, którym Klapek zleca większe kawałki; praca idzie „podróżami” (cel,
    kryteria, wykonanie, sprawdzenie); pamięć jest w plikach projektu, więc nic nie ginie między rozmowami;
    Ty decydujesz „co i po co”, Klapek „jak”.
  - Pytania (numerowane opcje, Enter = domyślna, pokazana w nawiasie):
    1. Język rozmowy: polski / angielski / język rozmówcy (domyślnie: język rozmówcy).
    2. Poziom techniczny: początkujący (prosty język bez żargonu, każde trudne słowo wyjaśnione, git schowany:
       wersje jako „wersja 3 z 18.12”) / średni / zaawansowany (język techniczny, git widoczny). Domyślnie: średni.
    3. Jak się do Ciebie zwracać (tekst; domyślnie „szef”).
    4. Samodzielność: Klapek pyta o więcej / zwykle (pyta o „co i po co”, „jak” decyduje sam) / decyduje sam o
       więcej. Domyślnie: zwykle.
    5. Subskrypcja: najpierw dostawca (Claude / inny: wpisz nazwę), potem plan (dla Claude: Pro / Max 5× / Max 20× /
       Team lub Enterprise / API płatne za tokeny / inny: wpisz). Zapis ogólny, do późniejszego użycia przez narzędzia
       (tempo, liczba wyko): `subskrypcja: {dostawca: claude, plan: max20}`.
    6. Nazwa konta GitHub (autor commitów), opcjonalnie (Enter = pomiń).
  - Zapis: `profil.yaml` (klucze po polsku, bez polskich znaków: `jezyk`, `poziom`, `zwracanie`, `samodzielnosc`,
    `subskrypcja`, `github`, plus `repo` = ścieżka repo i `komputer` = nazwa komputera) i `preferencje.md`
    wygenerowane z `szablony/preferencje.md` (krótkie: kim jest, jak mówić, jak pytać, język, git widoczny czy nie).
    Szablon piszesz Ty; ma mieć te same sekcje co dziś `zasady/preferencje.md`, ale bez treści osobistych.
  - Do testów: `--odpowiedzi <plik.yaml>` (odpowiedzi bez pytania) i `--dom <folder>` (udawany katalog domowy:
    wszystko, także `~/.claude`, idzie tam; **nie zmienia PATH, rejestru ani nie rozgłasza zmiany środowiska**).

- **Migracja dla obecnego autora:** `instaluj.py --przenies` (albo automatycznie przy pierwszym uruchomieniu, gdy
  w repo jest jeszcze stary `zasady/preferencje.md` / `projekty.yaml`, a profilu brak): kopiuje
  `zasady/preferencje.md` → `~/.cyberiada/preferencje.md` i `projekty.yaml` → `~/.cyberiada/projekty.yaml`,
  a `profil.yaml` tworzy formularzem (te same pytania; obecny autor odpowie sam, żadnych jego wartości w repo). Migracja nie
  kasuje plików w repo (to robi `git rm` w tym wątku). Na prawdziwym komputerze autora **nie uruchamiaj** instalatora
  ani migracji: zrobi to Klapek po scaleniu, za zgodą szefa. Testuj tylko z `--dom`.

- **Decyzje szefa** (`dokumentacja/Decyzje.md`, 2026-12-19): cyberiada domyślnie pusta; osobiste dane w lokalnym
  profilu poza gitem; formularz w instalatorze z pytaniami jak wyżej (bez pytań o pracę pod nieobecność, dziennik
  i pierwszy projekt); subskrypcja ogólnie (dostawca i plan), żeby później z niej korzystać.

- **Pliki do zmiany / utworzenia:** `narzedzia/instaluj.py`, `zainstaluj.ps1`, `narzedzia/wspolne.py`,
  `narzedzia/wyko.py`, `narzedzia/klapek.py`, `narzedzia/zuzycie.py`, `narzedzia/statusline.py` i `tryb.py`
  (jeśli mają ścieżki), `narzedzia/klapek/ustawienia.json`, `narzedzia/wyko/ustawienia.json`, `narzedzia/dziennik/*.py`
  i ich testy, `narzedzia/eksperyment/`, `szablony/projekty.yaml` (nowy), `szablony/preferencje.md` (nowy),
  `git rm projekty.yaml zasady/preferencje.md`, testy instalatora (np. `narzedzia/testy/test_instaluj.py`).
  **Nie ruszaj:** `zasady/baza.md`, `role/`, `skille/`, `szablony/watek.md`, `szablony/plan-podrozy.md`,
  `szablony/projekt/`, `README.md`, `CLAUDE.md`, `dokumentacja/` (oprócz raportu w tym pliku), `skrzynka.md`,
  `opis.txt`. Nie uruchamiaj instalatora bez `--dom`. Nie zmieniaj `~/.claude/settings.json` ani niczego w prawdziwym
  katalogu domowym.

- **Gotowe, gdy:**
  1. `python -X utf8 narzedzia/instaluj.py --dom <scratch> --odpowiedzi <plik>` tworzy `<scratch>/.cyberiada/profil.yaml`,
     `preferencje.md`, pusty `projekty.yaml`, `<scratch>/.claude/rules/{baza.md,preferencje.md}`,
     `<scratch>/.claude/cyberiada`; ponowne uruchomienie nie pyta i nic nie psuje; `--sprawdz --dom <scratch>` na zielono.
  2. To samo z odpowiedziami podanymi na stdin (sam formularz, bez `--odpowiedzi`) działa.
  3. Migracja w `--dom` z udawanym starym układem (stare dowiązanie `rules` → `zasady/`) daje katalog `rules`
     z dwoma dowiązaniami i przeniesione pliki.
  4. `grep -rnI "C:/Users/PC\|Tom-Wasko\|lukrum\|LUKRUM" narzedzia szablony zainstaluj.ps1` → zero wyników.
  5. Testy: `python -X utf8 -m pytest -q narzedzia` → wszystkie przechodzą (wynik w raporcie).
  6. `python -X utf8 narzedzia/wyko.py <ten plik> --pokaz` i `python -X utf8 narzedzia/klapek.py --pokaz` działają
     (z udawanym domem, w którym jest rejestr z jednym projektem).
- **Zrzuty ekranu:** nie.
- **Dokumenty do poprawienia:** nie (README robi Klapek); w raporcie opisz polecenia instalatora i flagi.
- **Klapek:** klapek-cyberiada

## Raport
<!-- Pisze wyko na końcu. -->
**Stan:** gotowe | częściowo | zablokowane
**Zmienione pliki:**
**Dowód:** `<komenda>` → `<ostatnie linie wyniku>`
**Decyzje, które podjąłem:**
**Pytania do szefa:**
**Propozycje (poza zakresem):**
**Commity:**
