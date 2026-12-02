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
