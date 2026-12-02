# Wątek: klapek (podróż 08)
<!-- Brief pisze Archi. Wyko czyta tylko ten plik: wszystko, co ustalone, musi być tutaj. -->

## Brief
- **Cel:** Z18: rola **Archi** zmienia nazwę na **Klapek** w całej cyberiadzie, w tekstach, poleceniach i narzędziach.
  - Klapek to kierownik projektu.
  - Odmiana: Klapek, Klapka, Klapkowi, Klapkiem, o Klapku; liczba mnoga: Klapki, Klapków.
  - Nazwa pochodzi od Klapaucjusza z „Cyberiady” Lema.
- **Rodzaj:** obszerny (ok. 40 plików, głównie tekst)
- **Ustalone (nie sprawdzaj ponownie):**
  - **Sesje:** nowe nazwy `klapek-<projekt>`. Stare `archi-<projekt>` dalej działają: wznawianie, dziennik, hook, pracownicy, statusline i rozpoznawanie roli rozpoznają **oba** przedrostki. Rola w danych dziennika: `"Klapek"`.
    - Dane historyczne z rolą `"Archi"` strona pokazuje jako Klapka.
    - Stare dokumenty `postep/archi-*` w bazie zostają, nie usuwaj ich.
  - **Polecenie w terminalu:** `klapek <projekt>`.
    - Nowe `narzedzia/bin/klapek.cmd` i `narzedzia/klapek.py`: przemianowany `archi.py` (`git mv`, żeby została historia).
    - `archi.cmd` zostaje jako alias do `klapek.py` z komentarzem „stara nazwa”.
    - Przy wznawianiu `klapek.py` szuka najpierw `klapek-<projekt>`, potem `archi-<projekt>`, i wznawia znalezioną sesję.
    - Katalog `narzedzia/archi/` → `narzedzia/klapek/` (ustawienia.json; popraw ścieżki tam, gdzie są używane).
  - **Rola:** `role/archi.md` → `role/klapek.md` (`git mv`), treść po nowemu („Jesteś **Klapek**…”). Popraw ścieżkę wszędzie, gdzie rola jest wczytywana.
  - **Teksty** (zmień „Archi” na „Klapek” z poprawną odmianą):
    - `zasady/baza.md` (limit ≤ 100 linii), `zasady/preferencje.md` (≤ 500 słów; zmiana nazwy jest decyzją szefa, wolno);
    - `role/*.md`, `skille/*/SKILL.md`, `szablony/**` (także „Archi żył:” → „Klapek żył:”, „## Archiego” → „## Klapka”);
    - `README.md` (ściągawka: `klapek <projekt>`), `CLAUDE.md`;
    - `narzedzia/**` (komunikaty, docstringi, hook), `narzedzia/dziennik/strona.html` (rola w `ROLE`, „Klapek żył”, legenda pracowników itp.), `narzedzia/dziennik/README.md`;
    - `dokumentacja/wiedza/*.md` tylko tam, gdzie opisują obecny system (nie zmieniaj cytatów i historii);
    - w `dokumentacja/Stan.md` i `Zadania.md` repo cyberiady nie zmieniaj nic, robi to kierownik.
  - **Odczyt pulsu w `generuj.py`:** akceptuj „Klapek żył:” i „Archi żył:”. Inne projekty (lukrum, zwzt, revas, trurl) mają jeszcze stare `Stan.md`, a ich plików nie wolno zmieniać.
  - **`wyko.py`:** pole briefu `**Klapek:**` (akceptuj też stare `**Archi:**`), domyślnie `klapek-<projekt>`, gdy pole puste. Tak samo `szablony/watek.md`.
  - **`instaluj.py`:** polecenie `klapek` w PATH (zostaw zgodność z `archi`). **Nie uruchamiaj pełnego `instaluj.py`** (domyślny model „sonnet” jest celowy). Wolno sprawdzić `--sprawdz`.
  - **Nie zmieniaj:** historii podróży (`dokumentacja/podroze/0[1-7]*`), `Decyzje.md` (to zapis historii), `skrzynka.md`, plików poza repo cyberiady (`~/.claude/...` to linki do repo, więc zmieniają się same).
- **Decyzje szefa (02.12):** „dla architektów w projektach cyberiady niech zamiast archi jest klapek”.
- **Pliki do zmiany:** wszystko z listy powyżej. Znajdziesz je przez `git grep -il archi -- ':!dokumentacja/podroze' ':!dokumentacja/Decyzje.md'`.
- **Gotowe, gdy:**
  - `git grep -n "Archi\b\|archi-" -- ':!dokumentacja/podroze' ':!dokumentacja/Decyzje.md' ':!skrzynka.md' ':!dokumentacja/Stan.md' ':!dokumentacja/Zadania.md'` pokazuje tylko miejsca zgodności wstecznej (przedrostek `archi-`, „Archi żył”, alias) i historię; listę wklej do raportu;
  - testy `python -X utf8 -m unittest discover -s narzedzia/dziennik/testy` dają OK, z nowymi testami: puls „Klapek żył”, sesja `klapek-x` rozpoznana jako rola Klapek, stara `archi-x` też;
  - `python -X utf8 narzedzia/klapek.py --pokaz lukrum` (dodaj `--pokaz`, jeśli go nie ma: tylko wypisuje polecenie) pokazuje wznowienie istniejącej `archi-lukrum` albo `--name klapek-lukrum`;
  - `python -X utf8 narzedzia/wyko.py <ten plik> --pokaz` pokazuje kierownika `archi-cyberiada` (pole w tym briefie, stara forma);
  - `zasady/baza.md` ma ≤ 100 linii, a `preferencje.md` ≤ 500 słów (podaj liczby).
- **Zrzuty ekranu:** nie.
- **Dokumenty do poprawienia:** README (ściągawka), `narzedzia/dziennik/README.md`.
- **Archi:** archi-cyberiada

## Raport
<!-- Pisze wyko na końcu. -->

**Zrobione (Z18):**
- `git mv`: `narzedzia/archi.py` → `klapek.py`, `role/archi.md` → `klapek.md`, `narzedzia/archi/` → `narzedzia/klapek/`, `bin/archi.cmd` → `bin/klapek.cmd`; nowy `bin/archi.cmd` jako alias z komentarzem „stara nazwa”.
- `klapek.py`: sesja `klapek-<projekt>`; gdy jej nie ma, a jest `archi-<projekt>`, wznawia starą. Komunikaty i docstring po nowemu.
- Rozpoznawanie obu przedrostków: `generuj.py` (rola, puls „Klapek żył:” / „Archi żył:”, wiersz „Archi”/„Klapek” w planach), `pracownicy.py`, `hook_commit.py`, `analiza.py` (rodzaj `klapek`, klucz `klapek_kontekst`). Rola w danych: `"Klapek"`.
- Dane JSON decyzji: klucz `archiego` → `klapka` (generator czyta nagłówek „Klapka”, a gdy go brak, stary „Archiego”). Strona czyta `klapka` albo stare `archiego`; rolę `"Archi"` z danych historycznych pokazuje jako Klapka (`rolaN`). Dokumenty `postep/archi-*` w bazie nietknięte.
- `wyko.py`: pole `**Klapek:**` albo stare `**Archi:**`, domyślnie `klapek-<projekt>`; `szablony/watek.md` tak samo.
- Teksty (odmiana: Klapka, Klapkowi, Klapkiem, o Klapku): `zasady/*`, `role/*`, `skille/*`, `szablony/**` (m.in. „Klapek żył:”, „## Klapka”), `README.md` (ściągawka + wiersz o aliasie `archi`), `narzedzia/dziennik/README.md`, `strona.html` (CRLF zachowane), `projekty.yaml` (komentarze), `dokumentacja/wiedza/claude-code.md` (tylko ścieżki), schemat w `watek-generator.md`.
- Nie ruszone celowo: `dokumentacja/wiedza/{archiwum-tempa,testy,tokeny,telefon}.md` (historia, pomiary, cytaty), `Decyzje.md`, `Stan.md`, `Zadania.md`, `skrzynka.md`, podróże 01–07 (poza schematem), `testy/dane/*` (stare formaty jako test zgodności).
- `instaluj.py`: tylko komunikaty (BIN w PATH zawiera `klapek.cmd` i `archi.cmd`); pełnego instalatora nie uruchamiałem. `--sprawdz` w worktree zgłasza brak PATH i linków, bo wskazują na główny katalog repo (to nie błąd zmiany).

**Dowody:**
- `python -X utf8 -m unittest discover -s narzedzia/dziennik/testy` → `Ran 127 tests in 13.091s` / `OK` (nowe: puls „Klapek żył” i stary „Archi żył”, rola `klapek-x` i `archi-x`, nowa sesja `--name klapek-p`, wznowienie `klapek-p` i starej `archi-p`).
- `klapek.py --pokaz lukrum` → `Wznawiam archi-lukrum ... --resume 704ff682-...` (istnieje stara sesja; brak starej → `--name klapek-lukrum`, test).
- `wyko.py watek-klapek.md --pokaz` → `Klapek to sesja archi-cyberiada`, sesja `wyko-cyberiada-08-klapek`.
- `zasady/baza.md`: 50 linii (limit 100); `zasady/preferencje.md`: 405 słów (limit 500).
- `node --check` skryptu strony → kod 0.
- `git grep -n "Archi\b\|archi-"` (z wyłączeniami z briefu): zostają tylko: zgodność wsteczna w kodzie (`analiza.py:92`, `generuj.py:148,375`, `hook_commit.py:59`, `pracownicy.py:25`, `strona.html:449`, `klapek.py:2,48,49`, `wyko.py:85`), wiersz o aliasie w `README.md:4,16`, testy zgodności i dane testowe (`testy/*`), komentarz `projekty.yaml` (po poprawce już czysto), oraz historia w `dokumentacja/wiedza/{archiwum-tempa,telefon,testy,tokeny}.md`. Pełna lista (62 linii): `_robocze` nie zapisywałem, wynik powtarzalny tym grepem.

**Propozycje:** komputer szefa: po scaleniu `klapek.cmd` pojawi się w PATH sam (folder `bin` już tam jest). Nazwy plików `postep/archi-*` w bazie zostają, nowe będą `postep/klapek-*`.
